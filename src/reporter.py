"""日报 Markdown / HTML 渲染、写文件、原文归档。"""
import html
import re
from datetime import date
from pathlib import Path

from .analyzer import Analysis

CATEGORY_ORDER = ["AI基础设施", "大模型", "数据库", "DevOps", "前端", "安全", "其他", "未分类"]

# 已知密钥前缀（GCP/OAuth/Generic），只要出现就整段打码，覆盖含 "." 等分隔符的情况。
# 注意：不再用「20+ 位字母数字」的兜底长串规则——它会误伤 GitHub 仓库全名（owner/name
# 连起来常超 20 字符，如 schmidt21402/hwid-spoofer），把标题打成无意义的 "schm…[已脱敏]"。
# 真实密钥都有明确前缀（AIza/ghp_/sk- 等），精确匹配这些前缀已足够，不会误伤仓库名。
_SECRET_PREFIXES = ("AIza", "GOCSPX", "ya29.", "ghp_", "gho_", "ghu_", "github_pat_", "sk-", "AKIA", "ASIA")

# 前缀太短会误伤普通单词里的子串：如 "gitdesk-windows" 里的 "sk-windows" 会被 sk- 前缀
# 误判为密钥。对这些短前缀要求「前缀后至少跟 N 位字符」才视为密钥（真实 sk- 密钥后面
# 是 20+ 位随机串），短前缀（<8 字符）一律加最小长度约束。
_SECRET_MIN_TAIL = {p: (20 if len(p) < 8 else 0) for p in _SECRET_PREFIXES}


def _redact(text: str) -> str:
    """把带已知前缀的密钥串打码，防止 GitHub 推送保护误报阻断日报提交。

    注意：跳过 URL（http/https）与 Markdown 链接，避免破坏仓库链接；
    只匹配已知密钥前缀，不再用宽泛长串规则，避免误伤 GitHub 仓库全名；
    短前缀（如 sk-）要求后面跟足够长的随机串，避免误伤 desk-/disk-/task- 等单词。
    """
    def _redact_one(segment: str) -> str:
        # 保护 URL：把 http(s)://... 拆出来，不脱敏
        parts = re.split(r"(https?://[^\s\)\]\"']+)", segment)
        out = []
        for p in parts:
            if p.startswith(("http://", "https://")):
                out.append(p)  # URL 原样保留
                continue
            for prefix in _SECRET_PREFIXES:
                min_tail = _SECRET_MIN_TAIL[prefix]
                if min_tail > 0:
                    # 短前缀：要求前缀后至少 min_tail 位字符才脱敏
                    p = re.sub(
                        rf"{re.escape(prefix)}(?=[A-Za-z0-9_.\-]{{{min_tail},}})"
                        rf"[A-Za-z0-9_.\-]+",
                        lambda m: m.group(0)[:4] + "…[已脱敏]",
                        p,
                    )
                else:
                    p = re.sub(
                        rf"{re.escape(prefix)}[A-Za-z0-9_.\-]+",
                        lambda m: m.group(0)[:4] + "…[已脱敏]",
                        p,
                    )
            out.append(p)
        return "".join(out)

    return _redact_one(text)


def _category_sort_key(category: str) -> int:
    return CATEGORY_ORDER.index(category) if category in CATEGORY_ORDER else len(CATEGORY_ORDER)


def _normalize_category(category: str) -> str:
    """把 LLM 可能返回的异常分类名规整到白名单，未知分类归入「其他」。"""
    c = (category or "").strip()
    return c if c in CATEGORY_ORDER else "其他"


def _render_md_overview(body: list[Analysis]) -> list[str]:
    """渲染 md 顶部统计总览：几行 key 值 + 分类分布表格。"""
    if not body:
        return []
    stars = [a.event.stars for a in body]
    total = len(body)
    avg = sum(stars) / total
    top = max(body, key=lambda a: a.event.stars)
    high = sum(1 for a in body if a.action_urgency == "高")
    mid = sum(1 for a in body if a.action_urgency == "中")
    low = sum(1 for a in body if a.action_urgency == "低")

    lines = [
        "## 今日总览",
        "",
        f"- 收录 **{total}** 条动态",
        f"- 平均 **{avg / 1000:.1f}k** Stars，最高 **[{top.event.repo}]({top.event.url})**（{top.event.stars:,}★）",
        f"- 跟进优先级：高 **{high}** · 中 **{mid}** · 低 **{low}**（高=近期技术浪潮核心，中=值得关注，低=边缘/小众）",
        "",
        "| 分类 | 数量 |",
        "|---|---|",
    ]
    groups: dict[str, list[Analysis]] = {}
    for a in body:
        groups.setdefault(_normalize_category(a.category), []).append(a)
    for category in sorted(groups, key=_category_sort_key):
        lines.append(f"| {category} | {len(groups[category])} |")
    lines.append("")
    return lines


def render_daily_report(day: date, analyses: list[Analysis], failures: list[str],
                        llm_errors: list[str] | None = None) -> str:
    """渲染日报。failures 为采集异常；llm_errors 为 LLM 分析降级信息，分章节展示。"""
    lines = [f"# 开源技术雷达日报 {day.isoformat()}", ""]
    if not analyses:
        lines += ["今日无值得关注的新动态。", ""]

    # 正文与降级分开展示：降级条目（degraded=True）不进正文，归入「降级条目」章节
    body = [a for a in analyses if not a.degraded]
    degraded = [a for a in analyses if a.degraded]

    # 顶部统计总览（方案 ③）：几行 key 值 + 分类分布表格
    if body:
        lines += _render_md_overview(body)

    groups: dict[str, list[Analysis]] = {}
    for a in body:
        cat = _normalize_category(a.category)
        groups.setdefault(cat, []).append(a)

    for category in sorted(groups, key=_category_sort_key):
        lines.append(f"## {category}")
        lines.append("")
        for a in groups[category]:
            _render_item(lines, a)

    if degraded:
        lines.append("## 降级条目")
        lines.append("")
        lines.append("> 以下条目因 LLM 分析失败，仅保留原始信息，未做技术解读。")
        lines.append("")
        for a in degraded:
            _render_item(lines, a)

    if llm_errors:
        lines.append("## 分析降级说明")
        lines.append("")
        lines += [f"- {e}" for e in llm_errors]
        lines.append("")

    if failures:
        lines.append("## 采集异常")
        lines.append("")
        lines += [f"- {f}" for f in failures]
        lines.append("")

    return "\n".join(lines)


def _render_item(lines: list[str], a: Analysis) -> None:
    """渲染单条动态为一个小节（标题 + 结论 + 定位 + 解读 + 亮点 + 推荐 + 建议动作）。"""
    lines.append(f"### [{a.event.title}]({a.event.url})")
    lines.append("")
    lines.append(f"- Stars: {a.event.stars}")
    if a.language and a.language != "未知":
        lines.append(f"- 语言: {a.language}")
    if a.license and a.license != "未知":
        lines.append(f"- 许可证: {a.license}")
    if a.action_urgency:
        lines.append(f"- 跟进优先级: {a.action_urgency}")
    if a.tldr:
        lines.append(f"- 结论: {_redact(a.tldr)}")
    if a.summary:
        lines.append(f"- 定位: {_redact(a.summary)}")
    if a.keywords:
        lines.append(f"- 关键词: {' / '.join(a.keywords)}")
    if a.interpretation:
        # 解读按【小标题】分段，逐段换行，提升可读性
        lines.append("")
        lines.append("**技术解读**")
        lines.append("")
        blocks = _interp_blocks(a.interpretation)
        if blocks:
            for title_txt, body_txt in blocks:
                if title_txt:
                    lines.append(f"**{title_txt}** {_redact(body_txt)}")
                else:
                    lines.append(_redact(body_txt))
        else:
            lines.append(_redact(a.interpretation))
    if a.highlights:
        lines.append(f"- 亮点: {_redact(a.highlights)}")
    if a.related:
        lines.append(f"- 关联/竞品: {'、'.join(a.related)}")
    if a.recommendation:
        lines.append(f"- 推荐理由: {_redact(a.recommendation)}")
    if a.diagram:
        lines.append("")
        lines.append("架构图：")
        lines.append("")
        lines.append("```mermaid")
        lines.append(a.diagram.strip())
        lines.append("```")
    lines.append("")


def write_report(content: str, reports_dir: Path, day: date, suffix: str = "") -> Path:
    """写日报到 reports/<YYYY-MM>/<YYYY-MM-DD>[suffix].md，按年月归档。"""
    month_dir = reports_dir / day.strftime("%Y-%m")
    month_dir.mkdir(parents=True, exist_ok=True)
    path = month_dir / f"{day.isoformat()}{suffix}.md"
    path.write_text(content, encoding="utf-8")
    return path


def archive_docs(analyses: list[Analysis], archive_dir: Path, day: date) -> list[Path]:
    """把事件原文（release notes / README 摘录）按日期归档，返回写入的文件。"""
    written: list[Path] = []
    for a in analyses:
        if not a.event.detail:
            continue
        safe_name = re.sub(r"[^\w.-]", "_", a.event.repo)
        path = archive_dir / day.strftime("%Y-%m") / day.isoformat() / f"{safe_name}--{a.event.kind}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        body = f"# {a.event.title}\n\n来源: {a.event.url}\n\n---\n\n{_redact(a.event.detail)}\n"
        if a.event.readme:
            body += f"\n## README 摘录\n\n{_redact(a.event.readme)}\n"
        path.write_text(body, encoding="utf-8")
        written.append(path)
    return written


_HTML_CSS = """
:root {
  --bg: #ffffff; --surface: #f7f7f5; --text: #1a1a1a; --muted: #666666;
  --border: #e5e5e0; --accent: #378ADD; --accent-bg: #E6F1FB;
  --teal: #0F6E56; --teal-bg: #E1F5EE; --amber: #854F0B; --amber-bg: #FAEEDA;
  --red: #A32D2D; --red-bg: #FCEBEB; --purple: #534AB7; --purple-bg: #EEEDFE;
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--text);
  font-family: -apple-system, "Segoe UI", "Microsoft YaHei", sans-serif; line-height: 1.65; }
h1 { font-size: 22px; font-weight: 600; margin: 0 0 4px; }
.subtitle { color: var(--muted); font-size: 13px; margin: 0 0 1rem; }

/* 整体布局：左侧固定侧边栏 + 右侧内容 */
.layout { display: flex; min-height: 100vh; }
.sidebar { position: sticky; top: 0; align-self: flex-start; width: 250px; flex-shrink: 0;
  height: 100vh; padding: 1.25rem 0.75rem; overflow-y: auto;
  background: var(--surface); border-right: 1px solid var(--border); }
.sidebar-title { font-size: 13px; font-weight: 600; color: var(--muted); margin: 0 0 0.5rem; padding: 0 0.75rem; }
.sb-cat { font-size: 12px; font-weight: 600; color: var(--muted); padding: 8px 10px 4px;
  margin-top: 6px; border-top: 1px solid var(--border); }
.sb-cat:first-of-type { border-top: none; margin-top: 0; }
.sidebar a { display: block; color: var(--text); text-decoration: none; font-size: 12px;
  padding: 3px 10px; border-radius: 5px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.sidebar a:hover { background: var(--accent); color: #fff; }
.sidebar a.active { background: var(--accent); color: #fff; }
.sb-star { color: var(--muted); font-size: 10px; margin-left: 4px; }
.sidebar a:hover .sb-star, .sidebar a.active .sb-star { color: #fff; }

.main { flex: 1; padding: 2rem 2rem 3rem; max-width: 940px; }

/* 顶部总览（方案 A）：分类 + 项目列表 */
.overview { margin-bottom: 2rem; }
.overview-title { font-size: 15px; font-weight: 600; margin: 0 0 0.25rem; }
.overview-sub { color: var(--muted); font-size: 12px; margin: 0 0 1rem; }
.cat-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 12px; }
.cat-card { background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
  padding: 0.9rem 1rem; }
.cat-head { display: flex; align-items: center; gap: 8px; margin-bottom: 0.4rem; }
.cat-dot { width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }
.cat-title { font-size: 13px; font-weight: 600; }
.cat-count { font-size: 11px; color: var(--muted); }
.cat-list { list-style: none; margin: 0; padding: 0; }
.cat-list li { display: flex; justify-content: space-between; align-items: center;
  font-size: 12px; padding: 2px 0; border-bottom: 1px dashed var(--border); }
.cat-list li:last-child { border-bottom: none; }
.cat-repo { color: var(--accent); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.cat-repo a { color: inherit; text-decoration: none; }
.cat-repo a:hover { text-decoration: underline; }
.cat-star { color: var(--muted); font-size: 10px; flex-shrink: 0; margin-left: 8px; }

.section-title { font-size: 16px; font-weight: 600; margin: 2rem 0 1rem;
  padding-left: 10px; border-left: 3px solid var(--accent); }
.card { background: var(--bg); border: 1px solid var(--border); border-radius: 12px;
  padding: 1.25rem 1.5rem; margin-bottom: 1.25rem; scroll-margin-top: 1rem; }
.card-head { display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; }
.repo-name { font-size: 16px; font-weight: 600; color: var(--accent); }
.repo-name a { color: inherit; text-decoration: none; }
.repo-name a:hover { text-decoration: underline; }
.tag { font-size: 11px; padding: 1px 8px; border-radius: 10px;
  background: var(--surface); color: var(--muted); border: 1px solid var(--border); }
.tag-urg { border: none; color: #fff; font-weight: 500; }
.tag-h { background: var(--red); } .tag-m { background: var(--amber); } .tag-l { background: var(--teal); }

.tldr { background: var(--accent-bg); border-left: 3px solid var(--accent); border-radius: 6px;
  padding: 0.55rem 0.8rem; margin: 0.75rem 0; font-size: 13px; color: #185FA5; }
.tldr b { font-weight: 600; }

.metrics { display: grid; grid-template-columns: repeat(auto-fit, minmax(110px, 1fr));
  gap: 10px; margin: 0.9rem 0; }
.metric { background: var(--surface); border-radius: 8px; padding: 0.6rem 0.8rem; }
.metric .label { font-size: 11px; color: var(--muted); }
.metric .value { font-size: 17px; font-weight: 600; }

.field { margin: 0.5rem 0; font-size: 14px; }
.field .key { font-weight: 600; color: var(--text); }
.kw { display: flex; flex-wrap: wrap; gap: 6px; margin: 0.5rem 0; }
.kw span { font-size: 11px; padding: 2px 9px; border-radius: 6px;
  background: var(--surface); color: var(--muted); border: 1px solid var(--border); }

.interp { margin: 0.5rem 0; font-size: 14px; }
.interp .i-title { font-weight: 600; color: var(--teal); }
.interp .i-title::before { content: ""; display: inline-block; width: 6px; height: 6px;
  border-radius: 50%; background: var(--teal); margin-right: 6px; vertical-align: middle; }
.interp .i-body { color: var(--text); margin: 0.2rem 0 0.6rem; }

/* 折叠卡片 */
details.collapse { margin: 0.75rem 0; border: 1px solid var(--border); border-radius: 8px; }
details.collapse summary { cursor: pointer; padding: 0.55rem 0.8rem; font-size: 13px;
  font-weight: 600; color: var(--teal); background: var(--surface); border-radius: 8px;
  list-style: none; }
details.collapse summary::before { content: "▸"; margin-right: 6px; color: var(--muted); }
details.collapse[open] summary::before { content: "▾"; }
details.collapse[open] summary { border-bottom: 1px solid var(--border); border-radius: 8px 8px 0 0; }
details.collapse .collapse-body { padding: 0.8rem; }

/* 结构化架构图（mermaid）：在线由 mermaid.js 渲染 */
.diagram { margin: 1rem 0; }
.diagram .d-title { font-size: 13px; font-weight: 600; margin: 1rem 0 0.5rem; color: var(--teal); }
.mermaid-box { background: var(--surface); border-radius: 8px; padding: 1rem; overflow-x: auto; }
.mermaid-box svg { max-width: 100%; height: auto; }

.action-box { background: var(--amber-bg); color: var(--amber); border-radius: 8px;
  padding: 0.6rem 0.9rem; margin-top: 0.8rem; font-size: 13px; }
.degraded-note { background: var(--red-bg); color: var(--red); border-radius: 8px;
  padding: 0.6rem 0.9rem; margin: 0.8rem 0 1.5rem; font-size: 13px; }

/* 目录（已改为左侧侧边栏，见 .sidebar） */

/* 深色模式 */
@media (prefers-color-scheme: dark) {
  :root { --bg: #1a1a1a; --surface: #242424; --text: #e6e6e6; --muted: #9a9a9a;
    --border: #3a3a3a; --accent: #85B7EB; --accent-bg: #0C447C; --teal: #5DCAA5;
    --teal-bg: #085041; --amber: #FAC775; --amber-bg: #633806; --red: #F09595; --red-bg: #791F1F; }
  .tldr { color: #B5D4F4; }
}
"""


def _clean_interpretation(interpretation: str) -> str:
    """清洗 LLM 误输出的 interpretation 格式。

    实测 LLM 偶发把 interpretation 输出成 Python dict 字面量，key 有两种写法：
    1. {'【背景与趋势】': '...', '【解决什么问题】': '...'}
    2. {'**背景与趋势** ': '...', '**解决什么问题** ': '...'}
    这里统一还原成正常的「【小标题】正文」纯文本段落。
    """
    if not interpretation:
        return ""
    text = interpretation.strip()
    # 只处理 dict 字面量：以 { 开头、} 结尾，内部含 'key': 'value' 结构
    if not (text.startswith("{") and text.endswith("}")):
        return interpretation
    # 两种 key 写法：'【标题】': '正文' 或 '**标题** ': '正文'
    parts = re.findall(
        r"(?:【([^】]+)】|\*\*(.+?)\*\*)\s*['\"]?\s*:\s*['\"]([^'\"]+)['\"]",
        text, re.DOTALL,
    )
    if not parts:
        return interpretation
    out = []
    for m in parts:
        title = (m[0] or m[1]).strip()
        body = m[2].strip()
        if title and body:
            out.append(f"【{title}】{body}")
    return "\n".join(out) if out else interpretation


def _interp_blocks(interpretation: str) -> list[tuple[str, str]]:
    """把 interpretation 按【小标题】拆成 (标题, 正文) 段；无小标题则整体作为一段。"""
    interpretation = _clean_interpretation(interpretation)
    if not interpretation:
        return []
    # 匹配 "【解决什么问题】xxx" 形式，允许正文跨到下一个标题前
    parts = re.split(r"【([^】]+)】", interpretation)
    blocks: list[tuple[str, str]] = []
    # parts[0] 是首个标题前的引导文字（可能为空）
    if parts[0].strip():
        blocks.append(("", parts[0].strip()))
    for i in range(1, len(parts), 2):
        title = parts[i].strip()
        body = parts[i + 1].strip() if i + 1 < len(parts) else ""
        if body:
            blocks.append((title, body))
    return blocks


def _html_escape(text: str) -> str:
    return html.escape(text, quote=False)


def _kind_label(kind: str) -> str:
    return {
        "new_repo": "新仓库", "new_release": "新发布", "readme_update": "README 更新",
        "star_spike": "Star 激增", "trending": "趋势",
    }.get(kind, kind)


def _urgency_tag(urgency: str) -> str:
    """跟进优先级 → 彩色标签（hover 显示含义）。"""
    cls = {"高": "tag-h", "中": "tag-m", "低": "tag-l"}.get(urgency, "tag-m")
    meaning = {"高": "近期技术浪潮核心", "中": "值得关注", "低": "边缘/小众"}.get(urgency, "")
    tip = f' title="跟进优先级：{meaning}"' if meaning else ""
    return f'<span class="tag tag-urg {cls}"{tip}>{_html_escape(urgency)}</span>'


def render_daily_html(day: date, analyses: list[Analysis], failures: list[str],
                      llm_errors: list[str] | None = None) -> str:
    """渲染 HTML 卡片版日报（纯 HTML/CSS 架构图，无 mermaid 依赖，离线可用）。"""
    body = [a for a in analyses if not a.degraded]
    degraded = [a for a in analyses if a.degraded]

    groups: dict[str, list[Analysis]] = {}
    for a in body:
        cat = _normalize_category(a.category)
        groups.setdefault(cat, []).append(a)

    parts: list[str] = [
        "<!DOCTYPE html>",
        '<html lang="zh-CN">',
        "<head>",
        '<meta charset="UTF-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
        f"<title>开源技术雷达日报 {day.isoformat()}</title>",
        '<script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>',
        f"<style>{_HTML_CSS}</style>",
        "</head>",
        "<body>",
        '<div class="layout">',
    ]

    # 左侧项目级目录侧边栏
    if body:
        parts.append(_render_sidebar(body))

    parts.append('<main class="main">')
    parts.append(f'<h1>开源技术雷达日报 <span style="font-weight:400;color:var(--muted)">{day.isoformat()}</span></h1>')
    parts.append('<p class="subtitle">每条动态附带「一句话结论 + 技术解读 + 架构图 + 建议动作」；卡片头「高/中/低」为跟进优先级（高=近期技术浪潮核心，中=值得关注，低=边缘/小众）</p>')

    if not analyses:
        parts.append('<p>今日无值得关注的新动态。</p>')

    # 总览（方案 A：分类 + 项目列表）
    if body:
        parts.append(_render_overview(body))

    for category in sorted(groups, key=_category_sort_key):
        anchor = f"cat-{_category_anchor(category)}"
        parts.append(f'<h2 class="section-title" id="{anchor}">{_html_escape(category)}</h2>')
        for a in groups[category]:
            parts.append(_render_html_item(a))

    if degraded:
        parts.append('<h2 class="section-title">降级条目</h2>')
        parts.append('<div class="degraded-note">以下条目因 LLM 分析失败，仅保留原始信息，未做技术解读。</div>')
        for a in degraded:
            parts.append(_render_html_item(a))

    if llm_errors:
        parts.append('<h2 class="section-title">分析降级说明</h2>')
        parts.append('<div class="card"><ul>' + "".join(
            f"<li>{_html_escape(e)}</li>" for e in llm_errors) + "</ul></div>")

    if failures:
        parts.append('<h2 class="section-title">采集异常</h2>')
        parts.append('<div class="card"><ul>' + "".join(
            f"<li>{_html_escape(f)}</li>" for f in failures) + "</ul></div>")

    parts.append("</main>")
    parts.append("</div>")
    parts.append("<script>")
    parts.append("mermaid.initialize({ startOnLoad: true, theme: 'default', flowchart: { curve: 'basis' } });")
    # 侧边栏滚动高亮当前项目
    parts.append(
        "window.addEventListener('scroll', function(){"
        "var links=document.querySelectorAll('.sidebar a'),cur=null;"
        "links.forEach(function(l){var id=l.getAttribute('href').slice(1);"
        "var el=document.getElementById(id);if(el&&el.getBoundingClientRect().top<120)cur=l;});"
        "links.forEach(function(l){l.classList.remove('active');});"
        "if(cur)cur.classList.add('active');"
        "});"
    )
    parts.append("</script>")
    parts.append("</body>")
    parts.append("</html>")
    return "\n".join(parts)


_CATEGORY_COLORS = {
    "AI基础设施": "#378ADD", "大模型": "#534AB7", "数据库": "#1D9E75",
    "DevOps": "#D85A30", "前端": "#D4537E", "安全": "#E24B4A", "其他": "#888780",
    "未分类": "#888780",
}


def _category_anchor(category: str) -> str:
    """把分类名转成 URL 安全的锚点 id（中文直接用，浏览器支持）。"""
    return category or "other"


def _repo_anchor(repo: str) -> str:
    """把仓库名转成卡片锚点 id（与 _render_html_item 保持一致）。"""
    return "card-" + re.sub(r"[^\w.-]", "-", repo)


def _render_sidebar(body: list[Analysis]) -> str:
    """渲染左侧项目级目录侧边栏：按分类分组列出每个项目名，点击跳转到对应卡片。"""
    if not body:
        return ""
    groups: dict[str, list[Analysis]] = {}
    for a in body:
        cat = _normalize_category(a.category)
        groups.setdefault(cat, []).append(a)
    cats = sorted(groups, key=_category_sort_key)

    parts = ['<aside class="sidebar"><div class="sidebar-title">目录</div>']
    for cat in cats:
        items = sorted(groups[cat], key=lambda a: -a.event.stars)
        parts.append(f'<div class="sb-cat">{_html_escape(cat)}</div>')
        for a in items:
            short = a.event.repo.split("/")[-1]
            star = a.event.stars
            star_txt = f"{star / 1000:.0f}k" if star >= 1000 else str(star)
            parts.append(
                f'<a href="#{_repo_anchor(a.event.repo)}">{_html_escape(short)}'
                f'<span class="sb-star">{star_txt}</span></a>'
            )
    parts.append("</aside>")
    return "".join(parts)


def _render_overview(body: list[Analysis]) -> str:
    """渲染首页「今日技术雷达」总览：按分类分组列出项目名（可点击跳转），star 降序。"""
    if not body:
        return ""
    groups: dict[str, list[Analysis]] = {}
    for a in body:
        cat = _normalize_category(a.category)
        groups.setdefault(cat, []).append(a)
    cats = sorted(groups, key=_category_sort_key)

    parts = ['<div class="overview"><div class="overview-title">今日技术雷达</div>',
             f'<div class="overview-sub">共 {len(body)} 条动态 · 按分类与热度展示，点击项目名跳转</div>',
             '<div class="cat-grid">']
    for cat in cats:
        items = sorted(groups[cat], key=lambda a: -a.event.stars)
        color = _CATEGORY_COLORS.get(cat, "#888780")
        parts.append(f'<div class="cat-card"><div class="cat-head">'
                     f'<span class="cat-dot" style="background:{color}"></span>'
                     f'<span class="cat-title">{_html_escape(cat)}</span>'
                     f'<span class="cat-count">{len(items)} 项</span></div>')
        parts.append('<ul class="cat-list">')
        for a in items:
            anchor = _repo_anchor(a.event.repo)
            parts.append(
                f'<li><span class="cat-repo"><a href="#{anchor}">{_html_escape(a.event.repo)}</a></span>'
                f'<span class="cat-star">{a.event.stars:,}★</span></li>'
            )
        parts.append("</ul></div>")
    parts.append("</div></div>")
    return "".join(parts)


def _render_html_item(a: Analysis) -> str:
    """渲染单条动态为 HTML 卡片（含 TL;DR、指标、关键词、折叠解读、结构化架构图）。"""
    url = _html_escape(a.event.url)
    name = _html_escape(a.event.repo)
    title = _html_escape(a.event.title)
    anchor = _repo_anchor(a.event.repo)
    pieces: list[str] = [f'<div class="card" id="{anchor}">']

    # 卡片头：仓库名 + 类型标签 + 分类标签 + 紧迫度
    pieces.append('<div class="card-head">')
    pieces.append(f'<span class="repo-name"><a href="{url}" target="_blank" rel="noopener">{name}</a></span>')
    pieces.append(f'<span class="tag">{_html_escape(_kind_label(a.event.kind))}</span>')
    pieces.append(f'<span class="tag">{_html_escape(a.category)}</span>')
    if a.action_urgency:
        pieces.append(_urgency_tag(a.action_urgency))
    pieces.append("</div>")

    # 一句话结论（TL;DR）
    if a.tldr:
        pieces.append(f'<div class="tldr"><b>一句话结论：</b>{_html_escape(_redact(a.tldr))}</div>')

    # 指标卡片
    pieces.append('<div class="metrics">')
    pieces.append(f'<div class="metric"><div class="label">Stars</div><div class="value">{a.event.stars}</div></div>')
    if a.language and a.language != "未知":
        pieces.append(f'<div class="metric"><div class="label">语言</div><div class="value" style="font-size:14px">{_html_escape(a.language)}</div></div>')
    if a.license and a.license != "未知":
        pieces.append(f'<div class="metric"><div class="label">许可证</div><div class="value" style="font-size:14px">{_html_escape(a.license)}</div></div>')
    if title and title != name:
        pieces.append(f'<div class="metric" style="grid-column:1/-1"><div class="label">动态</div><div class="value" style="font-size:13px">{title}</div></div>')
    pieces.append("</div>")

    # 定位
    if a.summary:
        pieces.append(f'<div class="field"><span class="key">定位：</span>{_html_escape(_redact(a.summary))}</div>')

    # 关键词标签
    if a.keywords:
        pieces.append('<div class="kw">' + "".join(
            f"<span>{_html_escape(k)}</span>" for k in a.keywords) + "</div>")

    # 折叠：技术解读 + 架构图
    collapse_parts: list[str] = []
    if a.interpretation:
        blocks = _interp_blocks(a.interpretation)
        if blocks:
            collapse_parts.append('<div class="interp">')
            for title_txt, body_txt in blocks:
                if title_txt:
                    collapse_parts.append(f'<div class="i-title">{_html_escape(title_txt)}</div>')
                collapse_parts.append(f'<div class="i-body">{_html_escape(_redact(body_txt))}</div>')
            collapse_parts.append("</div>")

    if a.diagram:
        collapse_parts.append('<div class="diagram"><div class="d-title">技术架构 / 数据流</div>')
        collapse_parts.append('<div class="mermaid-box"><pre class="mermaid">')
        collapse_parts.append(_html_escape(a.diagram.strip()))
        collapse_parts.append("</pre></div></div>")

    if collapse_parts:
        pieces.append('<details class="collapse" open>')
        pieces.append("<summary>技术解读 + 架构图</summary>")
        pieces.append('<div class="collapse-body">' + "".join(collapse_parts) + "</div>")
        pieces.append("</details>")

    # 亮点
    if a.highlights:
        pieces.append(f'<div class="field"><span class="key">亮点：</span>{_html_escape(_redact(a.highlights))}</div>')

    # 关联竞品
    if a.related:
        pieces.append('<div class="field"><span class="key">关联/竞品：</span>' +
                      "、".join(_html_escape(r) for r in a.related) + "</div>")

    # 建议动作
    if a.recommendation:
        pieces.append(f'<div class="action-box"><strong>建议动作：</strong>{_html_escape(_redact(a.recommendation))}</div>')

    pieces.append("</div>")
    return "\n".join(pieces)


def write_html_report(content: str, reports_dir: Path, day: date, suffix: str = "") -> Path:
    """写 HTML 日报到 reports/<YYYY-MM>/<YYYY-MM-DD>[suffix].html，按年月归档。"""
    month_dir = reports_dir / day.strftime("%Y-%m")
    month_dir.mkdir(parents=True, exist_ok=True)
    path = month_dir / f"{day.isoformat()}{suffix}.html"
    path.write_text(content, encoding="utf-8")
    return path
