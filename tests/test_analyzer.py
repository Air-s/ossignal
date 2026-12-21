import json
import re

import pytest

from src.analyzer import (
    Analysis,
    BaseAnalyzer,
    FallbackAnalyzer,
    GitHubModelsAnalyzer,
    NoopAnalyzer,
    _parse_analyses,
    _sanitize_mermaid,
    _strip_code_fence,
    analyze_with_cache,
    create_analyzer,
)
from src.collector import Event
from src.config_loader import Settings
from src.state import State


def ev(repo="a/b", kind="new_release"):
    return Event(kind=kind, repo=repo, title="t", url="u", detail="d", stars=1)


def settings(provider="auto"):
    return Settings(
        llm_provider=provider,
        github_models_model="m-gh",
        gemini_model="m-gem",
        openai_model="glm-4-flash",
        backup_model="glm-4-flash",
        max_items_per_run=30,
        trending_days=1,
        trending_min_stars=100,
        trending_limit=20,
        notifier_enabled=False,
        notifier_type="feishu",
    )


def test_parse_analyses_handles_json_code_fence():
    events = [ev()]
    raw = "```json\n" + json.dumps([{
        "index": 0, "repo": "a/b", "summary": "s", "category": "数据库",
        "highlights": "h", "recommendation": "r",
    }]) + "\n```"
    result = _parse_analyses(raw, events)
    assert len(result) == 1
    assert result[0].category == "数据库"
    assert result[0].event is events[0]


def test_parse_analyses_skips_out_of_range_index():
    events = [ev()]
    raw = json.dumps([{"index": 9, "repo": "a/b", "summary": "s", "category": "c", "highlights": "h", "recommendation": "r"}])
    assert _parse_analyses(raw, events) == []


def test_noop_analyzer_passthrough():
    events = [ev("x/y", "trending")]
    result = NoopAnalyzer().analyze(events)
    assert len(result) == 1
    assert result[0].category == "未分类"
    assert result[0].event is events[0]


def test_create_analyzer_auto_ignores_gemini_key(monkeypatch):
    """auto 下主 provider 是智谱（OpenAI 兼容），不再自动优先 Gemini。
    仅设 GEMINI_API_KEY 而无 OPENAI_* 时，应降级为 Noop（Gemini 只在 provider=gemini 时启用）。"""
    monkeypatch.setenv("GITHUB_TOKEN", "t")
    monkeypatch.setenv("GEMINI_API_KEY", "g")
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_BASE_URL", raising=False)
    monkeypatch.delenv("BACKUP_API_KEY", raising=False)
    a = create_analyzer(settings("auto"))
    assert isinstance(a, NoopAnalyzer)


def test_create_analyzer_auto_uses_openai_compat_without_gemini(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "k")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://x.example/v1")
    a = create_analyzer(settings("auto"))
    assert type(a).__name__ == "OpenAICompatAnalyzer"


def test_create_analyzer_explicit_openai(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "k")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://x.example/v1")
    a = create_analyzer(settings("openai"))
    assert type(a).__name__ == "OpenAICompatAnalyzer"


def test_create_analyzer_github_models_deprecated_routes_to_noop(monkeypatch):
    # github-models 已退役，应不再走 GitHubModelsAnalyzer
    monkeypatch.setenv("GITHUB_TOKEN", "t")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert isinstance(create_analyzer(settings("github-models")), NoopAnalyzer)


def test_create_analyzer_explicit_gemini_without_key_is_noop(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert isinstance(create_analyzer(settings("gemini")), NoopAnalyzer)


def test_create_analyzer_openai_provider(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "k")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://x.example/v1")
    a = create_analyzer(settings("openai"))
    assert type(a).__name__ == "OpenAICompatAnalyzer"


def test_create_analyzer_noop_without_keys(monkeypatch):
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert isinstance(create_analyzer(settings("auto")), NoopAnalyzer)


def test_create_analyzer_provider_none_short_circuits(monkeypatch):
    monkeypatch.setenv("GITHUB_TOKEN", "t")
    assert isinstance(create_analyzer(settings("none")), NoopAnalyzer)


# ---- 主备双 provider 降级 ----

class _StubAnalyzer(BaseAnalyzer):
    """可指定每条事件成功/失败的假 analyzer，用于验证 fallback 切换。"""

    def __init__(self, succeed: bool):
        super().__init__()
        self.succeed = succeed
        self.calls = 0

    def analyze(self, events):
        self.calls += 1
        out = []
        for e in events:
            if self.succeed:
                out.append(Analysis(event=e, summary=f"ok-{e.repo}", category="其他",
                                    highlights="h", recommendation="r"))
            else:
                out.append(Analysis(event=e, summary="", category="未分类",
                                    highlights="", recommendation="", degraded=True))
        return out


def test_fallback_uses_primary_when_primary_succeeds():
    primary = _StubAnalyzer(succeed=True)
    backup = _StubAnalyzer(succeed=True)
    fa = FallbackAnalyzer([primary, backup])
    result = fa.analyze([ev("a/b")])
    assert primary.calls == 1
    assert backup.calls == 0          # 主成功，备胎不调用
    assert result[0].degraded is False
    assert result[0].summary == "ok-a/b"


def test_fallback_switches_to_backup_when_primary_fails():
    primary = _StubAnalyzer(succeed=False)
    backup = _StubAnalyzer(succeed=True)
    fa = FallbackAnalyzer([primary, backup])
    result = fa.analyze([ev("a/b")])
    assert primary.calls == 1
    assert backup.calls == 1          # 主失败，切到备胎
    assert result[0].degraded is False
    assert result[0].summary == "ok-a/b"


def test_fallback_degrades_when_all_providers_fail():
    primary = _StubAnalyzer(succeed=False)
    backup = _StubAnalyzer(succeed=False)
    fa = FallbackAnalyzer([primary, backup])
    result = fa.analyze([ev("a/b")])
    assert result[0].degraded is True  # 主备都失败，最终降级
    assert len(fa.last_errors) == 1


def test_fallback_preserves_input_order_on_partial_failure():
    """主 provider 只成功一部分时，失败条目交备胎，输出顺序仍与输入一致。"""
    primary = _StubAnalyzer(succeed=True)
    primary.degraded_for = {"x/z"}   # 只让 x/z 失败

    def _analyze(events):
        primary.calls += 1
        out = []
        for e in events:
            if e.repo in primary.degraded_for:
                out.append(Analysis(event=e, summary="", category="未分类",
                                    highlights="", recommendation="", degraded=True))
            else:
                out.append(Analysis(event=e, summary=f"ok-{e.repo}", category="其他",
                                    highlights="h", recommendation="r"))
        return out

    primary.analyze = _analyze
    backup = _StubAnalyzer(succeed=True)
    fa = FallbackAnalyzer([primary, backup])
    result = fa.analyze([ev("x/y"), ev("x/z")])
    assert [x.event.repo for x in result] == ["x/y", "x/z"]
    assert result[0].summary == "ok-x/y"       # 主成功
    assert result[1].summary == "ok-x/z"       # 备胎补上
    assert result[0].degraded is False
    assert result[1].degraded is False


def test_fallback_empty_providers_degrades_all():
    fa = FallbackAnalyzer([])
    result = fa.analyze([ev("a/b")])
    assert result[0].degraded is True


def test_create_analyzer_auto_prefers_zhipu_with_backup(monkeypatch):
    """auto 下：主=智谱，备胎也配置时返回 FallbackAnalyzer。"""
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "k")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://open.bigmodel.cn/api/paas/v4")
    monkeypatch.setenv("BACKUP_API_KEY", "bk")
    monkeypatch.setenv("BACKUP_BASE_URL", "https://backup.example/v1")
    a = create_analyzer(settings("auto"))
    assert isinstance(a, FallbackAnalyzer)
    assert len(a.providers) == 2
    assert a.providers[0].model == "glm-4-flash"  # 默认智谱模型


def test_create_analyzer_auto_without_backup_is_single_primary(monkeypatch):
    """auto 下：只配主 provider、无备胎时，返回单个 OpenAICompatAnalyzer（非 fallback）。"""
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "k")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://open.bigmodel.cn/api/paas/v4")
    a = create_analyzer(settings("auto"))
    assert type(a).__name__ == "OpenAICompatAnalyzer"
    assert a.model == "glm-4-flash"


# ---- 健壮性新增测试 ----

def test_strip_code_fence_tolerates_preamble_text():
    raw = '好的，以下是结果：\n```json\n[{"index": 0}]\n```'
    assert _strip_code_fence(raw).startswith("[")


def test_strip_code_fence_handles_uppercase_and_space():
    assert _strip_code_fence('```JSON\n[{"index": 0}]\n```').startswith("[")
    assert _strip_code_fence('``` json\n[{"index": 0}]\n```').startswith("[")


def test_strip_code_fence_empty_returns_empty():
    assert _strip_code_fence("") == ""
    assert _strip_code_fence("   ") == ""


def test_parse_analyses_empty_content_raises():
    with pytest.raises(ValueError):
        _parse_analyses("", [ev()])


def test_parse_analyses_non_json_raises():
    with pytest.raises(ValueError):
        _parse_analyses("this is not json at all", [ev()])


def test_parse_analyses_returns_interpretation_field():
    raw = json.dumps([{
        "index": 0, "summary": "s", "category": "数据库",
        "highlights": "h", "recommendation": "r", "interpretation": "解读内容",
    }])
    result = _parse_analyses(raw, [ev()])
    assert result[0].interpretation == "解读内容"
    assert result[0].degraded is False


def test_parse_analyses_normalizes_unknown_category():
    raw = json.dumps([{"index": 0, "category": "不存在的分类"}])
    result = _parse_analyses(raw, [ev()])
    assert result[0].category == "其他"


def test_parse_analyses_passes_diagram_field():
    raw = json.dumps([{
        "index": 0, "summary": "s", "category": "数据库",
        "diagram": "flowchart LR\n  A-->B",
    }])
    result = _parse_analyses(raw, [ev()])
    assert result[0].diagram == "flowchart LR\n  A-->B"


def test_parse_analyses_strips_mermaid_fence_from_diagram():
    raw = json.dumps([{
        "index": 0, "diagram": "```mermaid\nflowchart LR\n  A-->B\n```",
    }])
    result = _parse_analyses(raw, [ev()])
    assert result[0].diagram == "flowchart LR\n  A-->B"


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


def test_noop_analysis_carries_event_language_license():
    """降级条目也展示真实语言/许可证（Event 直填，不依赖 LLM）。"""
    e = Event(kind="trending", repo="x/y", title="t", url="u", detail="d", stars=1,
              language="Go", license="MIT")
    a = NoopAnalyzer().analyze([e])[0]
    assert a.language == "Go"
    assert a.license == "MIT"


def test_parse_analyses_normalizes_invalid_urgency():
    raw = json.dumps([{"index": 0, "action_urgency": "紧急"}])
    result = _parse_analyses(raw, [ev()])
    assert result[0].action_urgency == "中"


def test_github_models_analyzer_handles_empty_content(monkeypatch):
    """HTTP 层 mock：content 为空时应降级而非崩溃。"""
    import src.analyzer as az

    class Resp:
        def json(self):
            return {"choices": [{"message": {"content": ""}}]}
        status_code = 200

        def raise_for_status(self):
            pass

    monkeypatch.setattr(az.requests, "post", lambda *a, **k: Resp())
    a = GitHubModelsAnalyzer("t", "m")
    result = a.analyze([ev()])
    assert len(result) == 1
    assert result[0].degraded is True
    assert len(a.last_errors) == 1


def test_github_models_analyzer_success(monkeypatch):
    import src.analyzer as az

    good = json.dumps([{
        "index": 0, "summary": "s", "category": "大模型",
        "highlights": "h", "recommendation": "r", "interpretation": "i",
    }])

    class Resp:
        status_code = 200

        def json(self):
            return {"choices": [{"message": {"content": good}}]}

        def raise_for_status(self):
            pass

    monkeypatch.setattr(az.requests, "post", lambda *a, **k: Resp())
    a = GitHubModelsAnalyzer("t", "m")
    result = a.analyze([ev()])
    assert len(result) == 1
    assert result[0].degraded is False
    assert result[0].summary == "s"
    assert a.last_errors == []


def test_github_models_analyzer_retries_then_degrades(monkeypatch):
    import src.analyzer as az

    calls = {"n": 0}

    class BadResp:
        status_code = 500

        def raise_for_status(self):
            raise Exception("500")

    def fake_post(*a, **k):
        calls["n"] += 1
        return BadResp()

    monkeypatch.setattr(az.requests, "post", fake_post)
    monkeypatch.setattr(az, "_backoff", lambda attempt: None)  # 免等待
    a = GitHubModelsAnalyzer("t", "m")
    result = a.analyze([ev()])
    assert calls["n"] >= 2  # 至少重试过
    assert len(result) == 1
    assert result[0].degraded is True


# ---- 分析缓存复用 ----

class CountingAnalyzer(BaseAnalyzer):
    """记录 analyze 调用次数的假 analyzer，用于验证缓存命中不重复调 LLM。"""

    def __init__(self):
        super().__init__()
        self.calls = 0

    def analyze(self, events):
        self.calls += 1
        return [
            Analysis(event=e, summary=f"解读-{e.repo}", category="其他",
                     highlights="h", recommendation="r", interpretation="i", diagram="")
            for e in events
        ]


def test_analyze_with_cache_reuses_previous_analysis():
    """同一事件第二次分析应命中缓存，不再调 LLM。"""
    state = State()
    events = [ev("x/y", "trending")]
    a = CountingAnalyzer()

    r1 = analyze_with_cache(a, events, state)
    assert a.calls == 1
    assert r1[0].summary == "解读-x/y"

    # 第二次：同指纹事件，应命中缓存，不调 LLM
    r2 = analyze_with_cache(a, [ev("x/y", "trending")], state)
    assert a.calls == 1                      # 仍只有 1 次 LLM 调用
    assert r2[0].summary == "解读-x/y"       # 复用上次解读
    assert r2[0].degraded is False


def test_analyze_with_cache_calls_llm_for_new_events():
    """新事件（未命中缓存）应调 LLM。"""
    state = State()
    a = CountingAnalyzer()
    analyze_with_cache(a, [ev("x/y", "trending")], state)
    analyze_with_cache(a, [ev("x/z", "new_release")], state)
    assert a.calls == 2


def test_analyze_with_cache_preserves_input_order():
    """缓存命中与未命中混合时，输出顺序应与输入一致。"""
    state = State()
    a = CountingAnalyzer()
    # 先缓存 x/y
    analyze_with_cache(a, [ev("x/y", "trending")], state)
    # 混合：x/y 命中缓存，x/z 未命中
    r = analyze_with_cache(a, [ev("x/y", "trending"), ev("x/z", "new_release")], state)
    assert [x.event.repo for x in r] == ["x/y", "x/z"]
    assert r[0].summary == "解读-x/y"   # 缓存
    assert r[1].summary == "解读-x/z"   # 新分析


def test_analyze_with_cache_does_not_cache_degraded():
    """降级产物不写缓存，下次仍会重试 LLM。"""
    state = State()
    a = NoopAnalyzer()  # 全部降级
    events = [ev("x/y", "trending")]
    analyze_with_cache(a, events, state)
    assert state.analysis_cache == {}  # 降级不缓存


# ---- _sanitize_mermaid 校验修复 ----

def test_sanitize_sequence_removes_subgraph():
    d = """sequenceDiagram
subgraph 采集层
    采集器
end
participant 智能体引擎
智能体引擎->采集器: 请求
采集器->智能体引擎: 返回
"""
    out = _sanitize_mermaid(d)
    assert "subgraph" not in out
    assert "end" not in out
    assert "智能体引擎->采集器" in out


def test_sanitize_sequence_removes_subgraph_inner_content():
    """subgraph 块内的节点行也应一并丢弃（避免残留游离节点名）。"""
    d = """sequenceDiagram
subgraph 采集层
    采集器
    知识库管理系统
end
智能体引擎->采集器: 请求信息
"""
    out = _sanitize_mermaid(d)
    lines = out.splitlines()
    assert "subgraph" not in out
    # 块内节点「知识库管理系统」不应作为独立行残留（它在交互行里没出现，所以应完全消失）
    assert "知识库管理系统" not in out
    # 采集器 只应出现在交互行里（->采集器），不应作为独立节点行残留
    assert "采集器" not in [l.strip() for l in lines if "->" not in l]
    assert "智能体引擎->采集器" in out


def test_sanitize_sequence_fixes_participant_with_spaces():
    d = """sequenceDiagram
 participant Superpowers Framework
 participant Developer
 Developer->>Superpowers Framework: Task
"""
    out = _sanitize_mermaid(d)
    # 含空格的 participant 名被拆成 id as 显示名
    assert "Superpowers_Framework as Superpowers Framework" in out
    assert "Developer->>Superpowers_Framework" in out


def test_sanitize_flowchart_replaces_sequence_arrow():
    d = """flowchart LR
  代码库->>代码提交
  代码提交->>LLM Agent
"""
    out = _sanitize_mermaid(d)
    assert "->>" not in out
    assert "代码库-->代码提交" in out


def test_sanitize_flowchart_keeps_normal_arrow():
    d = "flowchart LR\n  A-->B"
    out = _sanitize_mermaid(d)
    assert "A-->B" in out


def test_sanitize_flowchart_fixes_pipe_arrow():
    """flowchart 行首 |--> 箭头（前面缺源节点）→ 连成合法链式箭头。"""
    d = """flowchart LR
subgraph 训练过程
    Start((开始))
    |--> 训练数据准备
    |--> 训练模型
    |--> End((结束))
end
"""
    out = _sanitize_mermaid(d)
    # 行首 |--> 应被修复，不再有孤立的 |--> 
    assert "|-->" not in out
    # 应连成链式：Start --> 训练数据准备 等
    assert "Start((开始)) --> 训练数据准备" in out
    assert "训练数据准备 --> 训练模型" in out


def test_sanitize_flowchart_keeps_pipe_label_arrow():
    """正常的 A -->|文字| B 带标签箭头不应被误伤。"""
    d = "flowchart LR\n  A -->|是| B"
    out = _sanitize_mermaid(d)
    assert "A -->|是| B" in out


def test_sanitize_flowchart_fixes_colon_label_and_spaces():
    """flowchart 的 `A --> B: 文字` 与含空格节点名都要修成合法语法。"""
    d = "flowchart\n  User --> App: Input\n  App --> GPU VRAM"
    out = _sanitize_mermaid(d)
    assert out.startswith("flowchart TD")
    assert "User -->|Input| App" in out
    assert 'GPU_VRAM["GPU VRAM"]' in out


def test_sanitize_sequence_fixes_bare_step_lines():
    """时序图里裸写 `A: 文字`（缺箭头）→ 转成自消息。"""
    d = "sequenceDiagram\nparticipant A\nA: 开始处理\nA->>A: 完成"
    out = _sanitize_mermaid(d)
    assert "A->>A: 开始处理" in out


def test_strip_bare_mermaid_word_in_diagram():
    """模型不加围栏、只写一行 mermaid 时也要剥掉。"""
    raw = json.dumps([{"index": 0, "diagram": "mermaid\nflowchart TD\n  A-->B"}])
    result = _parse_analyses(raw, [ev()])
    assert result[0].diagram.startswith("flowchart TD")


def test_sparse_readme_goes_direct_and_drops_invented_artifacts():
    """稀疏 README 走单段直写，且模型编的图/竞品被确定性丢弃。"""
    from src.analyzer import BaseAnalyzer

    class _Stub(BaseAnalyzer):
        def __init__(self):
            super().__init__()
            self.prompts = []

        def _call_llm(self, prompt, max_tokens):
            self.prompts.append(prompt)
            return json.dumps([{
                "index": 0, "summary": "做 X", "category": "其他",
                "interpretation": "【项目定位】做 X。【它提供什么】提供 A 和 B。【适合谁与风险】适合需要 A 的团队。",
                "diagram": "flowchart LR\n  A-->B", "related": ["Y：同类"],
            }], ensure_ascii=False)

    stub = _Stub()
    result = stub.analyze([ev()])  # readme 为空 → 稀疏
    assert len(stub.prompts) == 1
    assert "README 缺失或非常稀疏" in stub.prompts[0]
    assert result[0].degraded is False
    assert result[0].diagram == ""
    assert result[0].related == []


def test_extraction_failure_falls_back_to_direct():
    """事实抽取失败时不降级，改走单段直写。"""
    from src.analyzer import BaseAnalyzer

    class _Stub(BaseAnalyzer):
        def __init__(self):
            super().__init__()
            self.prompts = []

        def _call_llm(self, prompt, max_tokens):
            self.prompts.append(prompt)
            if "技术资料抽取器" in prompt:
                raise RuntimeError("boom")
            return json.dumps([{"index": 0, "summary": "直写结果", "category": "其他"}],
                              ensure_ascii=False)

    e = Event(kind="trending", repo="a/b", title="t", url="u", detail="d", stars=1,
              readme="long readme " * 30)
    stub = _Stub()
    result = stub.analyze([e])
    assert len(stub.prompts) == 2
    assert result[0].summary == "直写结果"
    assert result[0].degraded is False


def test_sanitize_empty_returns_empty():
    assert _sanitize_mermaid("") == ""
    assert _sanitize_mermaid("   ") == ""


def test_sanitize_other_diagram_types_untouched():
    # stateDiagram 等其他图型暂不修复，应原样返回
    d = "stateDiagram-v2\n s1 --> s2"
    assert _sanitize_mermaid(d) == d


def test_sanitize_sequence_fixes_flowchart_node_syntax():
    """sequenceDiagram 里误用 flowchart 的 A[标签] 节点语法 → 拆成合法 participant。"""
    d = """sequenceDiagram
    participant AI_Agent as AI Agent
AI_Agent ->> A[Reddit]
AI_Agent ->> B[X]
AI_Agent ->> G[总结]
"""
    out = _sanitize_mermaid(d)
    # 方括号节点语法应被去掉，participant 名合法化
    assert "[Reddit]" not in out
    assert "[X]" not in out
    assert "[总结]" not in out
    # 交互行仍保留箭头
    assert "->>" in out
    assert "AI_Agent" in out
    # 无消息的交互行应补上 ": "（sequenceDiagram 要求消息文本）
    assert "AI_Agent ->> Reddit: " in out


def test_sanitize_sequence_adds_missing_message():
    """sequenceDiagram 交互行缺消息文本 → 补上 ': '。"""
    d = """sequenceDiagram
participant A
participant B
A->>B
"""
    out = _sanitize_mermaid(d)
    assert "A->>B: " in out


def test_sanitize_class_fixes_uppercase_class_keyword():
    """classDiagram 误用大写 Class 关键字 → 规范为小写 class。"""
    d = """classDiagram
Class AIOfficeSDK {
+edit(): 编辑功能
+calculate(): 计算功能
}
"""
    out = _sanitize_mermaid(d)
    assert "Class " not in out
    assert "class AIOfficeSDK" in out
    # 花括号内的成员必须保留（不能误删）
    assert "+edit(): 编辑功能" in out
    assert "+calculate(): 计算功能" in out


def test_sanitize_class_keeps_braced_members_intact():
    """classDiagram 已有花括号的类，成员不能被误删或改动。"""
    d = """classDiagram
Class KnowledgeBase {
+String name
+String description
+void deleteNote(Note note)
}
"""
    out = _sanitize_mermaid(d)
    assert "+String name" in out
    assert "+String description" in out
    assert "+void deleteNote(Note note)" in out
    # 成员数量完整保留
    assert out.count("+") == 3


def test_sanitize_class_wraps_bare_members():
    """classDiagram `class X` 后顶格裸写成员 → 合并成花括号块。"""
    d = """classDiagram
Class CursorPlugin
+String name
+String version
"""
    out = _sanitize_mermaid(d)
    assert "class CursorPlugin {" in out
    assert "+String name" in out
    assert "+String version" in out
    # 成员被正确收进花括号
    assert out.index("+String version") < out.index("}")


def test_sanitize_class_keeps_clean_class():
    d = "classDiagram\n class Foo\n +bar()"
    out = _sanitize_mermaid(d)
    assert "Foo" in out


def test_sanitize_sequence_fixes_polluted_participant():
    """participant 声明行被污染（声明 + 交互混在一行）→ 拆成合法 participant + 交互行。"""
    d = """sequenceDiagram
    participant 开发者_->>_bitcoin/bitcoin:_集成和预发布 as 开发者 ->> bitcoin/bitcoin: 集成和预发布
bitcoin/bitcoin ->> 开发者: 提供集成和预发布功能
"""
    out = _sanitize_mermaid(d)
    # 不应再含被污染的 participant 名（含 ->> 的 participant 声明）
    assert "participant 开发者_-" not in out
    # 应包含合法的 participant 声明
    assert "participant 开发者" in out
    # 交互行保留
    assert "bitcoin/bitcoin ->> 开发者" in out


def test_sanitize_flowchart_keeps_subgraph_with_space():
    """`subgraph Xbox Series` 这类带空格的子图名必须原样保留，不能被当节点改写。"""
    d = """flowchart LR
subgraph Xbox Series
  Xbox Series -->|D3D12| Windows
end
subgraph Windows
  Windows -->|兼容层| 游戏运行
end
"""
    out = _sanitize_mermaid(d)
    assert "subgraph Xbox Series" in out
    assert "subgraph Windows" in out
    assert 'subgraph_Xbox_Series["subgraph Xbox Series"]' not in out
    # end 必须保留，否则块未闭合
    assert out.count("end") >= 2


def test_sanitize_sequence_fixes_invalid_participant_chars():
    """participant 名含 `'` 或 `+` 等非法字符 → 替换为合法 id 并保留原名作别名。"""
    d = """sequenceDiagram
    participant 12+_Agents
    participant Apple's_network
12+_Agents->>Apple's_network: hi
"""
    out = _sanitize_mermaid(d)
    # 不应再有裸的非法字符出现在 participant 声明里
    for line in out.splitlines():
        if line.strip().startswith("participant"):
            ident = line.strip()[len("participant"):].split(" as ")[0].strip()
            assert re.fullmatch(r"[\w\u4e00-\u9fff.-]+", ident), f"非法 participant id: {ident!r}"


def test_sanitize_sequence_fixes_backslash_and_truncated_arrow():
    """`\\lifecycle: x`（非法反斜杠）与 `lifecycle->: x`（箭头被截断、缺目标）都必须修好。"""
    d = """sequenceDiagram
\\lifecycle: Project Onboarding
lifecycle->: Test Audit
lifecycle->: Stabilization Review
"""
    out = _sanitize_mermaid(d)
    for line in out.splitlines():
        s = line.strip()
        if not s or s.lower().startswith("sequencediagram"):
            continue
        assert "\\" not in s, f"残留反斜杠: {s!r}"
        # 箭头必须带目标参与者
        if "->" in s:
            arrow_part = s.split(":", 1)[0]
            assert not arrow_part.rstrip().endswith("->"), f"箭头缺目标: {s!r}"


def test_sanitize_flowchart_restores_broken_subgraph():
    """救回旧版 sanitize 改坏的 subgraph：`subgraph_PyTorch["subgraph PyTorch"]` → `subgraph PyTorch`。

    这是历史遗留的损坏形态（旧代码把 subgraph 当节点改写），缓存里可能还存在，
    需要能反向还原，否则只能靠升 schema 版本强制重算。
    """
    d = """flowchart TD
subgraph_PyTorch["subgraph PyTorch"]
  direction_LR["direction LR"]
  node1 --> node2
end
"""
    out = _sanitize_mermaid(d)
    assert "subgraph_PyTorch" not in out
    assert "subgraph PyTorch" in out
    assert "direction LR" in out
    assert "direction_LR" not in out


def test_sanitize_flowchart_fixes_apostrophe_in_label():
    """节点标签里的单引号 `F[CompCert's X]` 非法 → 需引号包裹或替换。"""
    d = """flowchart TD
A[Real code] --> B[breeze]
E --> F[CompCert's formal C semantics (Csem)]
"""
    out = _sanitize_mermaid(d)
    # 不允许裸的单引号出现在 [...] 标签里
    for line in out.splitlines():
        for m in re.finditer(r"\[([^\]]*)\]", line):
            inner = m.group(1)
            if "'" in inner:
                assert inner.startswith('"') and inner.endswith('"'), f"裸单引号未修: {line!r}"


def test_sanitize_flowchart_fixes_nested_bracket_node():
    """`G[praisonai[dashboard]]` 嵌套方括号非法 → 内层方括号需用引号包裹成标签内容。"""
    d = """flowchart TD
A[PraisonAI] --> B[agents]
A --> G[praisonai[dashboard]]
"""
    out = _sanitize_mermaid(d)
    # 内层方括号必须被引号包裹（mermaid 里 `id["含[方括号]的标签"]` 是合法的）
    assert 'G["praisonai[dashboard]"]' in out


def test_sanitize_flowchart_fixes_label_attr_syntax():
    """`node1 [label="torch"]`（Graphviz 风格 label 属性）不是 mermaid 语法 → 转成 `node1["torch"]`。"""
    d = """flowchart TD
  node1 [label="torch"]
  node2 [label="torch.nn"]
  node1 --> node2
"""
    out = _sanitize_mermaid(d)
    assert 'label=' not in out
    assert 'node1["torch"]' in out


def test_sanitize_sequence_fixes_colon_without_arrow_after_alias():
    """`X: 文本`（无箭头）且在 alias 替换后才变合法 → 也必须转成自消息。"""
    d = """sequenceDiagram
    participant Apple's_network
    participant Apple's_servers
Apple's_network: Upload location to Apple's_servers
Apple's_servers: Store location data
"""
    out = _sanitize_mermaid(d)
    for line in out.splitlines():
        s = line.strip()
        if not s or s.lower().startswith("sequencediagram") or s.startswith("participant"):
            continue
        # 既没有箭头，也不是合法语句 → 会造成 400
        assert "-->>" in s or "->>" in s, f"缺箭头的行未修复: {s!r}"
        assert s.count(":") >= 1


def test_sanitize_sequence_keeps_valid_alias():
    """`participant X as 显示名`（X 已合法）必须保留 as 别名，不能丢掉展示名。"""
    d = """sequenceDiagram
    participant Security_Engineer as Security Engineer
    participant Claude-BugHunter
Claude-BugHunter->>Security_Engineer: Scan
"""
    out = _sanitize_mermaid(d)
    assert "participant Security_Engineer as Security Engineer" in out
    assert "participant Claude-BugHunter" in out


def test_sanitize_sequence_removes_invalid_event_keyword():
    """sequenceDiagram 里的 `event X; Y` 是非法关键字（别的图型语法混入）→ 转成 participant 声明。"""
    d = """sequenceDiagram
    event agentServer; Agent Server
    event client; Client
    agentServer->>client: RunAgentInput
"""
    out = _sanitize_mermaid(d)
    assert "event " not in out
    assert "participant agentServer as Agent Server" in out
    assert "participant client as Client" in out
    assert "agentServer->>client: RunAgentInput" in out


def test_sanitize_sequence_adds_colon_without_participant_decl():
    """无 participant 声明时，缺冒号的交互行也必须补全（曾有提前返回跳过修复的 bug）。"""
    d = """sequenceDiagram

document->>gemini-api-dev: Gemini API request

gemini-api-dev->>API response
"""
    out = _sanitize_mermaid(d)
    # 缺冒号的行必须补上，否则 mermaid 解析 400
    assert "gemini-api-dev->>API response:" in out
    assert "gemini-api-dev->>API response\n" not in out + "\n"


def test_sanitize_sequence_multiline_diagram_no_participant():
    """完整复现今日坏图 #3：多行 + 空行 + 无 participant 声明 + 部分行缺冒号。"""
    d = """sequenceDiagram

document->>gemini-api-dev: Gemini API request

gemini-api-dev->>API response

document->>gemini-api-cli: Gemini API request

gemini-api-cli->>Shell command output
"""
    out = _sanitize_mermaid(d)
    for line in out.splitlines():
        s = line.strip()
        if not s or s.lower().startswith("sequencediagram"):
            continue
        # 每一条交互行都必须带 `: `（否则 mermaid 400）
        assert ":" in s, f"交互行缺冒号: {s!r}"


def test_sanitize_class_fixes_invalid_relation():
    """classDiagram 关系语法错误（--| uses |）→ 修复为合法关系或丢弃。"""
    d = """classDiagram
class Blender {
+modelingEngine
}
class AIAgent {
+useBlender
}
Blender --| uses | AIAgent
"""
    out = _sanitize_mermaid(d)
    # 不应再含错误的 --| uses | 关系
    assert "--| uses |" not in out
    # 类声明保留
    assert "class Blender" in out
    assert "class AIAgent" in out


def test_parse_analyses_sanitizes_diagram():
    raw = json.dumps([{
        "index": 0,
        "diagram": "flowchart LR\n  代码库->>代码提交",
    }])
    result = _parse_analyses(raw, [ev()])
    assert "->>" not in result[0].diagram
    assert "代码库-->代码提交" in result[0].diagram


def test_write_batch_drops_diagram_and_related_without_facts():
    """事实卡里没有架构证据/竞品时，模型输出的图和竞品必须被确定性丢弃。"""
    from src.analyzer import BaseAnalyzer

    class _Stub(BaseAnalyzer):
        def _call_llm(self, prompt, max_tokens):
            return json.dumps([{
                "index": 0, "summary": "s", "diagram": "flowchart LR\n  A-->B",
                "related": ["X：Y"],
            }], ensure_ascii=False)

    br = _Stub()._write_batch([ev()], [{}])
    assert br.analyses[0].summary == "s"
    assert br.analyses[0].diagram == ""
    assert br.analyses[0].related == []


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


def test_clean_readme_removes_badges_and_html():
    """README 清洗应去掉徽章/图片/HTML 标签，保留标题与代码块。"""
    from src.analyzer import _clean_readme
    raw = """# Project
<!-- hidden -->
[![Build](https://img.shields.io/badge/x)](https://ci)
![logo](https://x/logo.png)
<img src="https://x/a.png" />
## Usage
```bash
pip install foo
```
"""
    cleaned = _clean_readme(raw)
    assert "# Project" in cleaned
    assert "## Usage" in cleaned
    assert "pip install foo" in cleaned
    assert "shields.io" not in cleaned
    assert "logo.png" not in cleaned
    assert "<img" not in cleaned
    assert "hidden" not in cleaned


def test_clean_readme_truncates():
    from src.analyzer import _clean_readme
    assert len(_clean_readme("a" * 100, max_chars=10)) == 10


def test_parse_analyses_tolerates_invalid_escape_and_raw_newline():
    """模型输出的非法转义（\\s）与字符串内裸换行不应导致整批降级。"""
    raw = '[{"index": 0, "summary": "路径 C:\\some\\path", "interpretation": "第一行\n第二行"}]'
    result = _parse_analyses(raw, [ev()])
    assert len(result) == 1
    assert "C:\\some\\path" in result[0].summary
    assert "第一行\n第二行" in result[0].interpretation


def test_parse_analyses_flattens_dict_interpretation():
    """模型偶尔把 interpretation 输出成 dict，应转成纯文本而不是 dict 字面量。"""
    raw = json.dumps([{"index": 0, "interpretation": {"项目定位": "A", "核心机制": "B"}}],
                     ensure_ascii=False)
    result = _parse_analyses(raw, [ev()])
    assert "{" not in result[0].interpretation
    assert "项目定位" in result[0].interpretation


def test_parse_fact_cards_aligns_by_index():
    from src.analyzer import _parse_fact_cards
    events = [ev("a/b"), ev("c/d")]
    raw = json.dumps([{
        "index": 1, "what": "做 X", "audience": "工程师",
        "modules": ["src/main.py：入口"], "mechanism": ["src/main.py → 数据库"],
        "competitors": [], "not_disclosed": ["未说明索引结构"],
    }], ensure_ascii=False)
    cards = _parse_fact_cards(raw, events)
    assert cards[0] == {}
    assert cards[1]["what"] == "做 X"
    assert cards[1]["modules"] == ["src/main.py：入口"]


def test_two_stage_analyze_feeds_facts_into_writer():
    """两段式分析：先抽取事实卡，再把事实卡喂给撰写阶段，撰写阶段不应再携带完整 README。"""
    from src.analyzer import BaseAnalyzer

    class _Stub(BaseAnalyzer):
        def __init__(self):
            super().__init__()
            self.prompts = []

        def _call_llm(self, prompt, max_tokens):
            self.prompts.append(prompt)
            if "技术资料抽取器" in prompt:
                return json.dumps([{
                    "index": 0, "what": "做 X", "audience": "工程师",
                    "problem": ["痛点"],
                    "modules": ["src/main.py：入口"],
                    "mechanism": ["src/main.py → PostgreSQL"],
                    "architecture_evidence": ["src/main.py → PostgreSQL"],
                    "competitors": [], "not_disclosed": [],
                }], ensure_ascii=False)
            return json.dumps([{
                "index": 0, "summary": "s", "category": "数据库",
                "highlights": "src/main.py 负责入口", "recommendation": "r",
                "interpretation": "【项目定位】做 X",
            }], ensure_ascii=False)

    e = Event(kind="trending", repo="a/b", title="t", url="u", detail="d", stars=1,
              readme="README 内容 " * 30)  # 超过稀疏阈值，走完整两段式
    stub = _Stub()
    result = stub.analyze([e])
    assert len(stub.prompts) == 2
    assert "src/main.py" in stub.prompts[1]      # 事实卡已传给撰写阶段
    assert "README 内容" not in stub.prompts[1]   # 撰写阶段不再塞完整 README
    assert result[0].summary == "s"
    assert result[0].degraded is False



def test_prompt_enforces_grounded_writing():
    """prompt 应禁止推测、允许字数弹性、允许 diagram 为空，且不再让 LLM 猜语言/许可证。"""
    from src.analyzer import PROMPT
    assert "README 未披露" in PROMPT          # 未披露实现的明示写法
    assert "禁止推测" in PROMPT
    assert "领域常识" not in PROMPT           # 删掉旧的「基于领域常识合理推断」
    assert "- language:" not in PROMPT        # 语言/许可证不再由 LLM 输出
    assert "- license:" not in PROMPT
    assert "空字符串" in PROMPT               # diagram 允许为空


def test_analysis_schema_version_is_11():
    """单段直写兜底 + mermaid 修复后缓存版本应为 v11（旧解读缓存失效重算）。"""
    from src.analyzer import ANALYSIS_SCHEMA_VERSION
    assert ANALYSIS_SCHEMA_VERSION == 11


def test_parse_analyses_salvages_truncated_output():
    """LLM 输出被 max_tokens 截断时，应抢救出已完整的条目，而不是整批降级。"""
    events = [ev("a/b"), ev("c/d"), ev("e/f")]
    full = json.dumps([
        {"index": 0, "summary": "s0", "category": "数据库", "highlights": "h0", "recommendation": "r0"},
        {"index": 1, "summary": "s1", "category": "大模型", "highlights": "h1", "recommendation": "r1"},
    ], ensure_ascii=False)
    truncated = full + ',\n  {"index": 2, "summary": "s2", "category": "前'  # 第 3 条写到一半被截断
    result = _parse_analyses(truncated, events)
    assert [a.summary for a in result] == ["s0", "s1"]
    assert result[0].event is events[0]


def test_parse_analyses_raises_when_nothing_salvageable():
    """完全无法抢救（无任何完整对象）时仍抛异常，由调用方降级。"""
    with pytest.raises(ValueError):
        _parse_analyses('[{"index": 0, "summary": "unterminated', [ev()])

