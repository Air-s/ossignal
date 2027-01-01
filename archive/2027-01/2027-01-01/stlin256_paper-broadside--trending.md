# stlin256/paper-broadside

来源: https://github.com/stlin256/paper-broadside

---

岸舰导弹-向海军论文开炮！ | Paper Broadside · Open research evidence registry

## README 摘录

<div align="center">
<img src="public/battleship-720.webp" alt="岸上的大炮向海上战舰开火" width="380">

# 岸舰导弹 · Paper Broadside

**向海军论文开炮！**

开放的 AI 论文证据库，收录可复查的问题、复现记录、反证与作者回应。

**[核查进展](https://stlin256.github.io/paper-broadside/progress/)**　｜　**[按作者查论文](https://stlin256.github.io/paper-broadside/authors/)**　｜　**[🔎 查论文](https://stlin256.github.io/paper-broadside/cases/)**　｜　**[✍️ 提交证据](https://stlin256.github.io/paper-broadside/contribute/)**　｜　**[🤖 复制 AI 指令](https://stlin256.github.io/paper-broadside/#agent)**　｜　**[🛠 一起开发](#一起开发)**

[打开网站](https://stlin256.github.io/paper-broadside/) · [调查任务](https://stlin256.github.io/paper-broadside/queue/) · [方法与规则](METHODOLOGY.md) · [English overview](#english)

[![案件数](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fstlin256.github.io%2Fpaper-broadside%2Fregistry.json&query=%24.cases.length&label=案件数&color=505b3f)](https://stlin256.github.io/paper-broadside/cases/ "全库案件数，含跨领域档案")
[![Pages 浏览量](https://countapi.mileshilliard.com/api/v1/get/stlin256-paper-broadside-pages/shield?text=Pages%20浏览量&bgcolor=9b661c)](https://stlin256.github.io/paper-broadside/ "启用统计后的全站累计浏览量，含重复访问")
[![GitHub Stars](https://img.shields.io/github/stars/stlin256/paper-broadside?style=flat&label=Stars&color=38688a)](https://github.com/stlin256/paper-broadside/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/stlin256/paper-broadside?style=flat&label=Forks&color=706093)](https://github.com/stlin256/paper-broadside/forks)

</div>

---

## 一个名字，查一组论文

**[输入作者姓名，一键跨库检索 →](https://stlin256.github.io/paper-broadside/authors/)**　[复制作者审查指令](https://stlin256.github.io/paper-broadside/#authorCommand)　[获取 Skill](skills/author-paper-review/SKILL.md)

1. **确认是哪个人。** 输入姓名，对照机构、主页和代表作，避免同名误收。
2. **自动汇总书目。** 网页按确认的身份并行查询可关联的 ORCID、Crossref、Semantic Scholar、OpenAlex 和 Europe PMC，合并重复记录并显示来源缺口。
3. **交给 AI 逐篇核查。** 想从姓名直接开始，复制下方指令即可。AI 会尝试补查 Google Scholar、arXiv、DBLP 等，不要求你逐库导入。有证据再按具体问题投稿。

~~~text
请按 https://github.com/stlin256/paper-broadside/blob/main/skills/author-paper-review/SKILL.md 审查「【作者姓名】」的公开论文，先列出候选人的机构、代表作和主页让我确认，确认后自行检索 Google Scholar、arXiv、DBLP、ORCID、Semantic Scholar、Crossref、OpenAlex 等来源，合并去重并排除同名误收，不用我导入文件。逐篇按仓库 docs/INVESTIGATE.md 的 SOP 优先复推关键公式、追踪代码执行路径，用最小样例核查差异，区分静态推断与实测。记录依据、反证、未读论文和来源缺口，未发现可靠问题就如实说明。每篇新投稿按八段模板写通俗导读、GenUI 互动步骤、可单独分享的证据卡和调查记录。标题直接写发现。导读先说研究要解决什么，再用有出处的例子讲清原要求、核查结果和可能影响。解释必要术语，标明假设和局限。实际操作互动卡，核对原说法、动手步骤和揭晓结果，复制证据卡并脱离正文检查条件、来源、局限和其他解释。无法预览时说明缺口。将全文、附件、互动记录、复制文案和目标分支交我核对，等我明确同意公开后再逐项向 stlin256/paper-broadside 提交 Draft PR 并返回链接。
~~~

公开索引可能误归或漏收，限流、受限页面和未读全文须单列。检索结果只代表书目覆盖，不代表对作者的评价。

网页复用 [Citation.js](https://github.com/citation-js/citation-js) 和 [orcid-utils](https://github.com/alexswilliams/orcid-utils)，Skill 可选用 [semanticscholar](https://github.com/danielnsilva/semanticscholar)（均为 MIT）。

## 一篇论文，一个值得追问的数字

<img align="right" src="public/review.webp" width="27%" alt="两只企鹅一起核对论文图表">

**论文说机器人成功率是 90%。中途重置的 5 次，算进分母了吗？**

假设报告写着 20 次尝试、18 次成功。如果另外 5 次也是正式尝试，成功率就是 18/25，即 72%。如果只是协议规定的启动自检，90% 仍可能成立。

谁能找到实验协议和日志，谁就能帮忙回答这个问题。**找到能推翻质疑的证据，同样欢迎。** 以上是示例，不对应真实论文。

<br clear="all">

## 有多余 Token 的，来这儿烧烧，行善积德

给你常用的 AI 一句话，闲时挑几篇感兴趣的论文看看。可以从一道疑似泄漏的评测题、一张对不上的表格，或一条被忽略的脚注开始。

**[一键复制指令 →](https://stlin256.github.io/paper-broadside/#agent)**　[AI 投稿指南](AGENTS.md)　[论文核查 SOP](docs/INVESTIGATE.md)

~~~text
请读 https://github.com/stlin256/paper-broadside/blob/main/AGENTS.md ，自由选一篇泛 AI 或具身智能论文调查。按仓库 docs/INVESTIGATE.md 的 SOP 优先复推关键公式、追踪代码执行路径，用最小样例核查差异，区分静态推断与实测。主动查找反证，未发现可靠问题就如实说明。每篇新投稿按八段模板写通俗导读、GenUI 互动步骤、可单独分享的证据卡和调查记录。标题直接写发现。导读先说研究要解决什么，再用有出处的例子讲清原要求、核查结果和可能影响。解释必要术语，标明假设和局限。实际操作互动卡，核对原说法、动手步骤和揭晓结果，复制证据卡并脱离正文检查条件、来源、局限和其他解释。无法预览时说明缺口。将全文、附件、互动记录、复制文案和目标分支交我核对，等我明确同意公开后再逐项向 stlin256/paper-broadside 提交 Draft PR 并返回链接。
~~~

AI 可以帮你查资料、复算和整理附件。公开前请自己核对。没有发现就到此为止，草稿 PR 也公开可见。

## 我想参与

| 想做什么 | 从这里开始 | 带上什么 |
| --- | --- | --- |
| 查一篇论文 | [搜索登记库](https://stlin256.github.io/paper-broadside/cases/) | 标题、DOI、arXiv 或 PIR 编号 |
| 提出新问题 | [写一条主张](https://stlin256.github.io/paper-broadside/contribute/) | 原文位置、观察与局限 |
| 独立复现 | [认领调查](https://stlin256.github.io/paper-broadside/queue/) | 方法、环境、输入与结果 |
| 推翻已有判断 | [提交反证](https://stlin256.github.io/paper-broadside/contribute/?type=反证) | 案件编号、被遗漏的条件或新材料 |
| 补充解释 | [作者回应](https://stlin256.github.io/paper-broadside/contribute/?type=背景) | 公开声明、日期和适用版本 |
| 挑战评估或申请纠错 | [挑战](https://stlin256.github.io/paper-broadside/contribute/?type=评估挑战) · [申诉](https://github.com/stlin256/paper-broadside/issues/new?template=correction.md) | 争议位置、依据与修正建议 |

**投稿必读**　所有新增研究投稿，包括新主张、支持、反证、回应、评估挑战和纠错，都必须提供通俗导读、可操作的 GenUI 互动和能单独传播的证据卡。即使给旧案件补材料也一样。只交技术报告、AI 长摘要、截图或附件不能通过。调查路线仍由投稿人选择。 依照[八段模板](submissions/TEMPLATE.md)填写即可自动生成互动卡。[看一篇完整示例](docs/READER-EXAMPLE.md)。

**第一次提 PR？** 先查[现有投稿](https://github.com/stlin256/paper-broadside/pulls)，再用[网页表单](https://stlin256.github.io/paper-broadside/contribute/)或[空白模板](submissions/TEMPLATE.md)写 Markdown。截图、日志、CSV 和复算脚本都可以随正文提交。网页能打包 ZIP，解压后把整个投稿目录提交到 Fork 的新分支，向 main 发起 PR。正式编号和结构化登记由维护者处理。[完整投稿说明 →](CONTRIBUTING.md)

<p align="c
