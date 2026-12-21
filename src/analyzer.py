"""LLM 分析：可插拔 provider（GitHub Models / Gemini / OpenAI 兼容），无 Key 时降级为原始信息。

两段式分析（先抽取、再撰写）：
1. 抽取（PROMPT_EXTRACT）：从清洗后的 README 中抽取结构化事实卡（做了什么 / 模块 / 机制 /
   架构证据 / 竞品）。只允许抄录与归纳原文，不允许评价。
2. 撰写（PROMPT_WRITE）：只基于事实卡写研判与架构图，事实卡没有的内容必须写「README 未披露」。
   这样机制描述被迫落到真实模块名上，也避免模型把所有篇幅花在复述简介。

健壮性设计：
- 强制 JSON 结构化输出（response_format / responseMimeType / response_format）
- 重试（网络错误 + 5xx + 429，最多 2 次）
- 分批（抽取 4 条/批、撰写 3 条/批），单批失败不影响其它批（单条级降级）
- 解析健壮：空内容 / 自然语言 / 围栏变体 / 非法转义 / 字符串内裸换行均不崩
- README 清洗：去 HTML 注释、图片、徽章、标签，保留标题与代码块，控制 prompt 体积
- 原始响应留痕，便于事后诊断
"""
import json
import os
import re
import time
from dataclasses import dataclass, field

import requests

from .collector import Event
from .config_loader import Settings

EXTRACT_BATCH_SIZE = 2    # 抽取阶段每批事件数。降低批量让模型对单个 README 读得更深，避免几条互相挤占注意力。
BATCH_SIZE = 3            # 撰写阶段每批事件数。解读 5 段 + 架构图较长，3 条/批可避免 max_tokens 截断。
MAX_OUTPUT_TOKENS = 3000  # 撰写阶段输出上限（3 条长文解读 + mermaid）
MAX_EXTRACT_TOKENS = 3000  # 抽取阶段输出上限（2 张含原文引用的事实卡，需要更充足空间）
MAX_RETRIES = 3         # 网络/服务端错误的重试次数
REQUEST_TIMEOUT = 180   # 单批长文 + mermaid 留足生成时间
BATCH_INTERVAL = 5      # 批间休眠秒数，降低 TPM 限流概率（免费层每分钟 token 有限）
README_CLEAN_MAX_CHARS = 4000  # 清洗后 README 保留上限，控制抽取 prompt 体积（4 条/批约 16k 字符）
SPARSE_README_CHARS = 200      # 清洗后 README 短于该阈值视为稀疏：跳过抽取，直接走单段兜底撰写

# 分析缓存 schema 版本：Analysis 字段 / PROMPT 结构变化时递增，旧缓存自动失效。
# v2：新增 tldr/language/license/keywords/related/action_urgency，diagram 改为结构化 JSON。
# v3：diagram 回退为 mermaid 代码（并支持按项目类型选图型），旧 JSON 图缓存需失效重算。
# v4：新增 mermaid 校验修复（_sanitize_mermaid），旧缓存里的坏图需重算修复。
# v5：interpretation 从 4 段扩充为 5 段（新增【背景与趋势】）+ 字数放宽到 500~800，旧解读缓存需失效重算。
# v6：prompt 诚实化（禁止推测、字数弹性、diagram 可空）；language/license 改为 Event 直填；
#     Event 指纹加 detail 摘要。旧缓存全部失效重算。
# v7：提示词整体重写——竞品同域化、机制点名、架构图默认必画。实测内容仍泛化，弃用单段式。
# v8：改为两段式（事实抽取 → 基于事实卡撰写），README 清洗，移除可被逐字复制的占位模板。
# v9：抽取阶段强化——优先精读 How it works / FAQ / Architecture，新增原文引用 key_quotes，
#     禁止把安装步骤当机制；撰写阶段禁用模板化风险/成本结论。
# v10：竞品改为必填（同类工具，非模型/云服务）并给出类别参考；删除架构图可被复制的示例节点；
#      无 architecture_evidence 时确定性丢弃 diagram，无 competitors 时清空 related。
# v11：README 稀疏（<200 字）或事实抽取失败时，不再降级为裸条目，改走单段直写兜底；
#      修复 flowchart 冒号标签/空格节点、时序图裸步骤、裸 mermaid 词等高频坏图。
#      旧缓存全部失效重算。
ANALYSIS_SCHEMA_VERSION = 11

PROMPT_EXTRACT = """你是技术资料抽取器。唯一任务：从给定的 GitHub 仓库材料中抽取可核查的事实，不做评价、不下结论、不写套话。

输入事件字段：index / repo / kind / title / detail / stars / readme / topics / language / license。
readme 已清洗（去掉徽章、图片、HTML 标签），可能为空或残缺。

阅读顺序（很重要）：
- 先找并精读这些段落：How it works / How does it work / Architecture / Design / Under the hood / FAQ / Why / Benchmarks / Technical details / Features。
- 再读正文其它部分。安装步骤（Get started / Install / Download / curl / pip / docker run）只说明怎么装，**不能当作核心机制**。
- README 有多个技术段落时，每一段都要覆盖到，不要只看开头。

输出 JSON 数组，每项一张事实卡：
{{
  "index": 输入事件的 index（整数，原样返回）,
  "what": "一句话：这个项目实际做什么。只改写 readme/detail 中的描述，不加形容词",
  "audience": "readme 明确提到的目标用户或使用场景；没提就空字符串",
  "problem": ["readme 明确写出的痛点/要解决的问题，最多 3 条；没提就空数组 []"],
  "modules": ["真实出现的模块/文件/目录/类/命令/服务名/算法名：readme 中描述的职责。每项必须以真实名称开头，例如 'src/retriever.py：负责向量召回'"],
  "mechanism": ["核心机制步骤，最多 6 条。每条必须含至少一个真实名称或数字，并说明输入→处理→输出。若 readme 有 How it works 段落，按其描述逐步拆解，不要概括成一句话"],
  "key_quotes": ["从 readme 中摘录 2~5 条最能说明技术实现的原文短句（可截取，<=80字），保留其中的术语与数字"],
  "architecture_evidence": ["用 readme 中真实出现的名称，按 '名称 → 名称 → 名称' 列出数据流或调用关系。只用 readme 里出现过的组件；没有就空数组 []"],
  "competitors": ["**必填（除非是全新品类）**：1~3 个能直接替代本项目的软件/工具/框架，每项写成 '项目名：它的主打定位'。对方必须是同类工具，不能是模型、云服务或 API 平台。差异只写类别级定位，不写具体功能、版本或数字"],
  "not_disclosed": ["判断该项目需要、但 readme 完全没写的关键信息，例如 '未说明索引结构'、'未披露性能数据'"]
}}

硬性规则：
1. 所有内容必须能在 readme/detail 中找到依据；禁止推测实现细节、禁止编造版本号或数字。
2. modules / mechanism / key_quotes 里的名称与引文必须逐字或近似逐字来自 readme；readme 没写实现，就留空数组，并在 not_disclosed 写明「README 未披露具体实现」。
3. 不要用「提供直观界面」「优化了性能」「支持多种模型」这类泛化描述充当机制；宁可在 not_disclosed 里承认没写。
4. competitors 参考（只按类别匹配，不要硬套）：本地推理/模型运行 → llama.cpp、Ollama、LM Studio、vLLM；编码代理 → Claude Code、Cline、Aider、OpenHands；Agent 框架 → LangGraph、CrewAI、AutoGen；向量数据库 → Qdrant、Weaviate、Milvus；工作流编排 → Airflow、Dagster、Prefect。类别不匹配时不要使用这些名字。
5. 任何字段没有内容就用空字符串 "" 或空数组 []，不要写「暂无」「未提及」之类的占位句（not_disclosed 除外）。
6. 只输出 JSON 数组，不要 markdown 围栏，不要解释。

事件列表：
{events}
"""

PROMPT_WRITE = """你是技术雷达分析师，读者是正在做技术选型的资深工程师。下面每条事件都附有上一阶段从 README 抽取的**事实卡**（facts）。

写作原则：
1. 只能使用事实卡里的事实。事实卡没有的信息写「README 未披露」，禁止推测、禁止用行业套话补齐。
2. 机制描述必须点名 facts.modules / facts.mechanism / facts.key_quotes 中的真实名称、数字或原文术语，并说明它们如何协作；facts 缺失时直接说明未披露。
3. 禁止写「落地成本取决于具体硬件配置」「主要风险是兼容性问题」「适合对 AI 感兴趣的用户」这类模板句。成本与风险只能来自 facts 中的依赖、部署方式、限制或 not_disclosed；没有就写「README 未披露」。
4. facts.competitors 为空时 related 返回空数组 []，不要编造竞品，也不要写「暂无直接同类」之类的占位句。
5. 输出必须是合法 JSON：字符串内不要出现裸换行，需要换行用 \\n；interpretation 必须是纯文本字符串，不能输出 dict。

严格输出 JSON 数组（不要解释文字，不要 markdown 围栏），每项字段：
- index: 输入事件的 index（整数，原样返回）
- summary: 一句话定位（<=50字）
- tldr: 一句话结论（<=40字），必须是明确判断（做什么用 / 替代谁 / 风险在哪），不能复述简介
- category: 只能从以下 7 个值中选一个: AI基础设施 / 大模型 / 数据库 / DevOps / 前端 / 安全 / 其他
- keywords: 技术关键词数组（3~6 个）
- related: 直接使用 facts.competitors 的内容（可精炼措辞）；facts.competitors 为空则返回 []
- action_urgency: 只能是 "高" / "中" / "低"（高=近期技术浪潮核心，低=边缘/小众）
- highlights: 亮点（<=80字），必须包含 facts 里的一个具体技术事实（模块名/命令/算法/模型/数字）
- recommendation: 推荐理由（<=50字），写清"谁在什么场景下该看"
- interpretation: 纯文本，含以下 5 段，用「【】」小标题且标题与正文直接连写：
  【项目定位】是什么、给谁用、属于哪条技术路线
  【解决什么问题】facts.problem 中的具体痛点；为空写「README 未披露」
  【核心机制】按 facts.mechanism 的步骤讲清协作方式，并把 facts.key_quotes 中的术语/数字自然嵌入；至少点名 2 个真实名称。没有事实就写「README 未披露具体实现」，禁止推测
  【与竞品的关系】基于 related 逐个说明边界差异与选择条件；related 为空时写「未找到可比的同类项目」，不要硬凑
  【值不值得跟进】必须引用至少一个 facts 中的事实（依赖/部署方式/限制/性能数字）来判断适合场景与风险；facts 没有就写「README 未披露落地成本与风险」，不要给通用结论
- diagram: 一段 Mermaid 代码，基于 facts.architecture_evidence + facts.modules 画真实架构/数据流。
  节点必须用 facts 中的真实组件名，不得虚构；图型按项目性质选择（flowchart / sequenceDiagram / stateDiagram-v2 / classDiagram）；
  中文标签 <=10 字，节点 6~15 个；只输出 mermaid 源码，不带围栏。
  没有任何架构线索、或 facts.architecture_evidence 为空时，diagram 必须返回空字符串，禁止用通用组件（CLI/调度器/Worker/数据库等）补齐。
  语法红线：sequenceDiagram 禁止 subgraph，participant 名不含空格且每条交互必须带 ": 消息"；
  flowchart 用 --> 箭头；classDiagram 关键字用小写 class。

篇幅：事实充分写 600~900 字；事实稀疏可缩到 250~400 字，宁短勿水。
底线：不编造版本号、精确数字或 facts 中不存在的 API 名称；一切陈述以 facts 为准。

事件与事实卡：
{cards}
"""

# 单段直写兜底：README 稀疏或事实抽取失败时使用，保证条目仍有可读解读而不是裸信息。
PROMPT_DIRECT = """你是技术雷达分析师，读者是正在做技术选型的资深工程师。
这一批事件的 README 缺失或非常稀疏，无法先做事实抽取。请直接基于 detail / title / topics / stars / README 残片写一份**可读、诚实**的研判，不要整条只写「README 未披露」。

写作原则：
1. 能用 detail / topics / title 确认的定位、用途、目标用户，必须写清楚；不要因为 README 短就放弃解读。
2. 机制、架构、性能等 README 没写的内容，明确写「README 未披露具体实现」，但同时说明它对外声称提供哪些能力（来自 detail / topics / README 列表），不能整段只剩一句「未披露」。
3. 不要编造模块名、文件名、版本号、性能数字；不要硬凑竞品，找不到同类就返回空数组 []。
4. 每条 interpretation 至少写满 3 段（项目定位 / 它提供什么 / 适合谁与风险），每段 40 字以上，禁止整段只写「README 未披露」。
5. 输出必须是合法 JSON：字符串内不要出现裸换行，需要换行用 \\n；interpretation 必须是纯文本字符串，不能输出 dict。

严格输出 JSON 数组（不要解释文字，不要 markdown 围栏），每项字段：
- index: 输入事件的 index（整数，原样返回）
- summary: 一句话定位（<=50字）
- tldr: 一句话结论（<=40字），明确判断（做什么用 / 替代谁 / 风险在哪）
- category: 只能从以下 7 个值中选一个: AI基础设施 / 大模型 / 数据库 / DevOps / 前端 / 安全 / 其他
- keywords: 技术关键词数组（3~6 个）
- related: 确实可比的同类工具（可空数组 []）
- action_urgency: 只能是 "高" / "中" / "低"
- highlights: 亮点（<=80字），至少包含一个来自 detail / topics / README 的事实
- recommendation: 推荐理由（<=50字），写清"谁在什么场景下该看"
- interpretation: 纯文本，用「【项目定位】【它提供什么】【适合谁与风险】」三个小标题，标题与正文直接连写
- diagram: 返回空字符串（README 稀疏，没有可靠架构证据，不要画图）

事件列表：
{events}
"""

# 兼容旧引用（部分测试/工具按 PROMPT 读取撰写约束）。
PROMPT = PROMPT_WRITE

VALID_CATEGORIES = {"AI基础设施", "大模型", "数据库", "DevOps", "前端", "安全", "其他"}


@dataclass
class Analysis:
    event: Event
    summary: str
    category: str
    highlights: str
    recommendation: str
    interpretation: str = ""
    diagram: str = ""               # LLM 生成的 Mermaid 代码（描述技术架构/数据流）
    tldr: str = ""                  # 一句话结论
    language: str = ""              # 主要编程语言
    license: str = ""               # 开源许可证
    keywords: list[str] = field(default_factory=list)   # 技术关键词
    related: list[str] = field(default_factory=list)    # 关联竞品
    action_urgency: str = ""        # 跟进紧迫度：高/中/低
    degraded: bool = False          # True 表示本条为降级产物（LLM 分析失败）


@dataclass
class _BatchResult:
    analyses: list[Analysis] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


_HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
_MD_BADGE_LINK_RE = re.compile(r"\[\s*!\[[^\]]*\]\([^)]*\)\s*\]\([^)]*\)")


def _clean_readme(text: str, max_chars: int = README_CLEAN_MAX_CHARS) -> str:
    """清洗 README：去掉 HTML 注释、图片、徽章、HTML 标签与零宽字符，保留标题与代码块。

    README 里大量体积来自徽章与图片链接，且会干扰抽取阶段判断真实技术内容。
    这里只做确定性清理，尽量不改动正文措辞；最后按字符数截断控制 prompt 体积。
    """
    if not text:
        return ""
    t = text.replace("\r\n", "\n").replace("\r", "\n")
    t = _HTML_COMMENT_RE.sub("", t)
    # 先去掉「徽章链接」（图片外面套一层链接），再逐张去掉图片，避免残留空链接
    t = _MD_BADGE_LINK_RE.sub("", t)
    t = _MD_IMAGE_RE.sub("", t)
    t = _HTML_TAG_RE.sub("", t)
    t = t.replace("\u200b", "").replace("\ufeff", "")
    t = "\n".join(line.rstrip() for line in t.splitlines())
    t = re.sub(r"\n{3,}", "\n\n", t).strip()
    return t[:max_chars]


def _events_payload(events: list[Event]) -> str:
    items = [
        {"index": i, "repo": e.repo, "kind": e.kind, "title": e.title,
         "detail": e.detail[:1000], "stars": e.stars,
         "readme": _clean_readme(e.readme), "topics": e.topics,
         "language": e.language, "license": e.license}
        for i, e in enumerate(events)
    ]
    return json.dumps(items, ensure_ascii=False, indent=2)


def _is_sparse_event(e: Event) -> bool:
    """README 缺失或清洗后过短：跳过事实抽取，直接走单段直写兜底。"""
    return len(_clean_readme(e.readme).strip()) < SPARSE_README_CHARS


def _cards_payload(events: list[Event], cards: list[dict]) -> str:
    """撰写阶段输入：事件基础字段 + 事实卡（不含 README，避免长材料再次干扰写作）。"""
    items = [
        {"index": i, "repo": e.repo, "kind": e.kind, "title": e.title,
         "detail": e.detail[:500], "stars": e.stars, "topics": e.topics,
         "language": e.language, "license": e.license,
         "facts": cards[i] if i < len(cards) else {}}
        for i, e in enumerate(events)
    ]
    return json.dumps(items, ensure_ascii=False, indent=2)


# JSON 合法的转义字符；LLM 偶尔输出 \s、\x 等非法转义，需要先修复再解析。
_VALID_SIMPLE_ESCAPES = '"\\/bfnrt'


def _escape_invalid_backslashes(text: str) -> str:
    """把 JSON 字符串里非法的反斜杠转义（如 \\s、字符串内裸写路径）转成字面反斜杠。

    只保留 JSON 合法转义（\\" \\\\ \\/ \\b \\f \\n \\r \\t 与 \\uXXXX），
    其余反斜杠补成 \\\\。这样模型输出未转义的 Windows 路径时也能解析。
    """
    out: list[str] = []
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch != "\\":
            out.append(ch)
            i += 1
            continue
        nxt = text[i + 1] if i + 1 < n else ""
        if nxt in _VALID_SIMPLE_ESCAPES:
            out.append(text[i:i + 2])
            i += 2
        elif nxt == "u" and re.fullmatch(r"[0-9a-fA-F]{4}", text[i + 2:i + 6]):
            out.append(text[i:i + 6])
            i += 6
        else:
            out.append("\\\\")
            i += 1
    return "".join(out)


def _loads_lenient(text: str):
    """宽松 JSON 解析：容忍字符串内裸换行（strict=False）与非法反斜杠转义。"""
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    try:
        return json.loads(text, strict=False)
    except json.JSONDecodeError:
        return json.loads(_escape_invalid_backslashes(text), strict=False)


def _loads_json_array(text: str) -> list:
    """解析数组，失败时先抢救截断输出，再抛 ValueError。"""
    try:
        data = _loads_lenient(text)
    except json.JSONDecodeError as e:
        data = _salvage_json_array(text)
        if data is None:
            raise ValueError(f"LLM 返回不是合法 JSON: {e}") from e
    if not isinstance(data, list):
        raise ValueError(f"LLM 返回不是 JSON 数组: {type(data).__name__}")
    return data


def _strip_code_fence(text: str) -> str:
    """去除 markdown 代码围栏（容忍 ```json、```JSON、``` json 带空格、前置解释文字等变体）。"""
    if not text:
        return ""
    text = text.strip()
    # 若以 ``` 开头，去掉第一行围栏标记
    if text.startswith("```"):
        first_newline = text.find("\n")
        if first_newline != -1:
            text = text[first_newline + 1:]
        else:
            text = text[3:]
    # 去掉结尾的 ```
    text = text.strip()
    if text.endswith("```"):
        text = text[:-3].strip()
    # 若整体不是 JSON，尝试提取首个 [...] 片段（容忍前置解释文字）
    if text and not text.lstrip().startswith(("[", "{")):
        m = re.search(r"(\[.*\]|\{.*\})", text, re.DOTALL)
        if m:
            text = m.group(1)
    return text.strip()


def _salvage_json_array(text: str) -> list | None:
    """从被 max_tokens 截断的 JSON 数组输出中抢救完整对象，避免整批降级。

    LLM 输出超长时会在字符串中间被硬截断，导致整个数组非法、6 条全丢。
    这里从后往前逐个回退到上一个 '}' 并补 ']'，返回第一个能解析成功的前缀数组。
    抢救出的条目数量可能少于请求数，缺失条目由调用方按既有逻辑标记降级。
    """
    end = len(text)
    while True:
        idx = text.rfind("}", 0, end)
        if idx == -1:
            return None
        try:
            data = _loads_lenient(text[:idx + 1] + "]")
        except json.JSONDecodeError:
            end = idx
            continue
        return data if isinstance(data, list) else None


def _as_text(value) -> str:
    """把 LLM 字段规整为纯文本：dict（模型误输出）按值拼接，避免把 dict 字面量塞进日报。"""
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, dict):
        parts = []
        for k, v in value.items():
            text = str(v).strip()
            if not text:
                continue
            parts.append(f"【{k}】{text}" if str(k).strip() else text)
        return "；".join(parts)
    return str(value).strip()


def _parse_analyses(raw: str, events: list[Event]) -> list[Analysis]:
    """解析 LLM 返回的 JSON 数组，逐条校验；无法解析时抛异常交由调用方降级。"""
    text = _strip_code_fence(raw)
    if not text:
        raise ValueError("LLM 返回内容为空")
    data = _loads_json_array(text)

    result: list[Analysis] = []
    for item in data:
        if not isinstance(item, dict):
            continue
        index = item.get("index")
        if not isinstance(index, int) or not (0 <= index < len(events)):
            continue
        category = item.get("category", "其他")
        if category not in VALID_CATEGORIES:
            category = "其他"
        urgency = item.get("action_urgency", "中")
        if urgency not in ("高", "中", "低"):
            urgency = "中"
        result.append(Analysis(
            event=events[index],
            summary=_as_text(item.get("summary")),
            category=category,
            highlights=_as_text(item.get("highlights")),
            recommendation=_as_text(item.get("recommendation")),
            interpretation=_as_text(item.get("interpretation")),
            diagram=_sanitize_mermaid(_strip_mermaid_fence(_as_text(item.get("diagram")))),
            tldr=_as_text(item.get("tldr")),
            language=events[index].language,
            license=events[index].license,
            keywords=_as_str_list(item.get("keywords")),
            related=_as_str_list(item.get("related")),
            action_urgency=urgency,
        ))
    return result


def _as_str_list(value) -> list[str]:
    """把 LLM 返回的数组规整为字符串列表，容忍非列表输入。"""
    if isinstance(value, list):
        return [str(x).strip() for x in value if str(x).strip()]
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


def _parse_fact_cards(raw: str, events: list[Event]) -> list[dict]:
    """解析抽取阶段的事实卡，返回与 events 等长、按 index 对齐的列表。

    无法解析时抛 ValueError；缺失的 index 保留为空 dict，由调用方按「未抽取到」降级。
    """
    text = _strip_code_fence(raw)
    if not text:
        raise ValueError("抽取阶段返回内容为空")
    data = _loads_json_array(text)

    cards: list[dict] = [{} for _ in events]
    for item in data:
        if not isinstance(item, dict):
            continue
        index = item.get("index")
        if not isinstance(index, int) or not (0 <= index < len(events)):
            continue
        cards[index] = {
            "what": _as_text(item.get("what")),
            "audience": _as_text(item.get("audience")),
            "problem": _as_str_list(item.get("problem")),
            "modules": _as_str_list(item.get("modules")),
            "mechanism": _as_str_list(item.get("mechanism")),
            "key_quotes": _as_str_list(item.get("key_quotes")),
            "architecture_evidence": _as_str_list(item.get("architecture_evidence")),
            "competitors": _as_str_list(item.get("competitors")),
            "not_disclosed": _as_str_list(item.get("not_disclosed")),
        }
    return cards


def _strip_mermaid_fence(text: str) -> str:
    """去除 diagram 字段可能带上的 ```mermaid / ``` 围栏，只保留 mermaid 源码。"""
    if not text:
        return ""
    text = text.strip()
    # 模型有时不加围栏、只写一行语言标识（裸 "mermaid"），先剥掉这行
    text = re.sub(r"^mermaid\s*(?:\n|$)", "", text, count=1, flags=re.IGNORECASE).lstrip()
    if text.startswith("```"):
        first_newline = text.find("\n")
        text = text[first_newline + 1:] if first_newline != -1 else text[3:]
        # 若第一行是 "mermaid"，去掉它
        if text.lstrip().lower().startswith("mermaid"):
            text = text.lstrip()[len("mermaid"):].lstrip()
    if text.endswith("```"):
        text = text[:-3]
    return text.strip()


def _sanitize_mermaid(diagram: str) -> str:
    """校验并修复 LLM 生成的 mermaid 代码，输出能确定渲染的图；无法修复则返回空串丢弃。

    针对实测中 LLM 高频犯的语法错误做确定性修正：
    1. sequenceDiagram 里混用 subgraph（时序图不支持）→ 去掉 subgraph/end 行，仅保留 participant 与交互
    2. flowchart 里误用 ->> 箭头（时序图专用）→ 替换为 -->
    3. sequenceDiagram 的 participant 名含空格 → 用 as 别名拆成「合法 id as 显示名」
    4. sequenceDiagram 里 participant 名含空格且出现在交互行 → 一并修正
    5. sequenceDiagram 里误用 flowchart 的 A[标签] 节点语法 → 提取标签转为合法 participant
    6. classDiagram 误用大写 Class 关键字 → 规范为小写 class（大小写敏感）

    返回空字符串表示该图无法安全修复（调用方应丢弃，避免渲染出坏图）。
    """
    if not diagram:
        return ""
    lines = diagram.strip().splitlines()
    # 容忍首行裸 "mermaid"（未加围栏的模型输出）
    while lines and lines[0].strip().lower() == "mermaid":
        lines.pop(0)
    if not lines:
        return ""
    # flowchart/graph 缺少方向时补默认 TD，否则部分渲染器会解析失败
    if lines[0].strip().lower() in ("flowchart", "graph"):
        lines[0] = lines[0].rstrip() + " TD"

    # 识别图型（取首行关键字，容忍前导空白）
    first = lines[0].strip().lower()
    if first.startswith("sequencediagram"):
        return _sanitize_sequence_diagram(lines)
    if first.startswith(("flowchart", "graph")):
        return _sanitize_flowchart(lines)
    if first.startswith("classdiagram"):
        return _sanitize_class_diagram(lines)
    # stateDiagram 等其他图型：暂不做修复，原样返回（若明显非法则丢弃）
    return diagram.strip()


def _safe_participant_id(name: str) -> tuple[str, str]:
    """把 participant 名规范成 mermaid 合法 id，返回 (id, 别名)。

    mermaid 的 participant id 只允许字母/数字/下划线/中文/点/短横线；
    `12+_Agents`、`Apple's_network` 这类含 `+`、`'` 的名字会直接导致解析 400。
    处理策略：
    - 非法字符替换成下划线；数字开头补前缀（mermaid 对纯数字开头较敏感）
    - 若改名了，把原名作为 `as` 别名保留，图上显示不受影响
    """
    clean = re.sub(r"[^\w\u4e00-\u9fff.-]+", "_", name).strip("_")
    if not clean:
        clean = "P"
    if clean[0].isdigit():
        clean = f"P{clean}"
    return clean, (name if clean != name else "")


def _sanitize_sequence_diagram(lines: list[str]) -> str:
    """修复 sequenceDiagram：去掉 subgraph 块（含块内内容）、修正含空格的 participant 名。"""
    out: list[str] = []
    alias_map: dict[str, str] = {}

    in_subgraph = False
    for line in lines:
        s = line.strip()
        if s.lower().startswith("subgraph"):
            in_subgraph = True
            continue  # 时序图不支持 subgraph，丢弃整块
        if in_subgraph:
            if s.lower() == "end":
                in_subgraph = False
            continue  # subgraph 块内的内容一并丢弃
        # participant 声明行
        m = re.match(r"participant\s+(.+?)(?:\s+as\s+(.+))?$", s, re.IGNORECASE)
        if m:
            raw = m.group(1).strip()
            alias = (m.group(2) or "").strip()
            # 被污染的 participant 声明：声明里混入了箭头/冒号（LLM 把 participant 声明
            # 与交互行拼成一行，如 `participant 开发者_->>_bitcoin: 文本`）。
            # 只保留第一个合法 participant 名（箭头/冒号前），丢弃污染部分。
            polluted = bool(re.search(r"-+>+|\s*:\s*", raw))
            if polluted:
                raw = re.split(r"-+>+|\s*:\s*", raw)[0].strip().rstrip("_")
                alias = ""  # 污染行里的别名不可信，一并丢弃
                if not raw:
                    continue  # 提取不出合法名，丢弃该行
            # 统一走规范化：无论是否含空格，都先转成合法 id，
            # 再把「展示名」作为 as 别名保留（含空格的原名 / 显式 as / 原名本身）。
            safe_id, _ = _safe_participant_id(raw)
            if safe_id != raw:
                alias_map[raw] = safe_id
            display = alias or (raw if safe_id != raw else "")
            if display and display != safe_id:
                out.append(f"    participant {safe_id} as {display}")
            else:
                out.append(f"    participant {safe_id}")
            continue
        # `event X; 显示名`：`event` 不是 sequenceDiagram 的合法关键字（LLM 混入了
        # 其他图型的语法），mermaid 直接报错。转成等价的 participant 声明。
        m_event = re.match(r"event\s+([^;\n]+?)\s*(?:;\s*(.+))?$", s, re.IGNORECASE)
        if m_event:
            ident = m_event.group(1).strip().rstrip(";").strip()
            label = (m_event.group(2) or "").strip()
            if ident:
                safe_id, _ = _safe_participant_id(ident)
                display = label or (ident if safe_id != ident else "")
                if display and display != safe_id:
                    out.append(f"    participant {safe_id} as {display}")
                else:
                    out.append(f"    participant {safe_id}")
            continue
        # 裸写 "A: 文本"（缺少箭头）→ 转成自消息，避免整图解析失败
        m_step = re.match(r"^([\w\u4e00-\u9fff.-]+)\s*:\s*(.+)$", s)
        if m_step:
            actor = m_step.group(1)
            out.append(f"{actor}->>{actor}: {m_step.group(2).strip()}")
            continue
        # 普通交互行，保留
        out.append(s)

    # 注意：这里不能因「没有 participant 声明」而提前返回。
    # 第二遍修复里的「交互行缺冒号时补 `: `」是必需的——mermaid 对 `A->>B`
    # （无 `: 文本`）直接报 400。曾经在此处提前 return 导致无 participant 声明的
    # 图完全跳过修复，产出一批坏图。

    # 第二遍：修复交互行。
    # 1) 把交互行里出现的「含空格名」替换为别名（若存在映射）。
    # 2) 把误用的 flowchart 节点语法 A[标签] 拆成「标签 as participant 名」：
    #    交互行里 A[Reddit] → 先把 A[Reddit] 替换为 Reddit，再统一补 participant 声明。
    final: list[str] = []
    node_declared: list[str] = []
    for o in out:
        if "participant" in o:
            final.append(o)
            continue
        # 行首反斜杠（LLM 误用转义/路径写法，如 `\lifecycle: xx`）→ 去掉
        o = re.sub(r"^\\+", "", o.strip())
        for raw, safe in alias_map.items():
            o = re.sub(rf"\b{re.escape(raw)}\b", safe, o)
        # 箭头被截断缺目标（`A->: 文本`、`A-->>: 文本`）→ 转成自消息
        m_trunc = re.match(r"^([\w\u4e00-\u9fff.-]+)\s*-+>+\s*:\s*(.*)$", o.strip())
        if m_trunc:
            actor, text = m_trunc.group(1), m_trunc.group(2).strip()
            o = f"{actor}->>{actor}: {text}"
        # 交互行内 A[标签] 节点语法 → 提取标签作为 participant 名
        if "[" in o and "]" in o:
            def _repl(mobj: re.Match) -> str:
                label = mobj.group(1).strip()
                if not label:
                    return mobj.group(0)
                safe = re.sub(r"\s+", "_", label)
                if label not in node_declared:
                    node_declared.append(label)
                return safe
            o = re.sub(r"\b[A-Za-z0-9_\u4e00-\u9fff]+\s*\[([^\]]*)\]", _repl, o)
        # 交互行（含箭头）末尾缺 `: 消息` → 补上 `: `（sequenceDiagram 要求消息文本，否则解析报错）
        if re.search(r"(-+>+|--+>+)", o) and ":" not in o:
            o = o.rstrip() + ": "
        # alias 替换后才浮现的「X: 文本」行（原本含非法字符，第一遍的 m_step 没匹配上）：
        # 没有箭头就不是合法语句，mermaid 直接 400。转成自消息。
        elif ":" in o and not re.search(r"(-+>+|--+>)", o):
            m_self = re.match(r"^([\w\u4e00-\u9fff.-]+)\s*:\s*(.*)$", o.strip())
            if m_self:
                actor = m_self.group(1)
                text = m_self.group(2).strip()
                o = f"{actor}->>{actor}: {text}"
        final.append(o)

    # 为从 A[标签] 拆出来的 participant 补声明：插到所有 participant 声明行之后、首个交互行之前。
    if node_declared:
        decls = []
        for lbl in node_declared:
            safe_id = re.sub(r"\s+", "_", lbl)  # 先算好，避免 f-string 内嵌反斜杠（Py3.11 限制）
            decls.append(f"    participant {safe_id} as {lbl}")
        idx = 0
        # 跳过图型声明首行（sequenceDiagram）等非 participant 的头部行
        while idx < len(final) and final[idx].strip().lower().startswith("sequencediagram"):
            idx += 1
        while idx < len(final) and "participant" in final[idx]:
            idx += 1
        final = final[:idx] + decls + final[idx:]
    return "\n".join(final)


_FLOWCHART_ARROW_RE = re.compile(r"(\s*(?:<-->|-->|-\.->|==>|---)\s*)")
_FLOWCHART_SAFE_NODE_RE = re.compile(r"[\w.-]+")


def _flowchart_label_from_colon(s: str) -> str:
    """把 `A --> B: 文字` 转成合法的 `A -->|文字| B`。

    flowchart 的边标签必须写成 `-->|文字|`，`A --> B: 文字` 是时序图写法，
    放进 flowchart 会导致解析失败。
    """
    m = re.match(r"^(.+?)\s*(<-->|-->|-\.->|==>|---)\s*([^|:]+?)\s*:\s*(.+)$", s)
    if not m or "|" in m.group(1):
        return s
    src, arrow, dst, label = (g.strip() for g in m.groups())
    return f"{src} {arrow}|{label}| {dst}"


def _flowchart_safe_node(seg: str) -> str:
    """把含空格/斜杠等非法字符的裸节点名转成 `id["原名"]`。

    `GPU VRAM`、`GPUs/CPUs` 这类裸节点在 flowchart 中非法，会导致整图渲染失败。
    """
    if not seg or any(ch in seg for ch in '[](){}"'):
        return seg
    if _FLOWCHART_SAFE_NODE_RE.fullmatch(seg):
        return seg
    slug = re.sub(r"[^\w.-]+", "_", seg).strip("_")
    if not slug:
        return seg
    if slug.isdigit():
        slug = f"N{slug}"
    return f'{slug}["{seg}"]'


def _flowchart_fix_label_attr(s: str) -> str:
    """把 Graphviz 风格的 `A [label="文字"]` 转成 mermaid 的 `A["文字"]`。

    `[label="..."]` 是 dot 语法，mermaid 不认，会直接报解析错误。
    """
    return re.sub(
        r"([\w\u4e00-\u9fff.-]+)\s*\[\s*label\s*=\s*\"([^\"]*)\"\s*\]",
        lambda m: f'{m.group(1)}["{m.group(2)}"]',
        s,
    )


def _flowchart_fix_nested_brackets(s: str) -> str:
    """修复节点标签内的嵌套方括号：`G[praisonai[dashboard]]` → `G["praisonai[dashboard]"]`。

    方括号在 mermaid 里是节点形状分隔符，嵌套会被解析成非法语法。
    """
    def _repl(m: re.Match) -> str:
        node_id = m.group(1)
        label = m.group(2)
        if "[" not in label and "]" not in label:
            return m.group(0)
        if label.startswith('"') and label.endswith('"'):
            return m.group(0)
        # 内层方括号 → 用引号包裹整个标签
        return f'{node_id}["{label}"]'

    return re.sub(
        r"([\w\u4e00-\u9fff.-]+)\s*\[((?:[^\[\]]|\[[^\[\]]*\])*)\]",
        _repl,
        s,
    )


def _flowchart_quote_risky_labels(s: str) -> str:
    """给标签内含单引号等非法字符的 `id[...]` 加引号：`F[CompCert's X]` → `F["CompCert's X"]`。

    mermaid 的 `[]` 标签遇到裸单引号会解析失败；用双引号包裹后单引号变成普通字符。
    括号、空格本身在 `[]` 里是允许的，所以只在确有风险字符时才改写，避免无谓变动。
    """
    def _repl(m: re.Match) -> str:
        node_id, label = m.group(1), m.group(2)
        if label.startswith('"') and label.endswith('"'):
            return m.group(0)
        if "'" not in label:
            return m.group(0)
        # 标签内本身有双引号就先去掉，避免引号相互干扰
        safe = label.replace('"', "")
        return f'{node_id}["{safe}"]'

    return re.sub(r"([\w\u4e00-\u9fff.-]+)\s*\[([^\[\]]*)\]", _repl, s)


def _flowchart_fix_nodes(s: str) -> str:
    """逐段规范化节点名，保留原始空格与箭头写法，避免破坏已有合法语法。"""
    if "&" in s:  # `A & B --> C` 组合语法不处理，避免误伤
        return s
    parts = _FLOWCHART_ARROW_RE.split(s)
    out: list[str] = []
    for part in parts:
        if not part or _FLOWCHART_ARROW_RE.fullmatch(part):
            out.append(part)
            continue
        lead = part[: len(part) - len(part.lstrip())]
        trail = part[len(part.rstrip()):]
        seg = part.strip()
        label = ""
        if seg.startswith("|"):
            end = seg.find("|", 1)
            if end != -1:
                label = seg[: end + 1]
                seg = seg[end + 1:].strip()
        fixed = _flowchart_safe_node(seg)
        if label:
            fixed = f"{label} {fixed}" if fixed else label
        out.append(f"{lead}{fixed}{trail}")
    return "".join(out)


def _sanitize_flowchart(lines: list[str]) -> str:
    """修复 flowchart 的常见语法错误。

    1. 时序图专用箭头 ->> / -->> 换成 -->（flowchart 用 -+>+）。
    2. 行首孤立的 |--> 箭头（LLM 把「带标签箭头 -->|文字|」误拆成独立行，
       前面没有源节点）→ 与前一个节点连成合法链式箭头。
    3. `A --> B: 文字` 的时序图标签写法 → `A -->|文字| B`。
    4. 含空格/斜杠的裸节点名 → `id["原名"]`，避免 Lexical error。
    """
    out: list[str] = []
    prev_node: str | None = None
    for idx, line in enumerate(lines):
        s = line.strip()
        # 首行是图型声明，原样保留，不能当节点名处理
        if idx == 0 and s.lower().startswith(("flowchart", "graph")):
            out.append(line.rstrip())
            continue
        indent = line[: len(line) - len(line.lstrip())]
        # 救回旧版 sanitize 改坏的 subgraph / direction：
        # 旧代码把 `subgraph PyTorch` 当节点改写成 `subgraph_PyTorch["subgraph PyTorch"]`，
        # 缓存里若存了这种产物，新代码必须能反向还原，否则只能升 schema 强制重算。
        m_broken_sg = re.match(r'^subgraph_\w+\[\s*"subgraph\s+(.+)"\s*\]\s*$', s, re.IGNORECASE)
        if m_broken_sg:
            out.append(f"{indent}subgraph {m_broken_sg.group(1).strip()}")
            prev_node = None
            continue
        m_broken_dir = re.match(r'^direction_\w+\[\s*"direction\s+(.+)"\s*\]\s*$', s, re.IGNORECASE)
        if m_broken_dir:
            out.append(f"{indent}direction {m_broken_dir.group(1).strip()}")
            continue
        # subgraph / end：结构关键字，原样保留。
        # 若交给下面的 _flowchart_fix_nodes，`subgraph Xbox Series` 会被当成
        # 含空格的裸节点改写成 `subgraph_Xbox_Series["subgraph Xbox Series"]`，
        # 直接把子图语法破坏成普通节点。
        if re.match(r"^subgraph\b", s, re.IGNORECASE) or s.lower() == "end":
            out.append(f"{indent}{s}")
            prev_node = None
            continue
        # 行首 |--> 节点：与前一个节点连成链
        m = re.match(r"^\|-->+\s*(.+)$", s)
        if m:
            target = m.group(1).strip()
            if prev_node:
                out.append(f"{indent}{prev_node} --> {target}")
                prev_node = target
            else:
                # 前面没有节点（首个即 |-->），无法连，丢弃该行避免坏图
                prev_node = target
            continue
        # 普通行：先统一箭头，再修标签写法与非法节点名
        fixed = re.sub(r"-+>+", "-->", s)
        fixed = _flowchart_fix_label_attr(fixed)
        fixed = _flowchart_fix_nested_brackets(fixed)
        fixed = _flowchart_quote_risky_labels(fixed)
        fixed = _flowchart_label_from_colon(fixed)
        fixed = _flowchart_fix_nodes(fixed)
        out.append(f"{indent}{fixed}")
        # 记录本行的源节点（取 --> 左侧，作为后续 |--> 的「前节点」）
        if "-->" in fixed and not fixed.startswith("|"):
            prev_node = fixed.split("-->")[0].strip()
        elif fixed and not fixed.startswith(("subgraph", "end")):
            # 独立节点声明行，也可作为前节点
            prev_node = fixed
    return "\n".join(out)


def _sanitize_class_diagram(lines: list[str]) -> str:
    """修复 classDiagram 的常见语法错误。

    1. 误用大写 `Class` 关键字 → 规范为小写 `class`（大小写敏感，大写会被当类名导致
       `Class AIOfficeSDK {` 报 Lexical error: Unrecognized text）。
    2. `class X` 后直接顶格写 `+成员`（无花括号、无冒号）→ 收集成员合并成 `X { ... }`。
       （classDiagram 成员必须用 `X : 成员` 或 `X { 成员 }`，顶格裸写成员非法。）
    注意：类名本身允许连字符（官方命名规范含 dashes），不做替换。
    """
    out: list[str] = []
    pending_members: list[str] = []  # 收集 `class X` 后顶格的成员行（仅在花括号外）
    in_braces = False  # 是否处于 `class X { ... }` 花括号块内

    for line in lines:
        s = line.strip()
        if not s:
            continue
        # 行首 `Class `（大写）→ `class `（小写关键字）
        if re.match(r"^Class\b", s):
            s = "class" + s[len("Class"):]

        # 花括号状态：进入块
        if not in_braces and re.match(r"^class\s+\S+\s*\{", s):
            in_braces = True
            out.append(s)
            continue

        # 花括号内：成员/闭合，原样保留，遇到 } 退出块
        if in_braces:
            out.append(s)
            if s == "}":
                in_braces = False
            continue

        # 花括号外：顶格成员行（+/-/#/~ 开头，非关系行）→ 收集到 pending
        if re.match(r"^[+#~-]", s) and not re.search(r"<\|--|-->|--|<--|\.\.>", s):
            pending_members.append(s)
            continue

        # 其他行（新的 class 声明 / 关系 / 注释）：先 flush 积压的成员
        if pending_members:
            if out and out[-1].startswith("class ") and "{" not in out[-1]:
                out[-1] = out[-1] + " {"
                out.extend(pending_members)
                out.append("}")
            pending_members = []

        # 关系行修复：`A --| uses | B`（--| 后跟非 > 的错误写法）→ `A --> B : uses`
        rel = re.match(r"^(\S+)\s*--\|\s*([^|]+)\|\s*(\S+)\s*$", s)
        if rel:
            src, label, dst = rel.group(1), rel.group(2).strip(), rel.group(3)
            s = f"{src} --> {dst} : {label}" if label else f"{src} --> {dst}"

        out.append(s)

    # 循环结束，flush 残留成员
    if pending_members and out and out[-1].startswith("class ") and "{" not in out[-1]:
        out[-1] = out[-1] + " {"
        out.extend(pending_members)
        out.append("}")
    return "\n".join(out)


def _noop_analysis(e: Event) -> Analysis:
    """降级产物：用原始信息填充，明确打标 degraded。"""
    return Analysis(
        event=e, summary=e.title, category="未分类",
        highlights=e.detail[:200], recommendation="",
        interpretation="", degraded=True,
        language=e.language, license=e.license,
    )


def _analysis_to_cache(a: Analysis) -> dict:
    """把 Analysis 转成可缓存的字段字典（不含 event，event 每次重新采集）。"""
    return {
        "summary": a.summary,
        "category": a.category,
        "highlights": a.highlights,
        "recommendation": a.recommendation,
        "interpretation": a.interpretation,
        "diagram": a.diagram,
        "tldr": a.tldr,
        "language": a.language,
        "license": a.license,
        "keywords": a.keywords,
        "related": a.related,
        "action_urgency": a.action_urgency,
        "degraded": a.degraded,
    }


def _analysis_from_cache(e: Event, cached: dict) -> Analysis:
    """从缓存字段字典还原 Analysis（绑定本次采集到的 event）。"""
    return Analysis(
        event=e,
        summary=cached.get("summary", ""),
        category=cached.get("category", "其他"),
        highlights=cached.get("highlights", ""),
        recommendation=cached.get("recommendation", ""),
        interpretation=cached.get("interpretation", ""),
        diagram=_sanitize_mermaid(cached.get("diagram", "")),
        tldr=cached.get("tldr", ""),
        language=cached.get("language", ""),
        license=cached.get("license", ""),
        keywords=cached.get("keywords", []),
        related=cached.get("related", []),
        action_urgency=cached.get("action_urgency", ""),
        degraded=cached.get("degraded", False),
    )


def analyze_with_cache(analyzer: "BaseAnalyzer", events: list[Event], state) -> list[Analysis]:
    """带缓存的分析：命中缓存的 event 直接复用上次解读，未命中才调 LLM。

    这是分频调度的关键——同一事件（同 repo 同 kind）在多次运行间不重复分析，
    避免高频下重复烧 LLM 配额。缓存由 State.analysis_cache 持久化。

    注意：降级产物（degraded=True）不写缓存，下次仍会重试 LLM，避免「一旦
    LLM 临时失败就永久锁定降级结果」。
    """
    cached_analyses: list[Analysis] = []
    to_analyze: list[Event] = []

    for e in events:
        cached = state.get_cached_analysis(e.fingerprint())
        if cached is not None and not cached.get("degraded") \
                and cached.get("_v") == ANALYSIS_SCHEMA_VERSION:
            cached_analyses.append(_analysis_from_cache(e, cached))
        else:
            to_analyze.append(e)

    # 未命中的才调 LLM 分析（空列表时跳过，避免无谓的 LLM 调用）
    fresh = analyzer.analyze(to_analyze) if to_analyze else []

    # 回写缓存：成功的分析结果写入缓存，降级的不写
    for a in fresh:
        if not a.degraded:
            entry = _analysis_to_cache(a)
            entry["_v"] = ANALYSIS_SCHEMA_VERSION
            state.cache_analysis(a.event.fingerprint(), entry)

    # 合并：按原 events 顺序输出，保证与输入顺序一致
    fresh_map = {a.event.fingerprint(): a for a in fresh}
    cached_map = {a.event.fingerprint(): a for a in cached_analyses}
    return [fresh_map.get(e.fingerprint()) or cached_map[e.fingerprint()] for e in events]


class BaseAnalyzer:
    def __init__(self):
        self.last_errors: list[str] = []

    def _call_llm(self, prompt: str, max_tokens: int) -> str:
        """调用具体 provider 并返回文本内容；由子类实现。"""
        raise NotImplementedError

    def _extract_batch(self, events: list[Event]) -> list[dict]:
        """阶段一：从 README 抽取事实卡。解析失败抛 ValueError，由调用方整批降级。"""
        raw = self._call_llm(
            PROMPT_EXTRACT.format(events=_events_payload(events)), MAX_EXTRACT_TOKENS,
        )
        try:
            return _parse_fact_cards(raw, events)
        except ValueError as e:
            raise ValueError(f"事实抽取解析失败（原始返回前 200 字: {raw[:200]!r}）: {e}") from e

    def _write_batch(self, events: list[Event], cards: list[dict]) -> _BatchResult:
        """阶段二：只基于事实卡撰写研判与架构图。"""
        raw = self._call_llm(
            PROMPT_WRITE.format(cards=_cards_payload(events, cards)), MAX_OUTPUT_TOKENS,
        )
        try:
            analyses = _parse_analyses(raw, events)
        except ValueError as e:
            return _BatchResult(errors=[f"撰写解析失败（原始返回前 200 字: {raw[:200]!r}）: {e}"])
        # 确定性兜底：模型不得在缺少事实时虚构架构图或竞品。
        card_by_event = {id(e): c for e, c in zip(events, cards)}
        for a in analyses:
            card = card_by_event.get(id(a.event), {})
            if not card.get("architecture_evidence"):
                a.diagram = ""
            if not card.get("competitors"):
                a.related = []
        return _BatchResult(analyses=analyses)

    def _write_direct_batch(self, events: list[Event]) -> _BatchResult:
        """单段直写兜底：README 稀疏或抽取失败时，直接用原始材料生成研判。"""
        raw = self._call_llm(
            PROMPT_DIRECT.format(events=_events_payload(events)), MAX_OUTPUT_TOKENS,
        )
        try:
            analyses = _parse_analyses(raw, events)
        except ValueError as e:
            return _BatchResult(errors=[f"直写解析失败（原始返回前 200 字: {raw[:200]!r}）: {e}"])
        # 稀疏 README 没有可靠架构证据，确定性丢弃模型可能编造的图与竞品
        for a in analyses:
            a.diagram = ""
            a.related = []
        return _BatchResult(analyses=analyses)

    def analyze(self, events: list[Event]) -> list[Analysis]:
        return _analyze_in_batches(self, events)


def _post_json(url: str, payload: dict, headers: dict, timeout: int = REQUEST_TIMEOUT) -> dict:
    """POST + 重试：网络错误 / 429 / 5xx 时退避重试，最多 MAX_RETRIES 次。"""
    last_exc: Exception | None = None
    for attempt in range(MAX_RETRIES + 1):
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=timeout)
            if resp.status_code == 429 or resp.status_code >= 500:
                last_exc = requests.HTTPError(f"HTTP {resp.status_code}")
                _backoff(attempt)
                continue
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException as e:
            last_exc = e
            _backoff(attempt)
    raise RuntimeError(f"LLM 请求失败（重试 {MAX_RETRIES} 次后）: {last_exc}")


def _backoff(attempt: int) -> None:
    # 指数退避，上限 90s：Gemini 免费层的 429/503 常需较长恢复时间（"high demand"
    # 的 503 尤其如此），30s 不够，故提高到 90s。attempt=0 时约 2s，逐级翻倍。
    if attempt < MAX_RETRIES:
        time.sleep(min(2 ** (attempt + 1), 90))


def _sanitize_request_error(e: requests.RequestException) -> Exception:
    """去掉异常信息中的 key 参数（如 ?key=AQ.xxx），避免密钥泄漏到日报/日志。"""
    msg = str(e)
    msg = re.sub(r"(\?|&)key=[^&\s\)\]\"']+", r"\1key=***", msg)
    return type(e)(msg)


# 形似密钥的长串（连续 20+ 位字母数字/hex/base64，含 . / _ / - 分隔符），用于脱敏。
_SECRETISH_RE = re.compile(r"[A-Za-z0-9._\-]{20,}")


def _redact_secretish(text: str) -> str:
    """把形似密钥的长串打码（如 API key、token），用于留痕时避免泄漏到日志/日报。"""
    if not text:
        return ""
    return _SECRETISH_RE.sub(lambda m: m.group(0)[:4] + "…[已脱敏]", text)


class GitHubModelsAnalyzer(BaseAnalyzer):
    """GitHub Models 推理 API，使用 Actions 内置 GITHUB_TOKEN。"""

    ENDPOINT = "https://models.github.ai/inference/chat/completions"

    def __init__(self, token: str, model: str):
        super().__init__()
        self.token = token
        self.model = model

    def _call_llm(self, prompt: str, max_tokens: int) -> str:
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3,
            "max_tokens": max_tokens,
            # 强制 JSON 结构输出（针对 OpenAI 兼容接口）
            "response_format": {"type": "json_object"},
        }
        resp_json = _post_json(
            self.ENDPOINT, payload,
            {"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"},
        )
        return resp_json["choices"][0]["message"]["content"]


class GeminiAnalyzer(BaseAnalyzer):
    def __init__(self, api_key: str, model: str):
        super().__init__()
        self.api_key = api_key
        self.model = model

    def _call_llm(self, prompt: str, max_tokens: int) -> str:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            # 强制 JSON 输出；temperature 已被 Gemini 3.x 废弃，不再传采样参数
            "generationConfig": {"responseMimeType": "application/json",
                                  "maxOutputTokens": max_tokens},
        }
        last_exc: Exception | None = None
        for attempt in range(MAX_RETRIES + 1):
            try:
                # key 必须通过 x-goog-api-key 请求头传递，而非 ?key= 查询参数
                resp = requests.post(
                    url, json=payload, timeout=REQUEST_TIMEOUT,
                    headers={"x-goog-api-key": self.api_key, "Content-Type": "application/json"},
                )
                if resp.status_code == 429 or resp.status_code >= 500:
                    last_exc = requests.HTTPError(self._describe_http_error(resp))
                    _backoff(attempt)
                    continue
                resp.raise_for_status()
                return resp.json()["candidates"][0]["content"]["parts"][0]["text"]
            except requests.RequestException as e:
                last_exc = _sanitize_request_error(e)
                _backoff(attempt)
        raise RuntimeError(f"LLM 请求失败（重试 {MAX_RETRIES} 次后）: {last_exc}")

    @staticmethod
    def _describe_http_error(resp) -> str:
        """把非 2xx 响应的状态码 + 响应体摘要拼进错误信息，便于事后诊断。

        响应体可能包含密钥/敏感信息，截断到 300 字并做一次脱敏。
        """
        body = ""
        try:
            text = resp.text[:300]
            body = _redact_secretish(text)
        except Exception:  # noqa: BLE001
            body = ""
        return f"HTTP {resp.status_code}" + (f" | body: {body}" if body else "")

class OpenAICompatAnalyzer(BaseAnalyzer):
    """OpenAI 兼容端点（自定义 base_url + model + api_key）。"""

    def __init__(self, base_url: str, api_key: str, model: str):
        super().__init__()
        self.base_url = base_url.rstrip("/") + "/chat/completions"
        self.api_key = api_key
        self.model = model

    def _call_llm(self, prompt: str, max_tokens: int) -> str:
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3,
            "max_tokens": max_tokens,
            "response_format": {"type": "json_object"},
        }
        resp_json = _post_json(
            self.base_url, payload,
            {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
        )
        return resp_json["choices"][0]["message"]["content"]


def _analyze_in_batches(analyzer, events: list[Event]) -> list[Analysis]:
    """两段式分析 + 单段直写兜底，尽量不让条目降级。

    - README 稀疏（清洗后 < SPARSE_README_CHARS）跳过抽取，直接走单段直写；
    - 事实抽取失败或某条未返回事实卡时，该条进入单段直写队列，而不是变成裸条目；
    - 只有单段直写也失败时，才退化为 _noop_analysis。
    错误统一写入 analyzer.last_errors，便于事后诊断。
    """
    if not events:
        return []
    analyzer.last_errors = []

    sparse = [e_ for e_ in events if _is_sparse_event(e_)]
    rich = [e_ for e_ in events if not _is_sparse_event(e_)]
    cards_by_fp: dict[str, dict] = {}
    fallback: list[Event] = list(sparse)

    # 阶段一：只对 README 充足的事件抽取事实卡
    for i, start in enumerate(range(0, len(rich), EXTRACT_BATCH_SIZE)):
        batch = rich[start:start + EXTRACT_BATCH_SIZE]
        if i > 0:
            time.sleep(BATCH_INTERVAL)  # 批间休眠，降低限流
        try:
            cards = analyzer._extract_batch(batch)  # type: ignore[attr-defined]
        except Exception as e:  # noqa: BLE001 - 抽取失败转单段直写
            analyzer.last_errors.append(f"事实抽取失败，改用单段直写：{e}")
            fallback.extend(batch)
            continue
        for e_, card in zip(batch, cards):
            if card:
                cards_by_fp[e_.fingerprint()] = card
            else:
                fallback.append(e_)
                analyzer.last_errors.append(f"{e_.repo} 未抽取到事实卡，改用单段直写")

    # 阶段二：基于事实卡撰写
    written: dict[str, Analysis] = {}
    writable = [e_ for e_ in rich if e_.fingerprint() in cards_by_fp]
    for i, start in enumerate(range(0, len(writable), BATCH_SIZE)):
        batch = writable[start:start + BATCH_SIZE]
        if i > 0:
            time.sleep(BATCH_INTERVAL)
        try:
            br = analyzer._write_batch(  # type: ignore[attr-defined]
                batch, [cards_by_fp[e_.fingerprint()] for e_ in batch],
            )
        except Exception as e:  # noqa: BLE001 - 撰写失败转单段直写
            br = _BatchResult(errors=[str(e)])
        if br.errors:
            analyzer.last_errors.extend(br.errors)
            fallback.extend(batch)
            continue
        for a in br.analyses:
            written[a.event.fingerprint()] = a
        covered = {a.event.repo for a in br.analyses}
        for e_ in batch:
            if e_.repo not in covered:
                fallback.append(e_)
                analyzer.last_errors.append(f"{e_.repo} 未在 LLM 返回中出现，改用单段直写")

    # 阶段三：单段直写兜底（稀疏 README + 前两阶段失败的事件）
    for i, start in enumerate(range(0, len(fallback), BATCH_SIZE)):
        batch = fallback[start:start + BATCH_SIZE]
        if i > 0:
            time.sleep(BATCH_INTERVAL)
        try:
            br = analyzer._write_direct_batch(batch)  # type: ignore[attr-defined]
        except Exception as e:  # noqa: BLE001 - 直写失败才最终降级
            br = _BatchResult(errors=[str(e)])
        if br.errors:
            analyzer.last_errors.extend(br.errors)
            continue
        for a in br.analyses:
            written[a.event.fingerprint()] = a
        covered = {a.event.repo for a in br.analyses}
        for e_ in batch:
            if e_.repo not in covered:
                analyzer.last_errors.append(f"{e_.repo} 直写未返回结果，已降级")

    return [written.get(e_.fingerprint()) or _noop_analysis(e_) for e_ in events]


class NoopAnalyzer(BaseAnalyzer):
    """无 LLM 降级：直接用原始信息填充，明确打标。"""

    def analyze(self, events: list[Event]) -> list[Analysis]:
        self.last_errors = []
        return [_noop_analysis(e) for e in events]


class FallbackAnalyzer(BaseAnalyzer):
    """主备链式降级：主 provider 失败（某批 degraded）时，把失败条目交给备胎重试。

    与逐条降级到 Noop 不同，这里在「批」粒度做 provider 级切换——主 provider 因
    限流/宕机（如 Gemini 免费层 503 "high demand"）整体不可用时，自动切到备胎，
    备胎同样失败才最终降级为原始信息。这样单家限流不再影响日报质量。

    注意：本类只负责「整批失败 → 换 provider」，不做条目级合并，因为各 provider
    返回的 Analysis 与 event 是一一对应的，只需把 degraded 的条目交给下一个
    provider 重新分析。
    """

    def __init__(self, providers: list[BaseAnalyzer]):
        super().__init__()
        self.providers = providers

    def analyze(self, events: list[Event]) -> list[Analysis]:
        self.last_errors = []
        if not events:
            return []
        if not self.providers:
            return [_noop_analysis(e) for e in events]

        # 逐 provider 处理：每轮只把上一轮仍 degraded 的条目交给下一个 provider
        remaining = events
        results: dict[str, Analysis] = {}  # key = event.fingerprint()

        for provider in self.providers:
            if not remaining:
                break
            try:
                batch = provider.analyze(remaining)
            except Exception as e:  # noqa: BLE001 - provider 异常则整体降级给下一个
                batch = [_noop_analysis(e) for e in remaining]
                provider.last_errors = [str(e)]

            # 成功（非 degraded）的写入结果；仍 degraded 的留给下一个 provider
            still_failed: list[Event] = []
            for a in batch:
                if a.degraded:
                    still_failed.append(a.event)
                else:
                    results[a.event.fingerprint()] = a
            remaining = still_failed

        # 所有 provider 都失败后，用 Noop 兜底并记录错误
        if remaining:
            self.last_errors.append(
                f"{len(remaining)} 条事件在所有 provider 均失败，已降级为原始信息"
            )
            for e in remaining:
                results[e.fingerprint()] = _noop_analysis(e)

        # 按原 events 顺序输出
        return [results[e.fingerprint()] for e in events]


def _build_openai_compat(api_key: str | None, base_url: str | None,
                         model: str | None) -> BaseAnalyzer | None:
    """按 OPENAI 兼容三要素构建 analyzer；缺任一要素返回 None（视为未配置）。"""
    if api_key and base_url:
        return OpenAICompatAnalyzer(base_url, api_key, model or "")
    return None


def create_analyzer(settings: Settings) -> BaseAnalyzer:
    """按 provider 配置选择实现，并支持「主备双 provider 自动降级」。

    重要：GitHub Models 已于 2026-07-30 全面退役，models.github.ai 端点只返回
    text/plain 的 "OK" 占位符，不再提供推理。因此不再支持 github-models provider。

    优先级：
    - provider = none：纯采集模式（NoopAnalyzer）
    - provider 显式 gemini / openai：走指定 provider（无 key 则 Noop）
    - provider = auto（默认）：主 = 智谱（OPENAI_* 三要素，默认模型 glm-4-flash），
      备 = 备用 provider（BACKUP_* 三要素，预留、未填则跳过）。主备都配时用
      FallbackAnalyzer 链式降级，任一 provider 失败自动切另一个。

    环境变量约定：
    - 主 provider：OPENAI_API_KEY / OPENAI_BASE_URL / OPENAI_MODEL
    - 备用 provider：BACKUP_API_KEY / BACKUP_BASE_URL / BACKUP_MODEL
    备用 provider 未配置（缺 key）时不影响主 provider 正常工作。
    """
    provider = settings.llm_provider
    gemini_key = os.environ.get("GEMINI_API_KEY")

    if provider == "none":
        return NoopAnalyzer()

    if provider == "gemini":
        return GeminiAnalyzer(gemini_key, settings.gemini_model) if gemini_key else NoopAnalyzer()

    if provider == "openai":
        openai_key = os.environ.get("OPENAI_API_KEY")
        openai_base = os.environ.get("OPENAI_BASE_URL")
        model = os.environ.get("OPENAI_MODEL", settings.openai_model)
        return _build_openai_compat(openai_key, openai_base, model) or NoopAnalyzer()

    # auto：主 = 智谱（OpenAI 兼容），备 = 备用 provider（预留）
    primary_model = os.environ.get("OPENAI_MODEL", settings.openai_model)
    primary = _build_openai_compat(
        os.environ.get("OPENAI_API_KEY"),
        os.environ.get("OPENAI_BASE_URL"),
        primary_model,
    )

    backup = _build_openai_compat(
        os.environ.get("BACKUP_API_KEY"),
        os.environ.get("BACKUP_BASE_URL"),
        os.environ.get("BACKUP_MODEL", settings.backup_model),
    )

    # 组装主备链：只有配置了的才进入
    chain = [p for p in (primary, backup) if p is not None]
    if len(chain) > 1:
        return FallbackAnalyzer(chain)
    if len(chain) == 1:
        return chain[0]
    return NoopAnalyzer()
