# KKKKhazix/khazix-skills

来源: https://github.com/KKKKhazix/khazix-skills

---

数字生命卡兹克开源的 AI Skills 合集 | agent-cast（多模型协作）、leader、storage-analyzer、aihot、neat-freak、hv-analysis、khazix-writer — Claude Code, Codex & 40+ agents

## README 摘录

<div align="center">

**中文** · [English](./README.en.md)

# 🧰 Khazix Skills

#### 我自己每天在用的一些 AI Skill，都开源在这里

[![License](https://img.shields.io/badge/License-MIT-3B82F6?style=for-the-badge)](./LICENSE)
[![Skills](https://img.shields.io/badge/Skills-7-10B981?style=for-the-badge)](#-skills)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-8B5CF6?style=for-the-badge)](https://agentskills.io)

![Claude Code](https://img.shields.io/badge/Claude_Code-Skill-D97706?style=flat-square&logo=anthropic&logoColor=white)
![Codex](https://img.shields.io/badge/Codex-Skill-10B981?style=flat-square&logo=openai&logoColor=white)
![40+ Agents](https://img.shields.io/badge/40%2B_Agents-Compatible-3B82F6?style=flat-square)

</div>

都是在自己项目里跑通了一段时间，确实省事，才搬出来开源的。没什么花活，就是几个挺实用的东西。

这里的每个 Skill 都是 Agent 能直接加载的结构化指令集，遵循 [Agent Skills](https://agentskills.io) 开放标准。Claude Code、Codex、Qoder、Kimi Code、iFlow、CodeBuddy、Cursor 等 40+ 支持该标准的 Agent 都能装。

---

## 📋 目录

| 名字 | 一句话 | 讲解 |
|---|---|---|
| 🎭 [**agent-cast（多模型协作）**](#-agent-cast多模型协作) | 让你正在用的 AI 助手，随时叫电脑上装的其他 AI 过来一起出方案、看方案、干活、审改动 | [详细说明](./agent-cast/README.md) |
| 🧭 [**leader（领导）**](#-leader领导) | 帮你把一句模糊的想法定义成一个清晰的**目标**，让 AI 拿着自己跑几个小时到完成 | — |
| 💽 [**storage-analyzer（清理垃圾）**](#-storage-analyzer清理垃圾) | 一句话扫描 Mac / Windows / Linux 整机磁盘，三色分级给清理决策，网页上一键移废纸篓 | [公众号文章](https://mp.weixin.qq.com/s/NyOMIlOD986OC4SI9vmxlA) |
| 🔥 [**aihot（AI HOT 资讯查询）**](#-aihotai-hot-资讯查询) | 让 Agent 用一句话拿到 aihot.news 每天的 AI HOT 日报和全部 AI 动态，无需 API Key | [aihot.news](https://aihot.news) |
| 🧹 [**neat-freak（洁癖）**](#-neat-freak洁癖) | 干完活跑一下 `/neat`，自动对齐项目文档、CLAUDE.md、Agent 记忆，并审计规则有没有被执行 | [公众号文章](https://mp.weixin.qq.com/s/tg1wd-iN2gWHWhXdY0faeg) |
| 🔭 [**hv-analysis（横纵分析法）**](#-hv-analysis横纵分析法) | 想搞懂一个产品/公司/概念是怎么回事，丢给它，给你一份万字 PDF 研究报告 | [公众号文章](https://mp.weixin.qq.com/s/Y_uRMYBmdLWUPnz_ac7jWA) |
| ✍️ [**khazix-writer（卡兹克写作）**](#-khazix-writer卡兹克写作) | 装上之后，Agent 用我的口吻和节奏写公众号长文 | [公众号文章](https://mp.weixin.qq.com/s/AtxGrii_K-nzkwUM9SNhEg) |

---

## 📦 安装方式

在 Claude Code、Codex 等支持 Agent Skills 的工具里，直接说：

```
帮我安装这个 skill：https://github.com/KKKKhazix/khazix-skills/tree/main/<skill-name>
```

把 `<skill-name>` 换成你想装的那个，比如 `agent-cast`、`leader`、`neat-freak`。Agent 会自己 clone 到对应目录，不用你操心路径。

装的时候把整个 Skill 文件夹一起放进去，别只复制单个 `SKILL.md`——里面还带着配套脚本和参考资料，光看文字干不了活。另外，扫硬盘、联网调研、生成文件这些能力都需要 Agent 有读写文件和上网权限，纯网页聊天框用不了；具体用哪个模型或搜索工具都行，不挑厂商。

手动安装就把整个目录放进 Agent 读取的 skills 目录：

| 工具 | 所有项目可用 | 只在某个项目里用 |
|---|---|---|
| Claude Code | `~/.claude/skills/<skill-name>/` | `.claude/skills/<skill-name>/` |
| Codex、Gemini CLI、GitHub Copilot 等 | `~/.agents/skills/<skill-name>/` | `.agents/skills/<skill-name>/` |

也可以把全部七个 Skill 当成一个插件装，以后跟着版本更新。Claude Code 里输入：

```text
/plugin marketplace add KKKKhazix/khazix-skills
/plugin install khazix-skills@khazix-skills
```

更新：在 `/plugin` 的 Installed 里选 khazix-skills 点 Update now，或在终端运行 `claude plugin update khazix-skills@khazix-skills`。第三方插件目录默认不自动更新，想省心就在 `/plugin` 的 Marketplaces 里选 khazix-skills，打开 Enable auto-update。

Codex 在终端运行：

```bash
codex plugin marketplace add KKKKhazix/khazix-skills
codex plugin add khazix-skills@khazix-skills
```

更新：`codex plugin marketplace upgrade khazix-skills`。

插件装出来的 Skill 会带 `khazix-skills:` 前缀（比如 `khazix-skills:leader`）。插件和手动复制选一种就行，别两边都装，免得列表里出现两份一样的。

想直接下压缩包或看历史版本，去 [Releases](https://github.com/KKKKhazix/khazix-skills/releases)。有些第三方市场同步慢，或者会漏掉里面的脚本和资料，完整版都以这个仓库和 Release 为准。

顺带说一句，以前老教程里提过的 `skill-manage`／自演进管理器三件套不在这里分发，现在维护的就是下面这七个。

---

## ✨ Skills

<a id="-skills"></a>

<table>
<tr><td>

### 🎭 agent-cast（多模型协作）

> *"别让一个模型自己写、自己审、自己拍板。需要时叫另一个模型过来配合，最终决定权还在你正在用的主助手手里。"*

让你正在用的 AI 编程助手，随时调用电脑上装的其他 AI 工具过来配合：一起独立出方案、帮忙挑毛病、接一块活在独立目录里写，或者改完代码审一遍。你只管开口，找谁、怎么交代、回来怎么核实，主助手自己会办妥。

**平时怎么用**

- “这个方案也让 Gemini 独立出一份”：各出各的思路，主助手核对完合出一份给你
- “让 GPT 看看我的方案”：帮忙查查漏洞和风险，说说换它会怎么做
- “这块交给 Codex 来做”：给它一个干净的独立副本干活，不碰当前文件，验收没问题再合进来
- “让 GPT 审一下刚才的改动”：自动带上未提交改动和新建文件，按轻重列出问题，主助手回代码核实后再处理
- “问问 Gemini 怎么看”：卡壳或拿不准时听听另一个模型的意见；点两个模型就会并行独立看、互不干扰

**开箱即用，随时扩展**

- 只需 Python 3.9+，零外部依赖。首次自动扫描本机已安装的命令行工具，用到谁直接叫就行，无需提前折腾。
- 内置 15 个工具的自动识别：Codex、Claude Code、Antigravity、智谱 ZCode、OpenClaw，以及通过 ACP 协议接入的 Gemini CLI、Grok Build（原 Cursor）、OpenCode、Hermes Agent、pi、DeepSeek Harness、CodeBuddy、Qwen Code、Kimi Code、MiniMax Code。
- 默认设置随时能调（换模型、改思考深度、换优先顺序），也支持自定义自己的场景，或者把你自己的 Agent 接进来做二次开发。

**几点说明**

- macOS / Linux / Windows 都能用（需要 Python 3.9+）：15 个工具都在 macOS 上实机跑通过，Windows 和 Linux 已做跨平台适配并过了三端测试；注意要叫来配合的工具必须先装好命令行版并登录，光有网页版不行。
- 只读场景靠提示约束加事后比对目录，不是系统级的硬隔离，**别拿它去审来历不明的外部代码或陌生仓库**。
- 配置存在 `~/.config/agent-cast/`，多个助手共用一份，里面不存任何密钥。

→ [SKILL.md](./agent-cast/SKILL.md) · [详细说明](./agent-cast/README.md) · [自定义与二次开发](./agent-cast/references/extend.md)

</td></tr>
</table>

<table>
<tr><td>

### 🧭 leader（领导）

> *"你说让测试变绿，最省力的办法不是修代码，是把测试删了。"*

**它只解决一件事：帮你定义目标。**

把你脑子里那句模模糊糊、自己都还没想清楚的需求，变成一份目标任务书——粘进目标模式（Claude Code 和 Codex 都是 `/goal`）就能让 AI 独立跑几个小时到完成。你全程只做一次复制粘贴。

**为什么是「目标」**

人和 AI 的协作单位一直在变大：过去是一轮对话，后来是一个任务，2026 年的今天是一个目标——你给它一个目标，它自己拆任务、自己调工具、自己验证、失败自己重试，跑一整夜，你只管验收。

但当 AI 真能
