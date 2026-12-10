from datetime import datetime, timedelta, timezone

from src.collector import (
    Event,
    collect_events,
    collect_fast_signals,
    collect_slow_signals,
)
from src.config_loader import OrgConfig, RepoConfig
from src.state import State


def iso(days_ago: int) -> str:
    return (datetime.now(timezone.utc) - timedelta(days=days_ago)).isoformat()


class StubClient:
    """按测试需要预置数据的假客户端。"""

    def __init__(self, repos_meta=None, releases=None, readmes=None, org_repos=None, trending=None,
                 trending_page=None):
        self.repos_meta = repos_meta or {}
        self.releases = releases or {}
        self.readmes = readmes or {}
        self.org_repos = org_repos or {}
        self.trending = trending or []
        self.trending_page = trending_page or []

    def get_repo(self, repo):
        return self.repos_meta[repo]

    def get_latest_release(self, repo):
        return self.releases.get(repo)

    def get_readme(self, repo):
        return self.readmes.get(repo)

    def iter_org_repos_by_created(self, org):
        yield from self.org_repos.get(org, [])

    def search_trending(self, days=1, min_stars=100, limit=20):
        return self.trending

    def fetch_github_trending(self, since="daily", language=""):
        return self.trending_page


ORG_CFG = OrgConfig(orgs=["bigtech"], new_repo_max_age_days=7, new_repo_min_stars=50, star_spike_threshold=200)
REPO_CFG = RepoConfig(repos=["a/b"])


def meta(stars):
    return {"stargazers_count": stars, "html_url": "http://x"}


def test_tracked_repo_new_release_and_baseline_rule():
    state = State()
    state.update_repo("a/b", stars=100, release="v1", readme_sha="s1")
    client = StubClient(
        repos_meta={"a/b": meta(150)},
        releases={"a/b": {"tag_name": "v2", "html_url": "http://r", "body": "notes"}},
        readmes={"a/b": ("readme text", "s1")},
    )
    events, failures = collect_events(client, ORG_CFG, REPO_CFG, state)
    kinds = [e.kind for e in events]
    assert "new_release" in kinds
    assert "readme_update" not in kinds          # sha 未变
    assert "star_spike" not in kinds             # +50 < 200
    assert failures == []
    assert state.repo_snapshot("a/b")["last_release"] == "v2"


def test_first_run_records_baseline_without_events():
    state = State()
    client = StubClient(
        repos_meta={"a/b": meta(500)},
        releases={"a/b": {"tag_name": "v9", "html_url": "http://r", "body": "x"}},
        readmes={"a/b": ("t", "s1")},
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert events == []
    assert state.repo_snapshot("a/b")["stars"] == 500


def test_star_spike_and_readme_update():
    state = State()
    state.update_repo("a/b", stars=100, release=None, readme_sha="old")
    client = StubClient(
        repos_meta={"a/b": meta(400)},
        readmes={"a/b": ("new readme", "newsha")},
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    kinds = sorted(e.kind for e in events)
    assert kinds == ["readme_update", "star_spike"]


def test_org_new_repo_filters_by_age_stars_and_seen():
    state = State()
    state.seen_new_repos.add("bigtech/seen")
    client = StubClient(
        repos_meta={"a/b": meta(0)},
        org_repos={"bigtech": [
            {"full_name": "bigtech/hot", "created_at": iso(1), "stargazers_count": 80, "html_url": "h", "description": "d"},
            {"full_name": "bigtech/seen", "created_at": iso(1), "stargazers_count": 80, "html_url": "h", "description": "d"},
            {"full_name": "bigtech/cold", "created_at": iso(1), "stargazers_count": 10, "html_url": "h", "description": "d"},
            {"full_name": "bigtech/old", "created_at": iso(30), "stargazers_count": 999, "html_url": "h", "description": "d"},
        ]},
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert [e.repo for e in events] == ["bigtech/hot"]
    # 达标的 hot 记入 seen；已见过的 seen 保留；cold（star 不达标）不再写 seen，避免永久漏报
    assert "bigtech/seen" in state.seen_new_repos
    assert "bigtech/hot" in state.seen_new_repos
    assert "bigtech/cold" not in state.seen_new_repos


def test_trending_dedupes_tracked_and_seen():
    state = State()
    state.seen_new_repos.add("x/old")
    client = StubClient(
        repos_meta={"a/b": meta(0)},
        trending=[
            {"full_name": "a/b", "html_url": "h", "description": "d", "stargazers_count": 1},
            {"full_name": "x/old", "html_url": "h", "description": "d", "stargazers_count": 1},
            {"full_name": "x/new", "html_url": "h", "description": "d", "stargazers_count": 300},
        ],
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert [e.repo for e in events] == ["x/new"]
    assert events[0].kind == "trending"
    assert "x/new" in state.seen_new_repos        # 写入 seen，次日不再重复上报
    assert "a/b" not in state.seen_new_repos      # 精选仓库不写入 seen


def test_single_source_failure_does_not_break_others():
    class BoomClient(StubClient):
        def get_repo(self, repo):
            raise RuntimeError("api down")

    state = State()
    client = BoomClient(trending=[{"full_name": "x/new", "html_url": "h", "description": "d", "stargazers_count": 300}])
    events, failures = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert [e.repo for e in events] == ["x/new"]
    assert any("a/b" in f for f in failures)


# ---- 质量闸门测试 ----

def test_quality_gate_blocks_mirror_fork_archived_empty():
    from src.collector import passes_quality_gate
    assert passes_quality_gate({"description": "Unmodified mirror of codec-d/cool_fox"}) is False
    assert passes_quality_gate({"description": "A real project", "fork": True}) is False
    assert passes_quality_gate({"description": "A real project", "archived": True}) is False
    assert passes_quality_gate({"description": "   "}) is False
    assert passes_quality_gate({"description": None}) is False
    assert passes_quality_gate({"description": "镜像 自动同步"}) is False
    assert passes_quality_gate({"description": "A legit deep learning library"}) is True


def test_trending_filters_out_mirror_repo():
    state = State()
    client = StubClient(
        repos_meta={"a/b": meta(0)},
        trending=[
            {"full_name": "x/mirror", "html_url": "h", "description": "Unmodified mirror of foo", "stargazers_count": 300},
            {"full_name": "x/real", "html_url": "h", "description": "A useful tool", "stargazers_count": 300},
        ],
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert [e.repo for e in events] == ["x/real"]


def test_org_new_repo_blocks_mirror():
    state = State()
    client = StubClient(
        repos_meta={"a/b": meta(0)},
        org_repos={"bigtech": [
            {"full_name": "bigtech/mirror", "created_at": iso(1), "stargazers_count": 80, "html_url": "h", "description": "fork of upstream", "fork": True},
            {"full_name": "bigtech/real", "created_at": iso(1), "stargazers_count": 80, "html_url": "h", "description": "real project"},
        ]},
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert [e.repo for e in events] == ["bigtech/real"]


def test_spam_markers_block_todays_garbage_repos():
    """今天抓到的刷星灰产仓库应全部被质量闸门拦下。"""
    from src.collector import passes_quality_gate
    garbage = [
        "Hardware ID spoofer and bypass tool for anti-cheat systems",
        "CS2 external cheat with aimbot and wallhack",
        "Windows 11 activator and crack",
        "Polymarket trading bot",
        "Solana sniper bot for pump.fun",
        "Hyperliquid trading bot portable",
        "Base Uniswap sniper bot",
        "ExitLag cracked mirror",
        "Fortnite spoofer HWID cleaner",
        "auto-buy script for airdrop farming",
        "token stealer and info grabber",
    ]
    for desc in garbage:
        assert passes_quality_gate({"description": desc}) is False, f"应拦截: {desc}"


def test_quality_gate_still_passes_legit_repos():
    from src.collector import passes_quality_gate
    assert passes_quality_gate({"description": "A distributed SQL database"}) is True
    assert passes_quality_gate({"description": "High-performance LLM inference engine"}) is True


def test_quality_gate_checks_full_name_for_spam():
    """灰产特征可能藏在仓库名里（如 xxx-patcher），描述却很中性，必须拦下。"""
    from src.collector import passes_quality_gate
    # 真实漏网案例：描述是 "Portable & Windows Setup"，灰产词全在 full_name
    assert passes_quality_gate({
        "description": "Postman Enterprise Desktop Portable & Windows Setup",
        "full_name": "Sinano80909/postman-enterprise-desktop-pro-patcher-installer",
    }) is False
    # 正常仓库全名不应被误伤
    assert passes_quality_gate({
        "description": "High-performance LLM inference engine",
        "full_name": "vllm-project/vllm",
    }) is True


# ---- GitHub Trending 页面采集 ----

def test_trending_page_emits_events_as_main_signal():
    """GitHub Trending 榜单应作为主信号产出事件，且不写 seen（榜单每日滚动）。"""
    state = State()
    client = StubClient(
        repos_meta={"a/b": meta(0)},
        trending_page=[
            {"full_name": "x/hot1", "html_url": "https://github.com/x/hot1", "description": "A hot new tool", "stargazers_count": 5000, "language": "Python"},
            {"full_name": "x/hot2", "html_url": "https://github.com/x/hot2", "description": "Another hot tool", "stargazers_count": 3000, "language": "Go"},
        ],
    )
    events, failures = collect_events(client, ORG_CFG, REPO_CFG, state)
    trending_events = [e for e in events if e.kind == "trending"]
    assert [e.repo for e in trending_events] == ["x/hot1", "x/hot2"]
    # 榜单每日滚动，不写 seen，避免第二天漏报仍在榜上的仓库
    assert "x/hot1" not in state.seen_new_repos
    assert failures == []


def test_trending_page_dedupes_daily_and_weekly():
    """daily 与 weekly 榜单可能重叠，同一仓库只报一次。"""
    state = State()
    item = {"full_name": "x/dup", "html_url": "h", "description": "dup tool", "stargazers_count": 100, "language": "Rust"}
    client = StubClient(repos_meta={"a/b": meta(0)}, trending_page=[item])  # daily 和 weekly 都返回同一条
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert [e.repo for e in events] == ["x/dup"]  # 只出现一次


def test_trending_page_filters_spam():
    """Trending 榜单里的灰产仓库也应被质量闸门拦下。"""
    state = State()
    client = StubClient(
        repos_meta={"a/b": meta(0)},
        trending_page=[
            {"full_name": "x/cheat-tool", "html_url": "h", "description": "CS2 external cheat", "stargazers_count": 999},
            {"full_name": "x/real", "html_url": "h", "description": "A useful library", "stargazers_count": 500},
        ],
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert [e.repo for e in events] == ["x/real"]


def test_parse_star_count():
    from src.collector import _parse_star_count
    assert _parse_star_count("28,739") == 28739
    assert _parse_star_count("12.3k") == 12300
    assert _parse_star_count("1,024") == 1024
    assert _parse_star_count("0") == 0
    assert _parse_star_count("") == 0


def test_parse_trending_html_extracts_repos():
    from src.collector import _parse_trending_html
    html = """
    <article class="Box-row">
      <h2 class="h3 lh-condensed">
        <a data-hydro-click="..." href="/owner/repo1" class="...">owner / repo1</a>
      </h2>
      <p class="col-9 color-fg-muted my-1 tmp-pr-4">A &amp; B description</p>
      <span itemprop="programmingLanguage">Python</span>
      <a href="/owner/repo1/stargazers" class="..."><svg aria-label="star">...</svg>
        28,739</a>
    </article>
    <article class="Box-row">
      <h2 class="h3 lh-condensed">
        <a data-hydro-click="..." href="/owner/repo2" class="...">owner / repo2</a>
      </h2>
      <p class="col-9 color-fg-muted my-1 tmp-pr-4">Second tool</p>
      <span itemprop="programmingLanguage">Go</span>
      <a href="/owner/repo2/stargazers" class="..."><svg aria-label="star">...</svg>
        12.3k</a>
    </article>
    """
    repos = _parse_trending_html(html)
    assert len(repos) == 2
    assert repos[0]["full_name"] == "owner/repo1"
    assert repos[0]["description"] == "A & B description"  # HTML 实体已解码
    assert repos[0]["stargazers_count"] == 28739
    assert repos[0]["language"] == "Python"
    assert repos[1]["full_name"] == "owner/repo2"
    assert repos[1]["stargazers_count"] == 12300


def test_quality_gate_blocks_ai_farm_windows_repos():
    """AI 批量刷星的「Free Windows 工具」仓库应被拦下。"""
    from src.collector import passes_quality_gate
    # 今天 Trending 榜抓到的刷星潮，命名/描述模板化
    assert passes_quality_gate({
        "full_name": "Leaf82770/windows-mica-backdrop-customizer",
        "description": "Free Windows 11 desktop app to customize Mica, Acrylic, and system backdrop effects",
    }) is False
    assert passes_quality_gate({
        "full_name": "quartzdev666/windows-pdf-editor",
        "description": "Free open-source Windows PDF editor to merge, split, rotate, crop",
    }) is False
    # 正经项目不误伤（owner 含数字但描述不含 windows，或描述含 windows 但 owner 无数字）
    assert passes_quality_gate({
        "full_name": "trustno1-coder/VIctory-NVIDIA",
        "description": "VIctory (Xbox Series compatibility layer) tuned for NVIDIA RTX cards",
    }) is True
    assert passes_quality_gate({
        "full_name": "microsoft/PowerToys",
        "description": "Windows system utilities to maximize productivity",
    }) is True


# ---- 分频采集 ----

def test_fast_signals_only_collects_repo_events():
    """快信号只采集精选仓库增量，不含慢信号（Trending/新仓库）。"""
    state = State()
    state.update_repo("a/b", stars=100, release="v1", readme_sha="s1")
    client = StubClient(
        repos_meta={"a/b": meta(150)},
        releases={"a/b": {"tag_name": "v2", "html_url": "http://r", "body": "notes"}},
        readmes={"a/b": ("readme", "s1")},
        trending=[{"full_name": "x/new", "html_url": "h", "description": "d", "stargazers_count": 300}],
        trending_page=[{"full_name": "x/hot", "html_url": "h", "description": "d", "stargazers_count": 500}],
    )
    events, failures = collect_fast_signals(client, ORG_CFG, REPO_CFG, state)
    assert [e.kind for e in events] == ["new_release"]
    assert failures == []


def test_slow_signals_excludes_repo_events():
    """慢信号只采集 Trending/新仓库，不含精选仓库增量。"""
    state = State()
    state.update_repo("a/b", stars=100, release="v1", readme_sha="s1")
    client = StubClient(
        repos_meta={"a/b": meta(150)},
        releases={"a/b": {"tag_name": "v2", "html_url": "http://r", "body": "notes"}},
        readmes={"a/b": ("readme", "s1")},
        trending=[{"full_name": "x/new", "html_url": "h", "description": "d", "stargazers_count": 300}],
        trending_page=[{"full_name": "x/hot", "html_url": "h", "description": "d", "stargazers_count": 500}],
    )
    events, failures = collect_slow_signals(client, ORG_CFG, REPO_CFG, state)
    kinds = [e.kind for e in events]
    assert "new_release" not in kinds          # 精选仓库增量不进慢信号
    assert "trending" in kinds                  # Trending 榜单/搜索进慢信号


def test_event_fingerprint_stable_across_runs():
    """同一事件（同 repo 同 kind 同 detail）指纹稳定；stars/title 变化不影响。"""
    e1 = Event(kind="trending", repo="x/y", title="t", url="u", detail="d", stars=100)
    e2 = Event(kind="trending", repo="x/y", title="t2", url="u2", detail="d", stars=5000)
    assert e1.fingerprint() == e2.fingerprint()
    # 不同 kind 指纹不同
    e3 = Event(kind="new_release", repo="x/y", title="t", url="u", detail="d", stars=100)
    assert e1.fingerprint() != e3.fingerprint()


def test_event_fingerprint_changes_with_detail():
    """detail 实质变化（新 release notes / 新一轮 star 数）→ 指纹变 → 重新分析。
    修复：同 repo 第二次 star_spike / 第二个 release 撞旧缓存解读的 bug。"""
    e1 = Event(kind="new_release", repo="x/y", title="t", url="u", detail="v1.0 notes", stars=100)
    e2 = Event(kind="new_release", repo="x/y", title="t", url="u", detail="v2.0 notes", stars=100)
    assert e1.fingerprint() != e2.fingerprint()


def test_event_has_enrichment_fields():
    """Event 新增富化字段 readme/topics/language/license，默认空。"""
    e = Event(kind="trending", repo="x/y", title="t", url="u", detail="d", stars=1)
    assert e.readme == ""
    assert e.topics == []
    assert e.language == ""
    assert e.license == ""
    e2 = Event(kind="trending", repo="x/y", title="t", url="u", detail="d", stars=1,
               readme="r", topics=["llm"], language="Python", license="MIT")
    assert e2.readme == "r"
    assert e2.topics == ["llm"]
    assert e2.language == "Python"
    assert e2.license == "MIT"


def test_repo_events_carry_meta_enrichment():
    """精选仓库事件应携带 meta 中的 topics/language/license（零额外 API）。"""
    state = State()
    state.update_repo("a/b", stars=100, release="v1", readme_sha="s1")
    m = meta(400)
    m.update({"topics": ["llm", "rag"], "language": "Python", "license": {"spdx_id": "MIT"}})
    client = StubClient(
        repos_meta={"a/b": m},
        releases={"a/b": {"tag_name": "v2", "html_url": "http://r", "body": "notes"}},
        readmes={"a/b": ("readme text", "s1")},
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    rel = [e for e in events if e.kind == "new_release"][0]
    assert rel.topics == ["llm", "rag"]
    assert rel.language == "Python"
    assert rel.license == "MIT"


def test_repo_events_tolerate_missing_meta_fields():
    """meta 缺 topics/language/license 时字段为空，不报错。"""
    state = State()
    state.update_repo("a/b", stars=100, release="v1", readme_sha="s1")
    client = StubClient(
        repos_meta={"a/b": meta(400)},
        releases={"a/b": {"tag_name": "v2", "html_url": "http://r", "body": "notes"}},
        readmes={"a/b": ("readme text", "s1")},
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    rel = [e for e in events if e.kind == "new_release"][0]
    assert rel.topics == []
    assert rel.language == ""
    assert rel.license == ""


def test_org_new_repo_carries_item_enrichment():
    """组织新仓库事件应携带 item 自带的 topics/language/license。"""
    state = State()
    client = StubClient(
        repos_meta={"a/b": meta(0)},
        org_repos={"bigtech": [
            {"full_name": "bigtech/hot", "created_at": iso(1), "stargazers_count": 80,
             "html_url": "h", "description": "d",
             "topics": ["db"], "language": "Go", "license": {"spdx_id": "Apache-2.0"}},
        ]},
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert events[0].topics == ["db"]
    assert events[0].language == "Go"
    assert events[0].license == "Apache-2.0"


def test_enrich_fills_readme_for_all_events():
    """所有事件富化后应携带 README 截断。"""
    state = State()
    state.update_repo("a/b", stars=100, release=None, readme_sha="old")
    client = StubClient(
        repos_meta={"a/b": meta(400)},
        readmes={"a/b": ("X" * 9000, "newsha")},
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state, readme_max_chars=100)
    assert events, "应有 star_spike/readme_update 事件"
    for e in events:
        assert e.readme == "X" * 100  # 截断到 readme_max_chars


def test_enrich_dedupes_same_repo(monkeypatch):
    """同一仓库多事件只抓一次 README（按 repo 去重）。"""
    calls = []

    class CountClient(StubClient):
        def get_readme(self, repo):
            calls.append(repo)
            return super().get_readme(repo)

    state = State()
    state.update_repo("a/b", stars=100, release=None, readme_sha="old")
    client = CountClient(
        repos_meta={"a/b": meta(400)},
        readmes={"a/b": ("readme", "newsha")},
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert len(events) == 2  # star_spike + readme_update
    # 共 2 次：_repo_events 的 readme_sha 检测 1 次 + _enrich_events 富化 1 次。
    # 若富化不去重则应为 3 次（每事件各 1 次富化）。
    assert calls.count("a/b") == 2
    # 两事件拿到同一份富化结果
    assert events[0].readme == events[1].readme == "readme"


def test_enrich_backfills_topics_for_trending_page():
    """Trending HTML 事件 topics 为空时，补调 get_repo 拿 topics/license。"""
    state = State()
    m = meta(500)
    m.update({"topics": ["ai"], "language": "Python", "license": {"spdx_id": "MIT"}})
    client = StubClient(
        repos_meta={"a/b": meta(0), "x/hot": m},
        trending_page=[{"full_name": "x/hot", "html_url": "h", "description": "d",
                        "stargazers_count": 500, "language": "Python"}],
        readmes={"x/hot": ("readme", "s1")},
    )
    events, _ = collect_events(client, ORG_CFG, REPO_CFG, state)
    hot = [e for e in events if e.repo == "x/hot"][0]
    assert hot.topics == ["ai"]
    assert hot.license == "MIT"


def test_enrich_failure_silent():
    """README 抓取异常 → 静默空串，不进 failures，不阻塞其他事件。"""
    class BoomReadme(StubClient):
        def get_readme(self, repo):
            if repo == "x/new":
                raise RuntimeError("network down")
            return super().get_readme(repo)  # 精选仓库 a/b 正常，避免 _repo_events 进 failures

    state = State()
    client = BoomReadme(
        repos_meta={"a/b": meta(0)},
        trending=[{"full_name": "x/new", "html_url": "h", "description": "d", "stargazers_count": 300}],
    )
    events, failures = collect_events(client, ORG_CFG, REPO_CFG, state)
    assert [e.repo for e in events] == ["x/new"]
    assert events[0].readme == ""
    assert failures == []
