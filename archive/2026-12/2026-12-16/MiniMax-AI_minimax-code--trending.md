# MiniMax-AI/minimax-code

来源: https://github.com/MiniMax-AI/minimax-code

---

MiniMax Code: Delivering Intelligence Under Cost and Attention Constraints

## README 摘录

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/wordmark-light.svg">
    <img src="docs/assets/wordmark-light.svg" alt="MiniMax Code" width="760">
  </picture>
</p>

<h1 align="center">MiniMax Code</h1>
<p align="center">Open-source agentic coding harness and local runtime — terminal TUI, headless CLI, TypeScript &amp; Python SDKs, ACP server, and the Bunny multi-workline coordinator.</p>
<p align="center">
  <a href="https://code.minimax.io/about"><strong>Download MCode</strong></a> ·
  <a href="#quick-start"><strong>Install CLI</strong></a> ·
  <a href="#technical-report">Technical Report</a> ·
  <a href="#core-capabilities">Capabilities</a> ·
  <a href="#programmatic-surfaces-cli-sdks-and-acp">SDKs &amp; ACP</a> ·
  <a href="#bunny-coordinator-preview">Bunny (Preview)</a> ·
  <a href="docs/README.md">Documentation</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>
<p align="center"><strong>English</strong> · <a href="README_ZH.md">简体中文</a></p>
<p align="center">
  <a href="https://code.minimax.io/about"><img src="docs/assets/download.svg" alt="Download MiniMax Code: macOS, Windows, and CLI"></a>
  <a href="https://arxiv.org/abs/2612.13801"><img src="docs/assets/arxiv.svg" alt="arXiv: 2612.13801"></a>
  <img src="docs/assets/source-preview.svg" alt="Source preview">
  <img src="docs/assets/node.svg" alt="Compatibility: Node.js 22.19+, 24.2+, 25, and 26">
  <a href="LICENSE-STATUS.md"><img src="docs/assets/license.svg" alt="First-party default license: MIT"></a>
</p>

**MiniMax Code (`mcode`, v0.8.5)** pairs an interactive terminal coding agent with an in-process agentic runtime. Use it with a MiniMax account / Token Plan or bring your own API key across OpenAI, Anthropic, and Google Gemini protocols—from an interactive terminal, CI pipelines, Node.js and Python applications, or Agent Client Protocol (ACP) editors.

| Pillar | What ships in this repository |
| --- | --- |
| **Bunny Coordinator (Preview)** | Long-lived "AI Chief" main conversation backed by a SQLite working-state ledger, segment compaction, parallel **Spaces** (`/space`), delegated **Assignments**, and a deliverable browser (`/library`). |
| **PTC & Context Engineering** | Default-on QuickJS WebAssembly tool orchestration (`run_code`), session `store` / `load`, reusable scripts, and cache-friendly auto-compaction that preserves working commands and dead ends. |
| **Multi-Surface Runtime** | Interactive terminal TUI (`mcode`), headless CI runner (`mcode exec` & `exec review`), official [TypeScript](packages/code-sdk/README.md) & [Python](packages/code-sdk-python/README.md) SDKs, and [ACP](packages/code-acp/README.md) editor server. |
| **Open Models, MCP & Sandbox** | MiniMax Token Plan or 4-protocol BYOK (OpenAI, Anthropic, Gemini), multimodal media budgeting, remote MCP OAuth + `tool_search`, Plugin V1 + Hooks, headless Chrome `run_script`, and OS sandboxing. |

<p align="center"><a href="https://arxiv.org/abs/2612.13801">Read the Technical Report on arXiv →</a> · <a href="docs/architecture.md">Explore the runtime architecture →</a> · <a href="packages/tui/CHANGELOG.md">What's new in 0.8.5 →</a> · <a href="docs/demo.md">Watch recorded demos →</a></p>

## Technical Report

**MiniMax Code: Harness Engineering for Agent Efficiency** — [arXiv:2612.13801](https://arxiv.org/abs/2612.13801) · [arXiv PDF](https://arxiv.org/pdf/2612.13801) · [GitHub PDF](docs/MiniMax_Code_Technical_Report.pdf) · [简体中文 PDF](docs/MiniMax_Code_Technical_Report_ZH.pdf)

Agent harnesses are often dismissed as thin wrappers around a model, yet running the same M4 checkpoint across eight mainstream coding harnesses on 230 tasks shows that while top-tier scores converge, per-task token cost varies nearly threefold. Because an agent that saves compute by exhausting its user merely shifts the bill into a human attention tax, we formulate whole-system efficiency—accepted work per unit of scarce resource under a non-inferiority quality gate—across three human-centered layers: *Token Efficiency* (eliminating quadratic context re-reading), *Attention Efficiency* (freeing developers from multi-window supervision via asymmetric model coordination), and *Leverage Efficiency* (packaging proven workflows into reusable skills, plugins, and Mini Apps that compound across tasks). Engineered across all three layers, MiniMax Code stands on the Pareto frontier—matching Claude Code's frontier quality using **57% fewer tokens** (less than half the token cost per task), with no harness scoring higher on fewer tokens—and is open-sourced under the MIT license.

![Whole-system efficiency in MiniMax Code: three-layer agent efficiency and eight-harness Pareto frontier on 230 tasks](docs/assets/technical-report-overview.png)

## Core capabilities

### Agentic harness & Programmatic Tool Calling (PTC)

- **Default-on QuickJS tool orchestration (`run_code`
