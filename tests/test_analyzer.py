import json

import pytest

from src.analyzer import (
    Analysis,
    BaseAnalyzer,
    GitHubModelsAnalyzer,
    NoopAnalyzer,
    _parse_analyses,
    _strip_code_fence,
    _strip_mermaid_fence,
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


def test_create_analyzer_auto_prefers_gemini_when_key_present(monkeypatch):
    monkeypatch.setenv("GITHUB_TOKEN", "t")
    monkeypatch.setenv("GEMINI_API_KEY", "g")
    a = create_analyzer(settings("auto"))
    assert type(a).__name__ == "GeminiAnalyzer"
    assert a.model == "m-gem"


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


def test_strip_mermaid_fence_variants():
    assert _strip_mermaid_fence("```mermaid\nflowchart LR\n```") == "flowchart LR"
    assert _strip_mermaid_fence("```\nflowchart LR\n```") == "flowchart LR"
    assert _strip_mermaid_fence("flowchart LR") == "flowchart LR"
    assert _strip_mermaid_fence("") == ""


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
    assert state.get_cached_analysis("x/y|trending") is None  # 降级不缓存
