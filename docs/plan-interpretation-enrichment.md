# 技术解读富化与诚实化 实现计划

> **For agentic workers:** 按任务顺序逐个执行。步骤使用 checkbox（`- [ ]`）跟踪。每任务遵循 TDD：先写失败测试 → 实现 → 跑通 → commit。commit message 风格参考 `git log` 近期提交（中文为主）。

**Goal:** 让日报「技术解读」和架构图基于真实材料（README + topics + 真实语言/许可证）生成，禁止推测注水；顺带修复分析缓存指纹撞车 bug。

**Architecture:** 采集层为 Event 富化 README/topics/language/license（按 repo 去重、失败静默）→ payload 携带新材料 → prompt 诚实化（禁止推测、字数弹性、图可空）→ language/license 从 LLM 输出移除改由 Event 直填 → 指纹加 detail hash → 缓存版本升 v6 → 归档带 README。

**Tech Stack:** Python 3.11+ / requests / PyYAML / pytest

**设计文档:** [design-interpretation-enrichment.md](./design-interpretation-enrichment.md)

---

### Task 1: 配置项 readme_max_chars

**Files:**
- Modify: `src/config_loader.py`（Settings dataclass + load_settings）
- Modify: `config/settings.yaml`（analysis 段）
- Test: `tests/test_config_loader.py`

- [ ] **Step 1: 写失败测试**

在 `tests/test_config_loader.py` 末尾追加：

```python
def test_settings_reads_readme_max_chars(tmp_path):
    """analysis.readme_max_chars 应从 settings.yaml 读取，缺省为 5000。"""
    (tmp_path / "settings.yaml").write_text(
        "analysis:\n  readme_max_chars: 3000\n", encoding="utf-8"
    )
    from src.config_loader import load_settings
    s = load_settings(tmp_path)
    assert s.readme_max_chars == 3000


def test_settings_readme_max_chars_default(tmp_path):
    (tmp_path / "settings.yaml").write_text("analysis:\n  trending_days: 7\n", encoding="utf-8")
    from src.config_loader import load_settings
    s = load_settings(tmp_path)
    assert s.readme_max_chars == 5000
```

- [ ] **Step 2: 跑测试确认失败**

Run: `python -m pytest tests/test_config_loader.py -v`
Expected: FAIL，`TypeError: Settings.__init__() got an unexpected keyword argument 'readme_max_chars'` 或 AttributeError。

- [ ] **Step 3: 实现**

`src/config_loader.py` 的 `Settings` 增加字段（放在 `trending_limit` 之后、`fast_interval_hours` 之前，保持无默认值字段连续）：

```python
    trending_limit: int
    readme_max_chars: int = 5000   # 富化 README 截断长度；TPM 吃紧/超时降到 3000
    fast_interval_hours: int = 6
```

`load_settings` 的 return 中 `trending_limit=...` 之后加一行：

```python
        readme_max_chars=raw.get("analysis", {}).get("readme_max_chars", 5000),
```

`config/settings.yaml` 的 `analysis:` 段追加一行（放在 `trending_limit` 行之后）：

```yaml
  readme_max_chars: 5000      # 富化 README 截断长度；GLM 超时/限流时降到 3000
```

- [ ] **Step 4: 跑测试确认通过**

Run: `python -m pytest tests/test_config_loader.py -v`
Expected: PASS（含新 2 个测试）

- [ ] **Step 5: Commit**

```bash
git add src/config_loader.py config/settings.yaml tests/test_config_loader.py
git commit -m "feat: 新增 analysis.readme_max_chars 配置项，控制富化 README 截断长度"
```

---

### Task 2: Event 新字段 + 指纹加 detail hash

**Files:**
- Modify: `src/collector.py`（Event dataclass，约 L44-59）
- Test: `tests/test_collect_events.py`（重写 L369-377 的指纹测试）

注意：`test_event_fingerprint_stable_across_runs` 现有断言「detail 不同也同指纹」与新设计冲突，本任务重写该测试。

- [ ] **Step 1: 重写指纹测试（先失败）**

把 `tests/test_collect_events.py` 中 `test_event_fingerprint_stable_across_runs` 整体替换为：

```python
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
```

- [ ] **Step 2: 跑测试确认失败**

Run: `python -m pytest tests/test_collect_events.py::test_event_fingerprint_changes_with_detail tests/test_collect_events.py::test_event_has_enrichment_fields -v`
Expected: FAIL（指纹相同断言不成立 / Event 无 readme 属性）

- [ ] **Step 3: 实现**

`src/collector.py` 顶部 import 区加 `import hashlib`。`Event` dataclass 替换为：

```python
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
```

注意：dataclass 加 `list[str]` 字段需要 `from dataclasses import field`——collector.py 当前只 import 了 `dataclass`，补上 `field`。

- [ ] **Step 4: 跑测试确认通过**

Run: `python -m pytest tests/test_collect_events.py -v`
Expected: PASS。特别注意 `test_analyze_with_cache_*`（在 test_analyzer.py）不受影响：`ev()` 工厂 detail 固定为 "d"，指纹仍稳定。

- [ ] **Step 5: Commit**

```bash
git add src/collector.py tests/test_collect_events.py
git commit -m "feat: Event 新增富化字段，指纹加 detail 摘要修复缓存撞车"
```

---

### Task 3: 事件生成处就地填 topics/language/license

**Files:**
- Modify: `src/collector.py`（`_repo_events` L327-368、`_new_repo_events` L371-397、`_collect_trending_events` L424-472）
- Test: `tests/test_collect_events.py`

取值一律防御式（测试 stub 的 meta/item 可能没有这些键）：
- topics: `meta.get("topics") or []`
- language: `meta.get("language") or ""`
- license: `(meta.get("license") or {}).get("spdx_id") or ""`（真实 API 无许可证时 license 为 null）

- [ ] **Step 1: 写失败测试**

在 `tests/test_collect_events.py` 末尾追加：

```python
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
```

- [ ] **Step 2: 跑测试确认失败**

Run: `python -m pytest tests/test_collect_events.py -k enrichment -v`
Expected: FAIL（事件无这些字段值）

- [ ] **Step 3: 实现**

`_repo_events` 中三处 `Event(...)` 构造各加三行。star_spike 事件：

```python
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
```

new_release / readme_update 事件同样加这三行（detail 行保持不变）。

`_new_repo_events` 的 `Event(...)` 构造加：

```python
            topics=item.get("topics") or [],
            language=item.get("language") or "",
            license=(item.get("license") or {}).get("spdx_id") or "",
```

`_collect_trending_events` 中两处 `Event(...)`（Trending 榜单处、Search 代理处）：
- Search 代理处（item 来自 Search API）加同上三行。
- Trending 榜单处（item 来自 HTML 解析，无 topics/license）：只加 `language=item.get("language") or ""`，topics/license 留默认空（由 Task 4 的 `_enrich_events` 补）。

- [ ] **Step 4: 跑测试确认通过**

Run: `python -m pytest tests/test_collect_events.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/collector.py tests/test_collect_events.py
git commit -m "feat: 事件生成处就地填充 topics/language/license（API 现成字段）"
```

---

### Task 4: _enrich_events 统一富化（README + 补 topics）

**Files:**
- Modify: `src/collector.py`（新增 `_enrich_events`；`collect_events` / `collect_fast_signals` / `collect_slow_signals` 签名与收尾调用）
- Modify: `src/main.py`（三处调用传 `readme_max_chars=settings.readme_max_chars`）
- Test: `tests/test_collect_events.py`

- [ ] **Step 1: 写失败测试**

在 `tests/test_collect_events.py` 末尾追加：

```python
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
```

注意：`test_enrich_failure_silent` 中 trending Search 来源的 item 在 `search_trending` 分支会 `state.mark_seen`，不影响断言。

- [ ] **Step 2: 跑测试确认失败**

Run: `python -m pytest tests/test_collect_events.py -k enrich -v`
Expected: FAIL（collect_events 无 readme_max_chars 参数 / readme 为空 / topics 为空）

- [ ] **Step 3: 实现**

`src/collector.py` 新增函数（放在 `_repo_events` 之前）：

```python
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
```

三个采集入口函数加参数并在收尾调用：

```python
def collect_fast_signals(client: GitHubClient, org_cfg: OrgConfig, repo_cfg: RepoConfig, state: State,
                         readme_max_chars: int = 5000) -> tuple[list[Event], list[str]]:
    """采集快信号（变化频繁、适合高频）：精选仓库增量事件。"""
    events, failures = _collect_repo_events(client, org_cfg, repo_cfg, state)
    _enrich_events(client, events, readme_max_chars)
    return events, failures
```

```python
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
```

`collect_events` 同样加 `readme_max_chars: int = 5000` 参数，函数体末尾、return 前加 `_enrich_events(client, events, readme_max_chars)`，docstring 里补一句「采集完成后统一富化 README/topics」。

`src/main.py` 三处调用各传参。fast 分支：

```python
        events, failures = collect_fast_signals(
            client, org_cfg, repo_cfg, state,
            readme_max_chars=settings.readme_max_chars,
        )
```

slow / all 分支在现有 `trending_limit=settings.trending_limit,` 后各加一行：

```python
            readme_max_chars=settings.readme_max_chars,
```

- [ ] **Step 4: 跑测试确认通过**

Run: `python -m pytest tests/test_collect_events.py -v`
Expected: PASS（含 `test_single_source_failure_does_not_break_others`——BoomClient.get_repo 抛异常被 _enrich_events 静默吞掉，事件仍正常）

- [ ] **Step 5: Commit**

```bash
git add src/collector.py src/main.py tests/test_collect_events.py
git commit -m "feat: 统一富化 README/topics，按 repo 去重、失败静默降级"
```

---

### Task 5: payload 携带富化字段

**Files:**
- Modify: `src/analyzer.py`（`_events_payload` L116-122）
- Test: `tests/test_analyzer.py`

- [ ] **Step 1: 写失败测试**

在 `tests/test_analyzer.py` 末尾追加：

```python
def test_events_payload_carries_enrichment_fields():
    """payload 应携带 readme/topics/language/license，供 LLM 基于真实材料解读。"""
    from src.analyzer import _events_payload
    e = Event(kind="trending", repo="x/y", title="t", url="u", detail="d", stars=1,
              readme="README 内容", topics=["llm"], language="Python", license="MIT")
    payload = json.loads(_events_payload([e]))
    item = payload[0]
    assert item["readme"] == "README 内容"
    assert item["topics"] == ["llm"]
    assert item["language"] == "Python"
    assert item["license"] == "MIT"
```

- [ ] **Step 2: 跑测试确认失败**

Run: `python -m pytest tests/test_analyzer.py::test_events_payload_carries_enrichment_fields -v`
Expected: FAIL（KeyError: 'readme'）

- [ ] **Step 3: 实现**

`_events_payload` 替换为：

```python
def _events_payload(events: list[Event]) -> str:
    items = [
        {"index": i, "repo": e.repo, "kind": e.kind, "title": e.title,
         "detail": e.detail[:1000], "stars": e.stars,
         "readme": e.readme, "topics": e.topics,
         "language": e.language, "license": e.license}
        for i, e in enumerate(events)
    ]
    return json.dumps(items, ensure_ascii=False, indent=2)
```

（readme 已在采集层截断到 readme_max_chars，payload 不再二次截断。）

- [ ] **Step 4: 跑测试确认通过**

Run: `python -m pytest tests/test_analyzer.py::test_events_payload_carries_enrichment_fields -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/analyzer.py tests/test_analyzer.py
git commit -m "feat: LLM payload 携带 README/topics/语言/许可证真实材料"
```

---

### Task 6: Prompt 诚实化重写

**Files:**
- Modify: `src/analyzer.py`（PROMPT 常量 L35-87）
- Test: `tests/test_analyzer.py`

- [ ] **Step 1: 写失败测试**

在 `tests/test_analyzer.py` 末尾追加：

```python
def test_prompt_enforces_grounded_writing():
    """prompt 应禁止推测、允许字数弹性、允许 diagram 为空，且不再让 LLM 猜语言/许可证。"""
    from src.analyzer import PROMPT
    assert "README 未披露" in PROMPT          # 未披露实现的明示写法
    assert "禁止推测" in PROMPT
    assert "领域常识" not in PROMPT           # 删掉旧的「基于领域常识合理推断」
    assert "- language:" not in PROMPT        # 语言/许可证不再由 LLM 输出
    assert "- license:" not in PROMPT
    assert "空字符串" in PROMPT               # diagram 允许为空
```

- [ ] **Step 2: 跑测试确认失败**

Run: `python -m pytest tests/test_analyzer.py::test_prompt_enforces_grounded_writing -v`
Expected: FAIL（多个断言不成立）

- [ ] **Step 3: 实现**

`PROMPT` 常量整体替换为：

```python
PROMPT = """你是技术雷达分析师，读者是做技术预研的工程师。下面是今日 GitHub 上值得关注的事件列表（JSON）。
每条事件包含：repo（仓库名）、kind（事件类型）、title、detail（事件详情）、stars、
readme（完整 README，可能为空）、topics（GitHub 标签）、language、license。
请逐条给出中文分析，严格输出 JSON 数组（不要输出任何解释文字，不要用 markdown 代码块包裹），每项包含：

- index: 输入事件的 index（原样返回，必须为整数）
- summary: 一句话定位（<=50字）：这个仓库/动态是什么
- tldr: 一句话结论（<=40字）：这条动态对读者最重要的一个判断（比 summary 更"结论式"）
- category: 技术分类，从以下选择（只允许这 7 个值之一）: AI基础设施 / 大模型 / 数据库 / DevOps / 前端 / 安全 / 其他
- keywords: 技术关键词数组（3~6 个，如 ["RAG", "向量数据库", "Agent"]）
- related: 关联/竞品项目数组（2~4 个主流同领域项目名，如 ["LangChain", "LlamaIndex"]；
  此字段允许基于你的领域知识给出）
- action_urgency: 跟进紧迫度，只能是 "高" / "中" / "低" 三者之一（高=近期技术浪潮核心，低=边缘/小众）
- highlights: 亮点（<=80字）：技术上有什么值得注意的点
- recommendation: 推荐理由（<=50字）：为什么今天值得关注
- interpretation: 技术解读，中文长文，**必须是纯文本字符串**（绝对不能输出成 dict/json/py
  字面量，如 {{'标题': '内容'}} 这种是严重错误）。必须包含以下 5 段且用「【】」小标题分段，段标题与
  正文直接连写成自然段落（例如「【背景与趋势】随着AI技术的发展...」）：
  【背景与趋势】基于 readme/detail/topics 可确认的行业背景、项目定位、它想抓住的趋势
  【解决什么问题】readme 中明确描述的痛点与使用场景，落到具体场景而非泛泛而谈
  【核心机制】readme 中实际出现的关键技术点、模块名、技术栈、关键 API、数据流、本次更新的具体改动；
    readme 未披露实现细节时，写「README 未披露具体实现」并转向可确认的信息，**禁止推测**
  【与竞品的关系】与同领域主流方案（可参考 related 候选）的差异与定位，各自的取舍与适用边界
  【值不值得跟进】适合谁跟进、落地成本、潜在风险、具体的接入方式或替代方案建议
- diagram: 一段 Mermaid 代码，描述该项目的核心技术架构或关键数据流。要求：
  1. 根据项目性质选择最贴切的图型（不是所有项目都用 flowchart）：
     - 处理流水线 / 数据流（如爬虫、ETL、消息队列）→ flowchart LR 或 TB
     - 组件间有明确时序交互（如协议、请求-响应、RPC 调用链）→ sequenceDiagram
     - 有状态机 / 生命周期（如任务调度、连接状态、编译阶段）→ stateDiagram-v2
     - 面向对象 / 模块关系清晰（如 SDK、框架）→ classDiagram
  2. 节点/参与者文字用中文且精炼（<=10字），数量 6~15 个
  3. 各图型的语法红线（务必遵守，否则图无法渲染）：
     - flowchart：节点用 中文[标签] 或 中文("标签") 包裹；箭头用 --> 或 -->|文字|；subgraph 可以用于分组
     - sequenceDiagram：**绝不能用 subgraph**（时序图不支持分组）；参与者必须用
       `participant 名称` 声明，且**名称不能含空格**（用下划线或驼峰，如 "Developer"、
       "CI_CD系统"、"智能体引擎"）；箭头用 ->> 或 -->>；**每条交互箭头后必须带 ": 消息文本"**，
       不能只写 `A->>B`（缺消息会解析报错）；也不能在交互行里用 flowchart 的 `A[标签]` 节点语法
     - stateDiagram-v2：状态用 中文: 描述 或 state 中文 {{ }}，转移用 -->；不能与 flowchart 混用箭头
     - classDiagram：**类定义关键字必须用小写 `class`**（大写 Class 会被当类名导致报错）；
       类名不含空格；成员必须用 `类名 {{ 成员 }}` 或 `类名 : +成员` 包裹，**不能把 +成员 顶格裸写**
       在 class 声明之后；方法/属性用 +方法名() 或 +属性: 类型
  4. 只输出 mermaid 代码本身，不含 ``` 围栏，不要有任何解释文字
  5. 图必须基于 readme 中实际出现的模块名、数据流、依赖关系绘制，体现「核心技术机制」；
     readme 未披露架构信息时，diagram 返回空字符串，**禁止画「输入→模型→输出」式万能模板**

要求：
1. interpretation 只能基于给定的 readme/detail/topics 写作。材料充实写 500~800 字；
   材料贫瘠（readme 为空或信息量低）可缩至 200~300 字，宁缺毋滥，
   禁止空话套话、禁止推测 readme 未披露的实现细节。
2. interpretation 要连成有信息量的段落，不要写成要点列表。
3. related 字段允许基于你的领域知识给出主流同领域项目。
4. diagram 必须是语法正确的 mermaid，或空字符串。
5. 不要编造具体版本号或精确数字。

事件列表：
{events}
"""
```

同时更新文件顶部注释块中 v5 之后加一行版本说明（下一步 Task 8 会改版本号，这里先加注释）：

```python
# v6：prompt 诚实化（禁止推测、字数弹性、diagram 可空）；language/license 改为 Event 直填；
#     Event 指纹加 detail 摘要。旧缓存全部失效重算。
```

- [ ] **Step 4: 跑测试确认通过**

Run: `python -m pytest tests/test_analyzer.py::test_prompt_enforces_grounded_writing -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/analyzer.py tests/test_analyzer.py
git commit -m "feat: prompt 诚实化——禁止推测、字数弹性、架构图无料可空"
```

---

### Task 7: language/license 落 Analysis（Event 直填）

**Files:**
- Modify: `src/analyzer.py`（`_parse_analyses` L174-188、`_noop_analysis` L432-438）
- Test: `tests/test_analyzer.py`（更新 L294-306 附近既有测试）

注意：`tests/test_analyzer.py` 现有测试（约 L299-306）构造 LLM 返回 `"language": "Rust", "license": "MIT"` 并断言进入 Analysis——与新设计冲突，本任务改写它。

- [ ] **Step 1: 改写既有测试 + 新增降级测试（先失败）**

把该测试改写为（找到含 `"tldr": "结论", "language": "Rust", "license": "MIT"` 的测试函数，整体替换）：

```python
def test_parse_analyses_language_license_come_from_event():
    """language/license 以 Event（GitHub API 真实值）为准，LLM 输出的猜测被忽略。"""
    events = [Event(kind="trending", repo="a/b", title="t", url="u", detail="d", stars=1,
                    language="Python", license="Apache-2.0")]
    raw = json.dumps([{
        "index": 0, "summary": "s", "category": "数据库",
        "highlights": "h", "recommendation": "r",
        "tldr": "结论", "language": "Rust", "license": "MIT",  # LLM 猜测，应被忽略
        "keywords": ["k"], "related": ["r1"], "action_urgency": "高",
    }])
    result = _parse_analyses(raw, events)
    assert result[0].language == "Python"
    assert result[0].license == "Apache-2.0"
```

并在其后追加：

```python
def test_noop_analysis_carries_event_language_license():
    """降级条目也展示真实语言/许可证（Event 直填，不依赖 LLM）。"""
    e = Event(kind="trending", repo="x/y", title="t", url="u", detail="d", stars=1,
              language="Go", license="MIT")
    a = NoopAnalyzer().analyze([e])[0]
    assert a.language == "Go"
    assert a.license == "MIT"
```

- [ ] **Step 2: 跑测试确认失败**

Run: `python -m pytest tests/test_analyzer.py -k "language_license" -v`
Expected: FAIL（当前实现取 LLM 输出的 Rust/MIT；noop 不填 language）

- [ ] **Step 3: 实现**

`_parse_analyses` 中 `Analysis(...)` 构造的两行改为取 event：

```python
            language=events[index].language,
            license=events[index].license,
```

`_noop_analysis` 改为：

```python
def _noop_analysis(e: Event) -> Analysis:
    """降级产物：用原始信息填充，明确打标 degraded。"""
    return Analysis(
        event=e, summary=e.title, category="未分类",
        highlights=e.detail[:200], recommendation="",
        interpretation="", degraded=True,
        language=e.language, license=e.license,
    )
```

- [ ] **Step 4: 跑测试确认通过**

Run: `python -m pytest tests/test_analyzer.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/analyzer.py tests/test_analyzer.py
git commit -m "feat: language/license 改用 GitHub API 真实值，不再由 LLM 猜测"
```

---

### Task 8: 缓存版本升 v6

**Files:**
- Modify: `src/analyzer.py`（L33 `ANALYSIS_SCHEMA_VERSION`）
- Test: `tests/test_analyzer.py`

- [ ] **Step 1: 写失败测试**

在 `tests/test_analyzer.py` 末尾追加：

```python
def test_analysis_schema_version_is_6():
    """prompt 结构 / 字段来源 / 指纹规则均变，缓存版本应为 v6（旧缓存失效重算）。"""
    from src.analyzer import ANALYSIS_SCHEMA_VERSION
    assert ANALYSIS_SCHEMA_VERSION == 6
```

- [ ] **Step 2: 跑测试确认失败**

Run: `python -m pytest tests/test_analyzer.py::test_analysis_schema_version_is_6 -v`
Expected: FAIL（当前为 5）

- [ ] **Step 3: 实现**

`src/analyzer.py`：

```python
ANALYSIS_SCHEMA_VERSION = 6
```

- [ ] **Step 4: 跑测试确认通过**

Run: `python -m pytest tests/test_analyzer.py -v`
Expected: PASS

顺手修一个语义不准的既有断言：`test_analyze_with_cache_does_not_cache_degraded`（约 L445-451）中 `state.get_cached_analysis("x/y|trending")` 硬编码了旧指纹格式（新格式含 hash，该 key 恒为 None，断言恒通过但语义失效）。替换为：

```python
    analyze_with_cache(a, events, state)
    assert state.analysis_cache == {}  # 降级不缓存
```

- [ ] **Step 5: Commit**

```bash
git add src/analyzer.py tests/test_analyzer.py
git commit -m "chore: 分析缓存版本升 v6，修正降级不写缓存的测试断言"
```

---

### Task 9: archive_docs 归档带 README

**Files:**
- Modify: `src/reporter.py`（`archive_docs` L206-220）
- Test: `tests/test_reporter.py`

- [ ] **Step 1: 写失败测试**

在 `tests/test_reporter.py` 末尾追加：

```python
def test_archive_docs_includes_readme(tmp_path):
    """归档应带上 README 摘录，便于追溯 LLM 当时看到的材料。"""
    a = ana("owner/repo", "大模型")
    a.event.readme = "# 项目 README\n核心模块 A -> B"
    written = archive_docs([a], tmp_path, DAY)
    content = written[0].read_text(encoding="utf-8")
    assert "## README 摘录" in content
    assert "核心模块 A -> B" in content


def test_archive_docs_without_readme_unchanged(tmp_path):
    """无 README 时归档内容不含 README 段（保持原样）。"""
    written = archive_docs([ana("owner/repo2", "大模型")], tmp_path, DAY)
    content = written[0].read_text(encoding="utf-8")
    assert "README 摘录" not in content
```

- [ ] **Step 2: 跑测试确认失败**

Run: `python -m pytest tests/test_reporter.py -k archive -v`
Expected: FAIL（无 README 段）

- [ ] **Step 3: 实现**

`archive_docs` 的 `path.write_text(...)` 调用替换为：

```python
        body = f"# {a.event.title}\n\n来源: {a.event.url}\n\n---\n\n{_redact(a.event.detail)}\n"
        if a.event.readme:
            body += f"\n## README 摘录\n\n{_redact(a.event.readme)}\n"
        path.write_text(body, encoding="utf-8")
```

- [ ] **Step 4: 跑测试确认通过**

Run: `python -m pytest tests/test_reporter.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/reporter.py tests/test_reporter.py
git commit -m "feat: 事件归档附带 README 摘录，便于追溯 LLM 输入材料"
```

---

### Task 10: 全量回归 + 实跑验证

**Files:** 无（仅验证）

- [ ] **Step 1: 全量测试**

Run: `python -m pytest tests/ -v`
Expected: 全部 PASS

- [ ] **Step 2: 本地 dry-run 实跑（可选，需 GITHUB_TOKEN + LLM key）**

Run: `python -m src.main --dry-run --signal slow`
Expected: 日报正常产出；抽查 1~2 条 trending 事件的技术解读：【核心机制】出现 README 中的真实模块名或「README 未披露具体实现」，无「预计将包括」式推测；信息不足的仓库 diagram 为空、解读篇幅明显缩短。

- [ ] **Step 3: 观察项记录**

若实跑出现 GLM 超时（read timeout）或 429：把 `config/settings.yaml` 的 `readme_max_chars` 降到 3000 重跑；仍超时则下一步考虑 BATCH_SIZE 6→4（不在本计划范围，记录到日报/复盘）。
