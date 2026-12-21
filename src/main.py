"""oss-radar 入口：编排 采集 -> 分析 -> 报告 -> 通知。"""
import argparse
import os
from datetime import date, datetime
from pathlib import Path

from .analyzer import NoopAnalyzer, analyze_with_cache, create_analyzer
from .collector import (
    GitHubClient,
    collect_events,
    collect_fast_signals,
    collect_slow_signals,
)
from .config_loader import load_orgs, load_repos, load_settings
from .env_file import load_env_file
from .notifier import build_summary, send_webhook
from .reporter import (
    archive_docs,
    render_daily_html,
    render_daily_report,
    write_html_report,
    write_report,
)
from .state import DAILY_STATE_PATH, FAST_STATE_PATH, State

BASE_DIR = Path(__file__).resolve().parent.parent


def run_daily(dry_run: bool = False, signal: str = "all") -> int:
    settings = load_settings()
    org_cfg = load_orgs()
    repo_cfg = load_repos()
    # 分文件状态：fast 写 state-fast.json，daily 写 state-daily.json，合并读避免并发写冲突。
    state = State.load_merged()

    client = GitHubClient(cache=state.http_cache)
    if signal == "fast":
        events, failures = collect_fast_signals(
            client, org_cfg, repo_cfg, state,
            readme_max_chars=settings.readme_max_chars,
        )
    elif signal == "slow":
        events, failures = collect_slow_signals(
            client, org_cfg, repo_cfg, state,
            trending_days=settings.trending_days,
            trending_min_stars=settings.trending_min_stars,
            trending_limit=settings.trending_limit,
            readme_max_chars=settings.readme_max_chars,
        )
    else:
        events, failures = collect_events(
            client, org_cfg, repo_cfg, state,
            trending_days=settings.trending_days,
            trending_min_stars=settings.trending_min_stars,
            trending_limit=settings.trending_limit,
            readme_max_chars=settings.readme_max_chars,
        )

    analyzer = create_analyzer(settings)
    llm_errors: list[str] = []
    try:
        analyses = analyze_with_cache(analyzer, events, state)
        llm_errors = getattr(analyzer, "last_errors", [])
    except Exception as e:  # noqa: BLE001 - LLM 失败降级，日报照常产出
        llm_errors.append(f"LLM 分析失败，已降级为原始信息: {e}")
        analyses = NoopAnalyzer().analyze(events)

    today = date.today()

    # 快报模式（signal=fast）：无增量时不产出文件、不推送，避免高频噪音。
    if signal == "fast" and not events:
        state.save_split("fast", FAST_STATE_PATH)
        print("快信号无新动态，跳过产出")
        return 0

    report = render_daily_report(today, analyses, failures, llm_errors)
    html_report = render_daily_html(today, analyses, failures, llm_errors)

    if dry_run:
        print(report)
        return 0

    # 快报（signal=fast）写独立的 -fast-HHMM 文件，不覆盖每日日报，也避免当天多次快报互相覆盖
    if signal == "fast":
        stamp = datetime.now().strftime("%H%M")
        suffix = f"-fast-{stamp}"
        write_report(report, BASE_DIR / "reports", today, suffix=suffix)
        html_path = write_html_report(html_report, BASE_DIR / "reports", today, suffix=suffix)
        report_kind = "fast"
    else:
        write_report(report, BASE_DIR / "reports", today)
        html_path = write_html_report(html_report, BASE_DIR / "reports", today)
        report_kind = "daily"

    archive_docs(analyses, BASE_DIR / "archive", today)
    # 分文件落盘：fast 独占 repos，daily 独占 seen；all（全量）两者都采集，故两文件都写。
    if signal == "fast":
        state.save_split("fast", FAST_STATE_PATH)
    elif signal == "all":
        state.save_split("fast", FAST_STATE_PATH)   # repos（快信号）→ fast 文件
        state.save_split("slow", DAILY_STATE_PATH)  # seen（慢信号）→ daily 文件
    else:  # slow
        state.save_split("slow", DAILY_STATE_PATH)

    webhook = os.environ.get("WEBHOOK_URL")
    if settings.notifier_enabled and webhook:
        repo_slug = os.environ.get("GITHUB_REPOSITORY", "")
        suffix = "-fast" if report_kind == "fast" else ""
        report_url = f"https://github.com/{repo_slug}/blob/main/reports/{today.strftime('%Y-%m')}/{today.isoformat()}{suffix}.md" if repo_slug else ""
        try:
            send_webhook(
                webhook,
                settings.notifier_type,
                build_summary(today.isoformat(), analyses, report_url),
                secret=os.environ.get("WEBHOOK_SECRET"),
            )
        except Exception as e:  # noqa: BLE001
            print(f"webhook 推送失败: {e}")

    print(f"完成：{len(analyses)} 条动态，{len(failures)} 个异常")
    print(f"HTML 日报: {html_path}")
    return 0


def run_discover(dry_run: bool = False) -> int:
    import yaml

    from .discover import suggest, update_config_files

    settings = load_settings()
    client = GitHubClient()
    result = suggest(
        client,
        llm_token=os.environ.get("GITHUB_TOKEN"),
        llm_model=settings.github_models_model,
    )
    if dry_run:
        print(yaml.safe_dump(
            {"added_orgs": result["added_orgs"], "added_repos": result["added_repos"]},
            allow_unicode=True,
        ))
        return 0
    if not result["added_orgs"] and not result["added_repos"]:
        print("无新候选")
        return 0
    update_config_files(result)
    print(f"新增组织: {result['added_orgs']}")
    print(f"新增仓库: {result['added_repos']}")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(prog="oss-radar")
    parser.add_argument("--dry-run", action="store_true", help="只打印结果，不写文件、不推送、不改配置")
    parser.add_argument("--discover", action="store_true", help="列表自动维护模式")
    parser.add_argument("--signal", choices=["all", "fast", "slow"], default="all",
                        help="采集信号范围：all=全量，fast=快信号(精选仓库增量)，slow=慢信号(榜单/新仓库)")
    args = parser.parse_args()

    # 本地开发便利：读取项目根 .env 注入凭据（不覆盖已有环境变量，
    # 因此 GitHub Actions 里 secrets 注入的值优先级更高，CI 行为不变）。
    load_env_file()

    if args.discover:
        raise SystemExit(run_discover(dry_run=args.dry_run))
    raise SystemExit(run_daily(dry_run=args.dry_run, signal=args.signal))


if __name__ == "__main__":
    main()
