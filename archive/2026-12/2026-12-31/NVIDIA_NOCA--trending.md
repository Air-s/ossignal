# NVIDIA/NOCA

来源: https://github.com/NVIDIA/NOCA

---

NVIDIA Open Computer Agent (NOCA): a computer-use agent and CLI for desktop, browser, and terminal workflows on isolated target machines.

## README 摘录

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/readme/noca-dark.svg">
    <img src="docs/readme/noca-light.svg" width="820" alt="NVIDIA-Labs Open Computer Agent (NOCA)">
  </picture>
</p>

<h3 align="center">Run AI agents across multiple desktops from one terminal.</h3>

<p align="center">
  <a href="https://github.com/NVIDIA"><img src="docs/readme/nvidia.svg" alt="NVIDIA"></a>
  <a href="https://arxiv.org/abs/2612.29645"><img src="docs/readme/arxiv.svg" alt="arXiv 2612.29645"></a>
  <a href="https://arxiv.org/pdf/2612.29645"><img src="docs/readme/paper.svg" alt="NOCA paper (PDF)"></a>
  <a href="https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope"><img src="docs/readme/blog.svg" alt="Blog NVIDIA"></a>
  <a href="LICENSE"><img src="docs/readme/license.svg" alt="License: Apache 2.0"></a>
</p>

<p align="center">
  <strong>
  <a href="https://nvidia-noca.docs.buildwithfern.com/noca/docs/overview">Docs</a> &nbsp;·&nbsp;
  <a href="https://nvidia-noca.docs.buildwithfern.com/noca/docs/quickstart">Quick Start</a> &nbsp;·&nbsp;
  <a href="docs/cli/README.md">CLI Reference</a> &nbsp;·&nbsp;
  <a href="examples/demos/README.md">Examples</a> &nbsp;·&nbsp;
  <a href="https://arxiv.org/abs/2612.29645">Paper</a> &nbsp;·&nbsp;
  <a href="https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope">Blog</a> &nbsp;·&nbsp;
  <a href="SECURITY.md">Security</a>
  </strong>
</p>

**NOCA** is an experimental toolkit for researchers studying secure computer use by AI agents across desktop applications, browsers and terminals. Use it to run a task on an isolated target machine, vary the models used for planning and execution, and inspect tool approvals, recorded actions and outcomes.

NOCA provides the agent and tools to configure, run, and inspect experiments. [NVIDIA OpenShell](https://github.com/NVIDIA/OpenShell) provides the sandbox the agent runs in, with runtime controls for filesystem and network access. The target machine is separate from the agent sandbox; its controllers act through the target user's session.

https://github.com/user-attachments/assets/e2138b01-bcf1-4cb4-9120-080ea8edf0b7

<p align="center">
  <sub>An example experiment with eight VMs, eight sandboxes and eight tasks running in parallel, scripted from one terminal.</sub>
</p>

Start with the [quickstart](hosted_docs/docs/quickstart/index.mdx) to set up NOCA, run your first task, and inspect its answer and recorded actions. Then choose a task from the [repeatable examples](examples/demos/README.md).

## Research focus

- **Security controls:** study how sandbox policies, credential separation and tool approvals constrain agent access and actions.
- **Planning and execution:** investigate how agents turn natural-language goals into actions across graphical applications, browsers and shells.
- **Model configurations:** compare models used for planning, execution and assessment.
- **Task analysis:** inspect recorded actions, intermediate state and outcomes to study agent behavior and failure cases.

The code, setup guides and example runs support experimentation and evaluation.

## Benchmark Results

These results come from NOCA runs with the models listed below. For OSWorld, the first percentage shows the share of tasks completed in full. The percentage in parentheses includes partial credit.

| Benchmark | Model | Tasks | Metric | Result |
| --- | --- | ---: | --- | ---: |
| OSWorld 1.0 | Claude Opus 5.5 | 360 | Full success (partial credit) | **88.1% (90.8%)** |
| OSWorld 2.1 | Claude Opus 5.5 | 108 | Full success (partial credit) | **44.4% (83.0%)** |
| WebArena-Verified | Claude Opus 5.5 | 678 of 812 | Pass rate | **76.4%** |
| MyPCBench | Claude Opus 4.8 | 184 | Perfect tasks | **63.6%** |
| MyPCBench | GPT-5.6-sol | 184 | Perfect tasks | **60.3%** |
| WeaveBench | Claude Opus 4.7 | 114 | Pass rate (score ≥ 0.80) | **42.1%** |

## What is in this repository

| Component | What it does | Start here |
| --- | --- | --- |
| **CLI** (Go) | Creates and manages VMs and agent sandboxes, routes model requests, and starts and monitors tasks. | [CLI documentation](docs/cli/README.md) |
| **Agent** (Python) | Experimental planning, tool execution and result assessment with computer, browser and terminal tools. Runs inside an [OpenShell](https://github.com/NVIDIA/OpenShell) sandbox. | [`agent/`](agent/) and [agent documentation](agent/docs/README.md) |
| **VM services** | HTTPS services on the target machine that let the agent control its screen, browser and terminal. Published as GitHub release archives and installed by the CLI. | [VM usage](docs/cli/README.md#vm-usage) |
| **Documentation site** | Setup guides, architecture notes and CLI reference, built with Fern from `hosted_docs/`. | [`hosted_docs/`](hosted_docs/README.md) |

## How it works

![NOCA architecture: the operator drives the CLI, which creates an OpenShell sandbox runnin
