"""GitHub API 客户端与增量事件采集。"""
import base64
import hashlib
import html as html_lib
import os
import re
import time
import urllib.parse
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

import requests

from .config_loader import OrgConfig, RepoConfig
from .state import State

API = "https://api.github.com"

# 描述中命中这些关键词的仓库大概率是镜像/搬运/自动生成，直接拦下。
_MIRROR_MARKERS = (
    "mirror", "fork of ", "forked from", "unmodified mirror", "copy of ",
    "自动同步", "镜像", "搬运", "同步自", "fork自",
)

# 明显非技术/灰产关键词：外挂、作弊、破解、安装器、盗版软件等，不进技术雷达。
# 这些刷星灰产仓库命名有强规律：xxx-spoofer / xxx-cheat / xxx-sniper / xxx-bot /
# xxx-activator / xxx-crack，命名本身即暴露属性，命中即拦下。
# 用子串匹配（含词边界语义），对 "trading bot"、"sniping bot" 等空格分隔的也生效。
_SPAM_MARKERS = (
    "cheat", "cheats", "aimbot", "wallhack", "esp ", "undetect",
    "money dupe", "dupe", "crack", "cracked", "keygen", "trainer",
    "mod menu", "installer", "warez", "roblox", "aim ", "combat aid",
    "in-game", "外挂", "作弊", "破解", "刷", "辅助",
    # 刷星灰产高发命名（spoofer/sniper/bot/activator 等，几乎全是钓鱼或作弊工具）
    "spoofer", "sniper", " bot", "trading-bot", "trade-bot",
    "activator", "auto-buy", "autobuy", "auto-sell", "flipper",
    "airdrop", "claimer", "farming", "unlocker", "bypass",
    "fortnite", "cs2", "csgo", "valorant", "warzone", "pubg",
    "minecraft", "gta5", "gta v", "injector",
    "token grabber", "stealer", "infostealer", "info stealer",
    "exitlag", "hwid", "patcher", "patched", "pro-patcher", "pro patcher",
)


@dataclass
class Event:
    kind: str   # new_repo | new_release | readme_update | star_spike | trending
    repo: str   # "owner/name"
    title: str
    url: str
    detail: str
    stars: int = 0
    readme: str = ""                                 # 富化：README 全文截断
    topics: list[str] = field(default_factory=list)  # 富化：GitHub topics
    language: str = ""                               # 富化：真实主要语言（API 值）
    license: str = ""                                # 富化：真实许可证 SPDX ID（API 值）

    def fingerprint(self) -> str:
        """事件指纹：同 repo 同 kind 同实质内容（detail 前 200 字符）跨次运行相同。

        用于分析结果缓存去重。指纹含 detail 摘要 hash：同一仓库第二次
        star_spike / 第二个 release（detail 不同）会生成新指纹重新分析，
        避免撞旧缓存解读；description 不变的 trending/new_repo 指纹稳定。
        """
        h = hashlib.md5(self.detail[:200].encode("utf-8")).hexdigest()[:8]
        return f"{self.repo}|{self.kind}|{h}"


def _is_ai_farm_repo(item: dict) -> bool:
    """识别 AI 批量刷星仓库（GitHub Trending 榜常见的「Free Windows 工具」刷星潮）。

    特征组合（三重同时命中才拦截，避免误伤正常仓库）：
    1. 描述以 free / fast 开头（SEO 味模板）
    2. 描述含 windows（这些刷星仓库几乎全是 Windows 小工具）
    3. owner 名含数字后缀（AI 生成账号典型命名：Leaf82770 / Quill400 / mist-8659）
    """
    desc = (item.get("description") or "").strip().lower()
    full_name = (item.get("full_name") or "").strip()
    owner = full_name.split("/", 1)[0] if "/" in full_name else ""
    desc_starts_free = desc.startswith(("free", "fast"))
    has_windows = "windows" in desc
    owner_has_digit = bool(re.search(r"\d", owner))
    return desc_starts_free and has_windows and owner_has_digit


def passes_quality_gate(item: dict) -> bool:
    """判断一个仓库是否值得进入日报（过滤镜像/fork/archived/空描述/灰产外挂）。

    item 为 GitHub API 返回的仓库对象（Search API 或 org repos 条目）。
    返回 False 表示应被拦下。

    灰产/镜像关键词同时检查 description 与 full_name：刷星灰产常把特征藏在
    仓库名里（如 xxx-patcher / xxx-installer），而描述写得很中性。
    """
    if item.get("fork"):
        return False
    if item.get("archived"):
        return False
    if item.get("disabled"):
        return False
    desc = (item.get("description") or "").strip().lower()
    if not desc:
        return False
    # AI 批量刷星仓库（Free Windows 工具潮）
    if _is_ai_farm_repo(item):
        return False
    # 综合检查文本：描述 + 仓库全名（后者用小写，含 owner/name 与 - 连字符）
    full_name = (item.get("full_name") or "").strip().lower()
    haystack = f"{desc} {full_name}"
    for marker in _MIRROR_MARKERS:
        if marker.lower() in haystack:
            return False
    for marker in _SPAM_MARKERS:
        if marker.lower() in haystack:
            return False
    return True


class CachedResponse:
    """304 命中缓存时的轻量响应：复用缓存 body，状态码视作 200。"""

    status_code = 200

    def __init__(self, json_data: dict, headers: dict | None = None):
        self._json = json_data
        self.headers = headers or {}

    def json(self) -> dict:
        return self._json

    def raise_for_status(self) -> None:
        return None


def _parse_star_count(text: str) -> int:
    """把 '28,739' / '12.3k' 形式的 star 文本解析为整数。"""
    text = text.strip().lower().replace(",", "")
    if text.endswith("k"):
        try:
            return int(float(text[:-1]) * 1000)
        except ValueError:
            return 0
    try:
        return int(text)
    except ValueError:
        return 0


def _parse_trending_html(html_text: str) -> list[dict]:
    """解析 GitHub Trending 页面的仓库条目为 dict 列表。

    GitHub Trending 页面是服务端渲染的旧式 HTML（非 React），结构稳定：
    - 每个仓库是一个 <article class="Box-row">，标题在 <h2 class="h3 lh-condensed"> 里的 <a>
    - 描述在 <p class="col-9 color-fg-muted...">
    - 语言在 <span itemprop="programmingLanguage">
    - star 数在 <a href=".../stargazers"> 后的文本（形如 '28,739' / '12.3k'）

    返回的 dict 与 Search API 仓库对象对齐（含 full_name/description/stargazers_count/
    language/html_url），便于复用 passes_quality_gate。
    """
    repos: list[dict] = []
    for block in re.split(r"<article\b", html_text)[1:]:
        # 标题 h2 块（<h2 class="h3 lh-condensed">...</h2>），在其中找仓库链接 href="/owner/name"
        h2_m = re.search(r'<h2[^>]*>(.*?)</h2>', block, re.DOTALL)
        if not h2_m:
            continue
        title_m = re.search(r'href="/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)"', h2_m.group(1))
        if not title_m:
            continue
        full_name = title_m.group(1).strip()
        # 只接受 owner/name 两级；过滤掉 trending 页里的 sponsors/trending 等其它链接
        if full_name.startswith(("sponsors/", "trending/", "settings/", "apps/")):
            continue
        # 描述：<p class="col-9 color-fg-muted...">...</p>
        desc_m = re.search(r'<p\s+class="col-9[^"]*"[^>]*>(.*?)</p>', block, re.DOTALL)
        description = re.sub(r"<[^>]+>", "", desc_m.group(1)).strip() if desc_m else ""
        description = html_lib.unescape(description)
        # 语言
        lang_m = re.search(r'itemprop="programmingLanguage">([^<]+)<', block)
        language = lang_m.group(1).strip() if lang_m else ""
        # star 数：stargazers 链接 </svg> 后的文本
        star_m = re.search(r'/stargazers"[^>]*>.*?</svg>\s*([^<]+)<', block, re.DOTALL)
        stars = _parse_star_count(star_m.group(1)) if star_m else 0

        repos.append({
            "full_name": full_name,
            "description": description,
            "stargazers_count": stars,
            "language": language,
            "html_url": f"https://github.com/{full_name}",
        })
    return repos


class GitHubClient:
    def __init__(
        self,
        token: str | None = None,
        session: requests.Session | None = None,
        cache: dict | None = None,
    ):
        self.session = session or requests.Session()
        self.session.headers.update({
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        })
        token = token if token is not None else os.environ.get("GITHUB_TOKEN")
        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"
        # 跨运行 ETag 缓存：{cache_key: {"etag": str, "json": dict}}，由 State 持久化
        self.cache: dict = cache if cache is not None else {}

    def _cache_key(self, path: str, params: dict) -> str:
        clean = {k: v for k, v in params.items() if v is not None}
        return f"{path}?{urllib.parse.urlencode(sorted(clean.items()))}"

    def _get(self, path: str, use_cache: bool = True, **params) -> requests.Response:
        """GET，带 ETag 条件请求与限流退避。304 命中缓存时返回 CachedResponse。"""
        key = self._cache_key(path, params)
        extra_headers: dict = {}
        if use_cache and key in self.cache:
            extra_headers["If-None-Match"] = self.cache[key]["etag"]

        resp = self.session.get(f"{API}{path}", params=params, timeout=30, headers=extra_headers or None)
        for _ in range(2):
            if resp.status_code == 403 and resp.headers.get("X-RateLimit-Remaining") == "0":
                reset = int(resp.headers.get("X-RateLimit-Reset", time.time() + 60))
                time.sleep(max(reset - time.time(), 1) + 1)
                resp = self.session.get(f"{API}{path}", params=params, timeout=30, headers=extra_headers or None)
            else:
                break

        if use_cache and resp.status_code == 304 and key in self.cache:
            return CachedResponse(self.cache[key]["json"], resp.headers)
        if use_cache and resp.status_code == 200:
            etag = resp.headers.get("ETag")
            if etag:
                body = resp.json()
                # 列表类接口（org repos 等）响应体巨大，只缓存 ETag 不缓存 body，
                # 避免 state.json 无限膨胀；单对象接口才缓存完整 JSON。
                if isinstance(body, list):
                    self.cache[key] = {"etag": etag, "json": []}
                else:
                    self.cache[key] = {"etag": etag, "json": body}
        return resp

    def get_repo(self, repo: str) -> dict:
        resp = self._get(f"/repos/{repo}")
        resp.raise_for_status()
        return resp.json()

    def get_latest_release(self, repo: str) -> dict | None:
        resp = self._get(f"/repos/{repo}/releases/latest")
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        return resp.json()

    def get_readme(self, repo: str) -> tuple[str, str] | None:
        """返回 (README 文本, sha)；无 README 返回 None。"""
        resp = self._get(f"/repos/{repo}/readme")
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        data = resp.json()
        text = base64.b64decode(data["content"]).decode("utf-8", errors="replace")
        return text, data["sha"]

    def iter_org_repos_by_created(self, org: str):
        """按创建时间倒序逐页产出组织仓库（dict）。"""
        page = 1
        while True:
            resp = self._get(
                f"/orgs/{org}/repos",
                per_page=100, page=page, type="public", sort="created", direction="desc",
            )
            resp.raise_for_status()
            batch = resp.json()
            if not batch:
                return
            yield from batch
            if len(batch) < 100:
                return
            page += 1

    def search_trending(self, days: int = 1, min_stars: int = 100, limit: int = 20) -> list[dict]:
        """用 Search API 作为趋势代理：近 days 天创建且 star 达标的仓库，按 star 降序。"""
        since = (datetime.now(timezone.utc) - timedelta(days=days)).date().isoformat()
        resp = self._get(
            "/search/repositories",
            use_cache=False,  # 查询按日期变化且响应体量大，不进 ETag 缓存，避免 state.json 膨胀
            q=f"created:>{since} stars:>={min_stars} fork:false archived:false",
            sort="stars", order="desc", per_page=limit,
        )
        resp.raise_for_status()
        return resp.json().get("items", [])

    def fetch_github_trending(self, since: str = "daily", language: str = "") -> list[dict]:
        """抓取 GitHub Trending 页面（当前热门榜单），返回仓库 dict 列表。

        借鉴 newsnow 的思路：Trending 榜单天然每天有内容（今天谁涨星快谁上榜），
        不依赖「最近 N 天新建」这类增量条件，可有效避免日报为空。
        走网页抓取而非 API，无速率限制、无需额外 token。

        since: daily | weekly | monthly；language: 空表示不限语言。
        返回的 dict 含 full_name / description / stars / language 等字段，
        结构与 Search API 的仓库对象对齐，便于复用 passes_quality_gate。
        """
        params = {"since": since}
        if language:
            params["spoken_language_code"] = ""
            # 语言子页路径形如 /trending/python?since=daily
            url = f"https://github.com/trending/{urllib.parse.quote(language)}"
        else:
            url = "https://github.com/trending"
        # 浏览器 UA 提高成功率；简单重试应对网络抖动
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                          "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml",
        }
        last_exc: Exception | None = None
        for _ in range(2):
            try:
                resp = requests.get(url, params=params, timeout=30, headers=headers)
                resp.raise_for_status()
                return _parse_trending_html(resp.text)
            except requests.RequestException as e:  # noqa: BLE001 - 网络抖动重试一次
                last_exc = e
                time.sleep(2)
        raise RuntimeError(f"GitHub Trending 抓取失败: {last_exc}")


def _enrich_events(client: GitHubClient, events: list[Event], readme_max_chars: int) -> None:
    """统一富化：按 repo 去重抓 README；topics 缺失的仓库补调 get_repo。

    - 同一仓库一天多事件（star_spike + new_release + readme_update 三连）只抓一次，
      结果填回各事件，API 调用从「每事件 2 次」降为「每仓库 ≤2 次」。
    - 任何单仓库失败静默降级为空值：不阻塞、不进 failures（富化是增强而非必需）。
    """
    by_repo: dict[str, list[Event]] = {}
    for e in events:
        by_repo.setdefault(e.repo, []).append(e)

    for repo, repo_events in by_repo.items():
        readme_text = ""
        try:
            r = client.get_readme(repo)
            if r:
                readme_text = r[0][:readme_max_chars]
        except Exception:  # noqa: BLE001 - 富化失败静默降级
            pass

        topics: list[str] = repo_events[0].topics
        language: str = repo_events[0].language
        license_id: str = repo_events[0].license
        if not topics:
            try:
                meta = client.get_repo(repo)
                topics = meta.get("topics") or []
                language = language or (meta.get("language") or "")
                license_id = license_id or ((meta.get("license") or {}).get("spdx_id") or "")
            except Exception:  # noqa: BLE001 - 同上，静默
                pass

        for e in repo_events:
            e.readme = readme_text
            if not e.topics:
                e.topics = topics
            if not e.language:
                e.language = language
            if not e.license:
                e.license = license_id


def _repo_events(client: GitHubClient, repo: str, cfg: OrgConfig, state: State) -> list[Event]:
    """单个精选仓库的增量事件：star 激增 / 新 release / README 变更。首次运行只记基线。"""
    events: list[Event] = []
    meta = client.get_repo(repo)
    stars = meta["stargazers_count"]
    snap = state.repo_snapshot(repo)
    is_baseline = not snap

    prev_stars = snap.get("stars")
    if prev_stars is not None and stars - prev_stars >= cfg.star_spike_threshold:
        events.append(Event(
            kind="star_spike", repo=repo,
            title=f"{repo} star 激增 +{stars - prev_stars}",
            url=meta["html_url"],
            detail=f"Stars: {prev_stars} -> {stars}",
            stars=stars,
            topics=meta.get("topics") or [],
            language=meta.get("language") or "",
            license=(meta.get("license") or {}).get("spdx_id") or "",
        ))

    release = client.get_latest_release(repo)
    rel_tag = release["tag_name"] if release else None
    if release and not is_baseline and rel_tag != snap.get("last_release"):
        events.append(Event(
            kind="new_release", repo=repo,
            title=f"{repo} 发布 {rel_tag}",
            url=release["html_url"],
            detail=(release.get("body") or "")[:3000],
            stars=stars,
            topics=meta.get("topics") or [],
            language=meta.get("language") or "",
            license=(meta.get("license") or {}).get("spdx_id") or "",
        ))

    readme = client.get_readme(repo)
    readme_sha = readme[1] if readme else None
    if readme and not is_baseline and snap.get("readme_sha") and readme_sha != snap["readme_sha"]:
        events.append(Event(
            kind="readme_update", repo=repo,
            title=f"{repo} README 更新",
            url=meta["html_url"],
            detail=readme[0][:3000],
            stars=stars,
            topics=meta.get("topics") or [],
            language=meta.get("language") or "",
            license=(meta.get("license") or {}).get("spdx_id") or "",
        ))

    state.update_repo(repo, stars=stars, release=rel_tag, readme_sha=readme_sha)
    return events


def _new_repo_events(client: GitHubClient, org: str, cfg: OrgConfig, state: State) -> list[Event]:
    """组织内新仓库事件。按创建时间倒序扫描，遇到超龄仓库即停止。"""
    events: list[Event] = []
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=cfg.new_repo_max_age_days)
    for item in client.iter_org_repos_by_created(org):
        created = datetime.fromisoformat(item["created_at"].replace("Z", "+00:00"))
        if created < cutoff:
            break
        full = item["full_name"]
        if full in state.seen_new_repos:
            continue
        # 先过 star 阈值再写 seen：避免当时不达标、后来涨上来的仓库被永久漏报。
        if item["stargazers_count"] < cfg.new_repo_min_stars:
            continue
        if not passes_quality_gate(item):
            state.mark_seen(full)  # 质量不达标的也标记已见，避免每日重复扫描
            continue
        state.mark_seen(full)
        events.append(Event(
            kind="new_repo", repo=full,
            title=full,  # 标题直接用仓库全名
            url=item["html_url"],
            detail=(item.get("description") or "")[:500],
            stars=item["stargazers_count"],
            topics=item.get("topics") or [],
            language=item.get("language") or "",
            license=(item.get("license") or {}).get("spdx_id") or "",
        ))
    return events


def _collect_repo_events(client: GitHubClient, org_cfg: OrgConfig, repo_cfg: RepoConfig, state: State) -> tuple[list[Event], list[str]]:
    """快信号：精选仓库增量（star 激增 / 新 release / README 变更）。"""
    events: list[Event] = []
    failures: list[str] = []
    for repo in repo_cfg.repos:
        try:
            events.extend(_repo_events(client, repo, org_cfg, state))
        except Exception as e:  # noqa: BLE001 - 单仓库失败不阻塞整体
            failures.append(f"repo {repo}: {e}")
    return events, failures


def _collect_new_repo_events(client: GitHubClient, org_cfg: OrgConfig, state: State) -> tuple[list[Event], list[str]]:
    """慢信号：组织新仓库。"""
    events: list[Event] = []
    failures: list[str] = []
    for org in org_cfg.orgs:
        try:
            events.extend(_new_repo_events(client, org, org_cfg, state))
        except Exception as e:  # noqa: BLE001
            failures.append(f"org {org}: {e}")
    return events, failures


def _collect_trending_events(client: GitHubClient, repo_cfg: RepoConfig, state: State,
                             trending_days: int, trending_min_stars: int,
                             trending_limit: int) -> tuple[list[Event], list[str]]:
    """慢信号：GitHub Trending 榜单 + Search API 趋势代理。"""
    events: list[Event] = []
    failures: list[str] = []
    tracked = set(repo_cfg.repos)

    # GitHub Trending 榜单（主信号）：daily + weekly 两个维度
    try:
        seen_this_run: set[str] = set()  # 单次运行内去重，避免 daily/weekly 榜单重复
        for since in ("daily", "weekly"):
            for item in client.fetch_github_trending(since=since):
                full = item["full_name"]
                if full in tracked or full in seen_this_run or full in state.seen_new_repos:
                    continue
                if not passes_quality_gate(item):
                    continue  # 镜像/搬运/灰产等，拦下不进日报
                seen_this_run.add(full)
                events.append(Event(
                    kind="trending", repo=full,
                    title=full,  # 标题直接用仓库全名
                    url=item["html_url"],
                    detail=(item.get("description") or "")[:500],
                    stars=item["stargazers_count"],
                    language=item.get("language") or "",
                ))
    except Exception as e:  # noqa: BLE001
        failures.append(f"trending-page: {e}")

    # Search API 趋势代理（补充）：近 N 天新建 + star 达标
    try:
        for item in client.search_trending(days=trending_days, min_stars=trending_min_stars, limit=trending_limit):
            full = item["full_name"]
            if full in tracked or full in state.seen_new_repos:
                continue
            state.mark_seen(full)  # 记入 seen，避免同一趋势仓库跨日重复上报
            if not passes_quality_gate(item):
                continue  # 镜像/搬运/空描述等，拦下不进日报
            events.append(Event(
                kind="trending", repo=full,
                title=full,  # 标题直接用仓库全名，避免冗余前缀
                url=item["html_url"],
                detail=(item.get("description") or "")[:500],
                stars=item["stargazers_count"],
                topics=item.get("topics") or [],
                language=item.get("language") or "",
                license=(item.get("license") or {}).get("spdx_id") or "",
            ))
    except Exception as e:  # noqa: BLE001
        failures.append(f"trending-search: {e}")

    return events, failures


def collect_fast_signals(client: GitHubClient, org_cfg: OrgConfig, repo_cfg: RepoConfig, state: State,
                         readme_max_chars: int = 5000) -> tuple[list[Event], list[str]]:
    """采集快信号（变化频繁、适合高频）：精选仓库增量事件。"""
    events, failures = _collect_repo_events(client, org_cfg, repo_cfg, state)
    _enrich_events(client, events, readme_max_chars)
    return events, failures


def collect_slow_signals(client: GitHubClient, org_cfg: OrgConfig, repo_cfg: RepoConfig, state: State,
                         trending_days: int = 7, trending_min_stars: int = 50,
                         trending_limit: int = 20,
                         readme_max_chars: int = 5000) -> tuple[list[Event], list[str]]:
    """采集慢信号（变化缓慢、适合日频）：组织新仓库 + Trending 榜单 + Search 趋势。"""
    events: list[Event] = []
    failures: list[str] = []
    for fn, args in (
        (_collect_new_repo_events, (client, org_cfg, state)),
        (_collect_trending_events, (client, repo_cfg, state, trending_days, trending_min_stars, trending_limit)),
    ):
        ev, fa = fn(*args)
        events.extend(ev)
        failures.extend(fa)
    _enrich_events(client, events, readme_max_chars)
    return events, failures


def collect_events(client: GitHubClient, org_cfg: OrgConfig, repo_cfg: RepoConfig, state: State,
                   trending_days: int = 7, trending_min_stars: int = 50,
                   trending_limit: int = 20,
                   readme_max_chars: int = 5000) -> tuple[list[Event], list[str]]:
    """全量采集（快 + 慢信号）。单源失败记录到 failures，不影响其他来源。

    四路来源：
    1. 精选仓库增量（快信号：star 激增 / 新 release / README 变更）
    2. 组织新仓库（慢信号）
    3. GitHub Trending 榜单（慢信号主信号，保证日报每天有内容）
    4. Search API 趋势代理（慢信号补充，放宽到近 N 天新建）

    分频调度用 collect_fast_signals / collect_slow_signals 分别调用。
    采集完成后统一富化 README/topics。
    """
    events: list[Event] = []
    failures: list[str] = []
    for fn, args in (
        (_collect_repo_events, (client, org_cfg, repo_cfg, state)),
        (_collect_new_repo_events, (client, org_cfg, state)),
        (_collect_trending_events, (client, repo_cfg, state, trending_days, trending_min_stars, trending_limit)),
    ):
        ev, fa = fn(*args)
        events.extend(ev)
        failures.extend(fa)
    _enrich_events(client, events, readme_max_chars)
    return events, failures
