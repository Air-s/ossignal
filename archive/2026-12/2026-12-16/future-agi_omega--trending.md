# future-agi/omega

来源: https://github.com/future-agi/omega

---

Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams (Apache-2.0)

## README 摘录

<a id="omega"></a>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/omega-hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/readme/omega-hero-light.png">
  <img alt="Omega — Next-generation framework for long-running, proactive, ever-running agent teams built to achieve goals and self-improve." src="docs/assets/readme/omega-hero-light.png" width="100%">
</picture>

<br>

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-34D399?style=flat-square&labelColor=0c0f19)](LICENSE)
[![Node runtime](https://img.shields.io/badge/node-%3E%3D22.18-4F7BFF?style=flat-square&labelColor=0c0f19&logo=nodedotjs&logoColor=8FB0FF)](docs/public-docs/get-started/installation.md)
[![TypeScript framework, Python client](https://img.shields.io/badge/TypeScript%20framework-Python%20client-4F7BFF?style=flat-square&labelColor=0c0f19&logo=typescript&logoColor=8FB0FF)](#python)
[![Docker Ready](https://img.shields.io/badge/docker-compose%20ready-34D399?style=flat-square&labelColor=0c0f19&logo=docker&logoColor=34D399)](docs/public-docs/deploy/docker.md)

<br>

[Docs](https://docs.futureagi.com/docs/omega/) · [Install](#option-a-install-with-npm-recommended) · [Quickstart](#60-second-quickstart) · [Code Examples](#build-in-typescript-multi-agent-teams--ever-running-agents) · [Evaluations](#frontier-benchmarks) · [Comparisons](#how-omega-compares-memory--agent-harnesses) · [Architecture](#architecture) · [Why Always Omega](#why-always-omega) · [Cookbook](examples/cookbook/README.md)

</div>

---

Many agent frameworks are built around a single request and response: you prompt, the agent answers, and the process ends. Work that spans hours or days, survives a crash, remembers across sessions, or involves a team of specialists needs more than that. Omega is built for that kind of work; [Why Omega](docs/public-docs/get-started/why-omega.md) compares it with other frameworks, including where they lead.

**Omega is the next-generation open-source TypeScript framework for long-running, proactive, ever-running agent teams built to achieve goals and self-improve.** Give an agent — or an entire autonomous organization — a goal, connect your tools and memory, and let them plan, act proactively on schedules and live events, persist across crashes, collaborate as a team, self-improve on verified outcomes, and drive real outcomes continuously.

<a id="python"></a>**Python:** agents, tools and teams are defined in TypeScript (Node.js 22.18+). From Python, call a served Omega agent with the zero-dependency [`omega-client`](docs/public-docs/deploy/connect-from-python.md) (`pip install omega-client`, against `omega serve`), or run an existing Python framework agent, such as a LangGraph graph, through the [framework adapters](docs/public-docs/deploy/frameworks/index.md).

- **Goal-driven autonomy** — hand over an objective, budget, and guardrails; Omega decomposes the mission into parallel tracks, delegates to specialists, adapts around obstacles, and keeps pushing until the goal is achieved.
- **Proactive & ever-running** — engineered for always-on agents that wake on webhooks, Slack/WhatsApp events, schedules, and sleep-time memory dreaming, surviving crashes across hours, days, and weeks via durable workflows and tenant leases.
- **True multi-agent teams** — scale from a single powerhouse agent to coordinated societies with specialist roles, peer collaboration, structured debate, elastic crews, shared spend budgets, and live steering.
- **Complete, unified stack** — native **Omega Memory** (`30` pluggable stores, `10M+`-token horizon with opt-in reconstructive memory `reconstructive: true`, zero vector DB), `400` OSS connectors + virtual MCP router (`-82.04%` prompt tokens), isolated Docker/browser/desktop execution, `33` model providers, `44` TypeScript packages (`33` workspace packages) + Python client, auto-updating TUI (`omega chat`), and visual Studio.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/omega-constellation-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/readme/omega-constellation-light.svg">
  <img alt="Omega autonomous team lifecycle: Set the Goal, Form the Team, Act Proactively, Run Forever, Ship Outcomes" src="docs/assets/readme/omega-constellation-light.svg" width="100%">
</picture>

<br>

<p><img src="docs/assets/readme/hero.gif" width="820" alt="Terminal recording: an autonomous three-agent SRE, Reviewer, and Developer team investigates a live checkout outage in parallel, dynamically spawns a follow-up specialist squad when the first lead proves downstream, traces deploy d-4812 setting payment timeout to 0 ms, and delivers the root cause and fix under one shared budget."></p>

<p><sub>Live runtime demo with scripted stand-ins playing the models; the multi-agent orchestration, team delegation, and budget engine are real. <a href="ex
