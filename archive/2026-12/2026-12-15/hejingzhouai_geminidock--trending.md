# hejingzhouai/geminidock

来源: https://github.com/hejingzhouai/geminidock

---

GeminiDock：把 macOS 本机 Gemini.app（任务模式）变成纯后台、零弹窗的 CLI 与 MCP 子代理，供 Antigravity / Codex / Claude Code / Cursor 直接调用 | Turn macOS Gemini.app into a zero-popup background subagent via MCP & CLI

## README 摘录

**简体中文** | [English](README.en.md)

# GeminiDock

[![macOS CI](https://github.com/hejingzhouai/geminidock/actions/workflows/ci.yml/badge.svg)](https://github.com/hejingzhouai/geminidock/actions/workflows/ci.yml)
[![Platform: macOS 15+ Apple Silicon](https://img.shields.io/badge/macOS-15%2B%20(Apple%20Silicon)-000000?logo=apple&logoColor=white)](docs/setup.md)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B%20(零第三方依赖)-3776AB?logo=python&logoColor=white)](docs/setup.md)
[![Swift AX Helper](https://img.shields.io/badge/Swift-原生%20AX%20API-F05138?logo=swift&logoColor=white)](docs/reference.md)
[![MCP Ready](https://img.shields.io/badge/MCP-Stdio%20Server-10B981)](docs/agents.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

把 macOS 本机原生 **`/Applications/Gemini.app`（任务 / Task 模式）** 封装成纯后台、零弹窗的命令行工具与标准 MCP 子代理服务——让你的 **Antigravity**、**Codex（CLI 与 ChatGPT 桌面端）**、**Claude Code**、**Cursor** 或 **OpenClaw** 可以直接在后台把编码、写测试、文档与仓内调研等独立任务派给 Gemini App 执行，自动回收 `result.md` 并在同一对话内追问，全程不抢前台、不盖窗口、不动鼠标键盘。

> [!IMPORTANT]
> **平台限制**：本项目强依赖 Google 官方 macOS 原生客户端 `/Applications/Gemini.app`，因此**仅支持 Apple Silicon（M1–M4+ `arm64`）与 macOS 15 (Sequoia)+**，不支持 Intel x86 Mac，暂不支持 Windows（Windows 用户可考虑基于 Gemini 网页端的同类方案，如 [GemLatch](https://github.com/DicSeek/gemlatch)）。

---

## 工作原理与风控说明

很多人第一次看到这类工具会担心是不是反向代理或抓包转发。**都不是**：

- **零反代、零抓包、零注入**：GeminiDock 不劫持网络流量、不提取 Cookie/Token、不转发第三方 API 请求，也不绕过任何官方限流。
- **纯本机官方客户端自动化**：底层通过 macOS 官方辅助功能 API（`AXUIElement`）在本机已登录的 `/Applications/Gemini.app` 后台会话槽位中投递任务提示词，任务全程由 Gemini App 自己读写你授权过的本地目录并把结果写入 `<项目>/.gemini-task/<id>/result.md`。
- **风控与合规建议**：
  - 请把订阅额度当作正常使用上限，**不要通过多开账号绕过限流或进行异常高频刷量**；
  - 仅适用于已开通桌面端「任务（Task）模式」的合规个人账号（具体以本机 Gemini.app 界面中是否出现任务模式开关为准，目前主要在 Ultra 等高档位订阅可用）；
  - **免责声明**：本工具仅作为本地操作辅助，无法对第三方服务商未来的政策、额度或风控规则变化作出担保，请结合自身账号情况理性使用。

---

## 模型能力边界与推荐分工

Gemini.app 的任务（Task）模式目前**不支持单独调节思考强度（effort）**，且受系统提示词与沙箱工具链差异影响，在大型复杂工程上的表现弱于 Antigravity / Codex / Claude Code 主力环境。用对分工体验很好，用错定位会很折磨：

| 适合派给 GeminiDock（分担主力额度） | 建议留在主力 Agent（Antigravity / Codex / Claude Code） |
| :--- | :--- |
| 单文件或明确指定几处文件的局部修改、逻辑补充、Bug 修复 | 跨多文件大型重构、新建完整模块、复杂架构设计 |
| 补齐单元测试、类型标注、注释与项目文档 | 需要高思考强度（High / XHigh effort）的复杂排障 |
| 仓内代码阅读、日志梳理、结构分析 | 宿主机联网与鉴权命令（`npm install` / `git push` / `gh` / `ssh`） |
| 联网查资料、读公开网页（内置 `google:search` / `google:browse`） | 需要强上下文连续性与精细人工审批的主线开发 |

---

## 核心特性

- **真后台、零弹窗、零打断**：通过原生 Swift 辅助功能助手（`AXUIElement`）配合预建的 **复用会话池（`conv_pool.json`）** 驱动 Gemini App——绝不抬升窗口（无 `AXRaise` / `activate`）、不弹 `ConnectedFolderNSMenu`、不动鼠标键盘、不改系统剪贴板。
- **四重防串话护栏**：
  1. `dispatch.lock` 下原子租用 `conv_id` 并绑定存活进程 PID，异常退出自动回收。
  2. 实时检查侧边栏「进行中 / 需要注意」状态与正文 `stop_button`，绝不打断在跑任务或借用用户私聊。
  3. 完整规范路径消歧，区分同名目录（如 `~/work` 与 `~/Projects/work`）。
  4. 独立 `.gemini-task/<task_id>/` 交接目录 + 强制新任务隔离声明。
- **多账号隔离支持**：自动读取 `~/Library/Application Support/com.google.GeminiMacOS/account_config` 中当前激活的账号别名（`user1` / `user2` / `user3`），严格只读当前账号已连接目录，不串读其他账号书签；也支持 `GEMINI_APP_RUN_USER_ALIAS` 显式覆盖。
- **多件并发与长任务自愈**：仅 UI 投递瞬间串行持锁，发完即刻释放并在服务端并发运行；自动点击标准工具确认卡（`要运行吗` / `Do you want to run`）；对话提前停止无 `DONE` 时自动续跑；响应明显变慢时自动重启恢复。
- **开箱即用的 macOS 兼容**：
  - 原生兼容 **macOS 系统自带 `/usr/bin/python3`（3.9+）** 与 Homebrew Python 3.10–3.15，**零第三方 Python 依赖**。
  - 本机 `swiftc` 原子编译 `gemini-ax-helper`，彻底规避下载包 Gatekeeper 拦截。
  - 同时兼容 **简体中文** 与 **英文** 界面语言的 Gemini App。
  - 内置配置脚本（`scripts/setup-agent.sh`）与环境自检脚本（`scripts/doctor.sh`）。

---

## 环境前提

| 条件 | 说明 |
| :--- | :--- |
| **硬件** | **Apple Silicon Mac（M1–M4+ `arm64`）**，不支持 Intel x86 Mac |
| **系统** | **macOS 15 (Sequoia) 及以上**（对齐官方 `/Applications/Gemini.app` 最低系统要求） |
| **Gemini 桌面版** | 已安装并登录 `/Applications/Gemini.app`，且账号已开通 **任务（Task）模式** |
| **Python** | macOS 自带 `/usr/bin/python3`（3.9+）或 Homebrew Python 3，无需安装任何 pip 包 |
| **Xcode CLI Tools** | 强烈建议安装（`xcode-select --install`），本机编译可彻底避免 Gatekeeper 拦截 |
| **Node.js 18+** | 可选，仅在需要配置本地 `desktop-commander` HTTP MCP 网关（`setup-mcp.sh`）时需要 |
| **uv** | 可选，仅在需要配置 Google Colab GPU 算力扩展（`setup-colab.sh`）时需要 |

---

## 四步快速上手

### 第 1 步：下载并安装核心程序

```bash
git clone https://github.com/hejingzhouai/geminidock.git
cd geminidock
bash install.sh --add-path
```

> [!TIP]
> `install.sh` 会把核心文件安装到 `~/.local/share/geminidock`，使用本机 `swiftc` 全新编译 `gemini-ax-helper`（天然无 `com.apple.quarantine` 隔离标记），并创建 `~/.local/bin/geminidock` 与 `~/.local/bin/gemini-app-run` 两条命令软链（完全等价）。

### 第 2 步：一键接入你的宿主 Agent

一条命令完成 MCP 配置、Skill 安装与规则写入（修改已有配置文件前自动生成 `.bak` 备份，支持重复幂等执行）：

```bash
# 自动检测并一次性接入本机所有已安装宿主（Antigravity / Codex / Claude Code / Cursor）：
bash scripts/setup-agent.sh --agent all

# 或按需单独接入：
bash scripts/setup-agent.sh --agent antigravity
bash scripts/setup-agent.sh --agent codex
bash scripts/setup-agent.sh --agent claude
bash scripts/setup-agent.sh --agent cursor
```

> [!NOTE]
> - 执行完成后，**按 `⌘Q` 完全退出并重新打开**对应的宿主应用（Antigravity / ChatGPT 桌面端 / Cursor），让新的 `gemini-app` MCP 生效。
> - `setup-agent.sh` 会把通用 Skill 装到 `~/.agents/skills/gemini-app/SKILL.md`（并为 Codex 建软链），**刻意不放入 `~/.gemini/config/skills/`**——避免 Gemini Ap
