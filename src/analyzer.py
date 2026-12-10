"""LLM 分析：可插拔 provider（GitHub Models / Gemini / OpenAI 兼容），无 Key 时降级为原始信息。

健壮性设计：
- 强制 JSON 结构化输出（response_format / responseMimeType / response_format）
- 重试（网络错误 + 5xx + 429，最多 2 次）
- 分批（每批最多 BATCH_SIZE 条），单批失败不影响其它批（单条级降级）
- 解析健壮：空内容 / 自然语言 / 围栏变体均不崩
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

BATCH_SIZE = 3          # 每批最多分析的事件数。富化 README 后单条解读显著变长（5 段 + 架构图），
                        # 6 条/批会撑爆模型 max_tokens 导致 JSON 被截断、整批降级，故降到 3。
MAX_OUTPUT_TOKENS = 3000  # 显式抬高输出上限（默认值偏低会截断长文本解读），3 条/批可完整放下
MAX_RETRIES = 3         # 网络/服务端错误的重试次数
REQUEST_TIMEOUT = 180   # 单批 3 条长文 + mermaid 留足生成时间
BATCH_INTERVAL = 5      # 批间休眠秒数，降低 TPM 限流概率（免费层每分钟 token 有限）

# 分析缓存 schema 版本：Analysis 字段 / PROMPT 结构变化时递增，旧缓存自动失效。
# v2：新增 tldr/language/license/keywords/related/action_urgency，diagram 改为结构化 JSON。
# v3：diagram 回退为 mermaid 代码（并支持按项目类型选图型），旧 JSON 图缓存需失效重算。
# v4：新增 mermaid 校验修复（_sanitize_mermaid），旧缓存里的坏图需重算修复。
# v5：interpretation 从 4 段扩充为 5 段（新增【背景与趋势】）+ 字数放宽到 500~800，旧解读缓存需失效重算。
# v6：prompt 诚实化（禁止推测、字数弹性、diagram 可空）；language/license 改为 Event 直填；
#     Event 指纹加 detail 摘要。旧缓存全部失效重算。
# v7：提示词整体重写——角色改为技术选型读者；竞品强制同领域同定位并说明边界差异；
#     核心机制必须点名 README 中真实模块/文件/命令/算法；架构图由「可空」改为「默认必画」；
#     篇幅 600~900。旧缓存全部失效重算。
ANALYSIS_SCHEMA_VERSION = 7

PROMPT = """你是技术雷达分析师，服务对象是正在做技术选型的资深工程师。他们最反感两件事：没有事实支撑的套话，以及把自己的项目和定位不同的东西硬凑成"竞品"。

每条事件都附有真实材料：readme（完整 README，可能为空）、topics、language、license、detail（简介或更新说明）、stars。
请基于这些材料写出**可核查、可决策**的研判，而不是复述简介。

严格输出 JSON 数组（不要任何解释文字，不要用 markdown 代码块包裹），每项字段：

- index: 输入事件的 index（整数，原样返回）
- summary: 一句话定位（<=50字）
- tldr: 一句话结论（<=40字），必须是一个明确判断（做什么用 / 替代谁 / 风险在哪），不能复述简介
- category: 只能从以下 7 个值中选一个: AI基础设施 / 大模型 / 数据库 / DevOps / 前端 / 安全 / 其他
- keywords: 技术关键词数组（3~6 个）
- related: 2~3 个**同领域同定位**的具体项目，每项写成 "项目名：一句话边界差异（谁更适合什么场景）"。
  严禁塞入定位不同的通用框架（例如做本地推理引擎的项目，不要填 TensorFlow/PyTorch 这类训练框架）；
  确实没有可比的同类项目时，写 ["暂无直接同类：原因"]。
- action_urgency: 只能是 "高" / "中" / "低"（高=近期技术浪潮核心，低=边缘/小众）
- highlights: 亮点（<=80字），必须包含至少一个 README 中的**具体技术事实**：模块名、算法、命令、
  文件路径、模型名、性能数字，任选其一
- recommendation: 推荐理由（<=50字），写清"谁在什么场景下该看"
- interpretation: 技术解读，**必须是纯文本字符串**（绝对不能输出成 dict/json/py 字面量，
  如 {{'标题': '内容'}} 属于严重错误）。必须包含以下 5 段，用「【】」小标题分段，
  段标题与正文直接连写（例如「【项目定位】它是一套...」）：
  【项目定位】一句话说清它是什么、给谁用、属于哪条技术路线（依据 readme/detail）
  【解决什么问题】readme 中描述的具体痛点与使用场景；没有提及就写「README 未披露」
  【核心机制】必须点名 readme 中实际出现的具体要素：模块名 / 类名 / 文件 / 命令 / 算法 / 模型 / 关键依赖，
    并说明它们如何协作（数据流、调用链、关键步骤）。禁止只写「提供直观界面」「优化了性能」这类泛化描述；
    README 未披露实现细节时，写「README 未披露具体实现」，**禁止推测**
  【与竞品的关系】基于 related 逐个说明：本项目与它在能力边界、适用场景上的差异，
    并给出「什么情况下选它、什么情况下选对方」的可操作判断
  【值不值得跟进】适合什么团队/场景、落地成本（依赖、部署复杂度）、主要风险、建议动作（试用/观望/跳过）
- diagram: 一段 Mermaid 代码，画出该项目真实的技术架构或数据流。要求：
  1. 节点必须使用 readme/detail 中实际出现的组件、模块、服务、数据存储名称，不得虚构组件
  2. 图型按项目性质选择（不要所有项目都用 flowchart）：
     - 处理流水线 / 数据流（爬虫、ETL、消息队列）→ flowchart LR 或 TB
     - 组件间有时序交互（协议、请求-响应、RPC 调用链）→ sequenceDiagram
     - 有状态机 / 生命周期（任务调度、连接状态、编译阶段）→ stateDiagram-v2
     - 模块 / 类关系清晰（SDK、框架）→ classDiagram
  3. 节点/参与者文字用中文且精炼（<=10字），数量 6~15 个
  4. 除非 README 完全是营销文案或纯图片（没有任何技术描述），否则必须画图；
     禁止只画「输入→处理→输出」这类零信息量的图
  5. 各图型语法红线（违反则整图无法渲染）：
     - flowchart：节点用 中文[标签] 或 中文("标签")；箭头用 --> 或 -->|文字|；可用 subgraph 分组
     - sequenceDiagram：**禁止 subgraph**；participant 名称不能含空格（用下划线或驼峰）；
       箭头用 ->> 或 -->>；**每条箭头后必须带 ": 消息文本"**；禁止在交互行使用 flowchart 的 A[标签]
     - stateDiagram-v2：状态用 中文: 描述 或 state 中文 {{ }}；转移用 -->；不要与 flowchart 混用箭头
     - classDiagram：**关键字必须用小写 class**（大写 Class 会被当类名导致报错）；类名不含空格；
       成员用 `类名 {{ 成员 }}` 或 `类名 : +成员`，**不能把 +成员 顶格裸写**；方法用 +方法名()
  6. 只输出 mermaid 源码，不含 ``` 围栏，不要解释文字
  7. 确实无任何架构线索时，diagram 返回空字符串

篇幅与底线：
1. readme 充实写 600~900 字；readme 稀疏可缩到 250~400 字，宁短勿水。
2. interpretation 连成有信息量的段落，不要写成要点列表。
3. 一切事实性陈述必须有 readme/detail 依据；材料不足就明说，不要用行业套话填充。
4. 不要编造版本号、精确数字或未出现的 API 名称。

事件列表：
{events}
"""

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


def _events_payload(events: list[Event]) -> str:
    items = [
        {"index": i, "repo": e.repo, "kind": e.kind, "title": e.title,
         "detail": e.detail[:1000], "stars": e.stars,
         "readme": e.readme, "topics": e.topics,
         "language": e.language, "license": e.license}
        for i, e in enumerate(events)
    ]
    return json.dumps(items, ensure_ascii=False, indent=2)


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
            data = json.loads(text[:idx + 1] + "]")
        except json.JSONDecodeError:
            end = idx
            continue
        return data if isinstance(data, list) else None


def _parse_analyses(raw: str, events: list[Event]) -> list[Analysis]:
    """解析 LLM 返回的 JSON 数组，逐条校验；无法解析时抛异常交由调用方降级。"""
    text = _strip_code_fence(raw)
    if not text:
        raise ValueError("LLM 返回内容为空")
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        data = _salvage_json_array(text)
        if data is None:
            raise ValueError(f"LLM 返回不是合法 JSON: {e}") from e
    if not isinstance(data, list):
        raise ValueError(f"LLM 返回不是 JSON 数组: {type(data).__name__}")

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
            summary=str(item.get("summary", "")).strip(),
            category=category,
            highlights=str(item.get("highlights", "")).strip(),
            recommendation=str(item.get("recommendation", "")).strip(),
            interpretation=str(item.get("interpretation", "")).strip(),
            diagram=_sanitize_mermaid(_strip_mermaid_fence(str(item.get("diagram", "")))),
            tldr=str(item.get("tldr", "")).strip(),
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


def _strip_mermaid_fence(text: str) -> str:
    """去除 diagram 字段可能带上的 ```mermaid / ``` 围栏，只保留 mermaid 源码。"""
    if not text:
        return ""
    text = text.strip()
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
    if not lines:
        return ""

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
            # 被污染的 participant 声明：声明里混入了箭头/冒号（LLM 把 participant 声明
            # 与交互行拼成一行，如 `participant 开发者_->>_bitcoin: 文本`）。
            # 只保留第一个合法 participant 名（箭头/冒号前），丢弃污染部分。
            if re.search(r"-+>+|\s*:\s*", raw):
                raw = re.split(r"-+>+|\s*:\s*", raw)[0].strip().rstrip("_")
                if not raw:
                    continue  # 提取不出合法名，丢弃该行
            if " " in raw:
                # 含空格：构造合法 id（空格→下划线），并用 as 保留显示名
                safe_id = re.sub(r"\s+", "_", raw)
                alias_map[raw] = safe_id
                out.append(f"    participant {safe_id} as {raw}")
            else:
                out.append(f"    participant {raw}")
            continue
        # 普通交互行，保留
        out.append(s)

    if not any("participant" in o for o in out):
        # 没有 participant 声明（LLM 直接写交互，sequenceDiagram 允许省略声明），
        # 返回已去掉 subgraph 的 out（而非原始 lines，避免把 subgraph 又放回去）。
        return "\n".join(out)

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
        for raw, safe in alias_map.items():
            o = re.sub(rf"\b{re.escape(raw)}\b", safe, o)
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


def _sanitize_flowchart(lines: list[str]) -> str:
    """修复 flowchart 的常见语法错误。

    1. 时序图专用箭头 ->> / -->> 换成 -->（flowchart 用 -+>+）。
    2. 行首孤立的 |--> 箭头（LLM 把「带标签箭头 -->|文字|」误拆成独立行，
       前面没有源节点）→ 与前一个节点连成合法链式箭头。
    """
    out: list[str] = []
    prev_node: str | None = None
    for line in lines:
        s = line.strip()
        indent = line[: len(line) - len(line.lstrip())]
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
        # 普通行：先把 ->> 等时序箭头换成 -->
        fixed = re.sub(r"-+>+", "-->", s)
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

    def analyze(self, events: list[Event]) -> list[Analysis]:
        raise NotImplementedError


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
        self.token = token
        self.model = model

    def _analyze_batch(self, events: list[Event]) -> _BatchResult:
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": PROMPT.format(events=_events_payload(events))}],
            "temperature": 0.3,
            "max_tokens": MAX_OUTPUT_TOKENS,
            # 强制 JSON 结构输出（针对 OpenAI 兼容接口）
            "response_format": {"type": "json_object"},
        }
        resp_json = _post_json(
            self.ENDPOINT, payload,
            {"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"},
        )
        content = resp_json["choices"][0]["message"]["content"]
        try:
            return _BatchResult(analyses=_parse_analyses(content, events))
        except ValueError as e:
            return _BatchResult(errors=[f"解析失败（原始返回前 200 字: {content[:200]!r}）: {e}"])

    def analyze(self, events: list[Event]) -> list[Analysis]:
        return _analyze_in_batches(self, events)


class GeminiAnalyzer(BaseAnalyzer):
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model

    def _analyze_batch(self, events: list[Event]) -> _BatchResult:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"
        payload = {
            "contents": [{"parts": [{"text": PROMPT.format(events=_events_payload(events))}]}],
            # 强制 JSON 输出；temperature 已被 Gemini 3.x 废弃，不再传采样参数
            "generationConfig": {"responseMimeType": "application/json",
                                  "maxOutputTokens": MAX_OUTPUT_TOKENS},
        }
        return self._gemini_batch(events, url, payload)

    def _gemini_batch(self, events: list[Event], url: str, payload: dict) -> _BatchResult:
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
                content = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
                try:
                    return _BatchResult(analyses=_parse_analyses(content, events))
                except ValueError as e:
                    return _BatchResult(errors=[f"解析失败（原始返回前 200 字: {content[:200]!r}）: {e}"])
            except requests.RequestException as e:
                last_exc = _sanitize_request_error(e)
                _backoff(attempt)
        return _BatchResult(errors=[f"LLM 请求失败（重试 {MAX_RETRIES} 次后）: {last_exc}"])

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

    def analyze(self, events: list[Event]) -> list[Analysis]:
        return _analyze_in_batches(self, events)


class OpenAICompatAnalyzer(BaseAnalyzer):
    """OpenAI 兼容端点（自定义 base_url + model + api_key）。"""

    def __init__(self, base_url: str, api_key: str, model: str):
        self.base_url = base_url.rstrip("/") + "/chat/completions"
        self.api_key = api_key
        self.model = model

    def _analyze_batch(self, events: list[Event]) -> _BatchResult:
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": PROMPT.format(events=_events_payload(events))}],
            "temperature": 0.3,
            "max_tokens": MAX_OUTPUT_TOKENS,
            "response_format": {"type": "json_object"},
        }
        resp_json = _post_json(
            self.base_url, payload,
            {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
        )
        content = resp_json["choices"][0]["message"]["content"]
        try:
            return _BatchResult(analyses=_parse_analyses(content, events))
        except ValueError as e:
            return _BatchResult(errors=[f"解析失败（原始返回前 200 字: {content[:200]!r}）: {e}"])

    def analyze(self, events: list[Event]) -> list[Analysis]:
        return _analyze_in_batches(self, events)


def _analyze_in_batches(analyzer, events: list[Event]) -> list[Analysis]:
    """分批分析，逐批降级：单批失败只降级该批，不影响其它批。错误写入 analyzer.last_errors。"""
    if not events:
        return []
    analyzer.last_errors = []
    results: list[Analysis] = []
    for i, start in enumerate(range(0, len(events), BATCH_SIZE)):
        batch = events[start:start + BATCH_SIZE]
        if i > 0:
            time.sleep(BATCH_INTERVAL)  # 批间休眠，降低限流
        try:
            br = analyzer._analyze_batch(batch)  # type: ignore[attr-defined]
        except Exception as e:  # noqa: BLE001 - 单批失败降级该批
            br = _BatchResult(errors=[str(e)])
        if br.errors:
            results.extend(_noop_analysis(e) for e in batch)
            analyzer.last_errors.extend(br.errors)
        else:
            results.extend(br.analyses)
            # 补齐漏掉的 index（LLM 少返回的条目），打标降级
            covered = {a.event.repo for a in br.analyses}
            for e in batch:
                if e.repo not in covered:
                    results.append(_noop_analysis(e))
                    analyzer.last_errors.append(f"{e.repo} 未在 LLM 返回中出现，已降级")
    return results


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
