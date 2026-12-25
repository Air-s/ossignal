# xingrui7878-crypto/LokoSpace-AI-Desktop

来源: https://github.com/xingrui7878-crypto/LokoSpace-AI-Desktop

---

LokoSpace AI Desktop — Multi-agent workspace, Agent Harness & AI plugin framework. Bring Claude Code, Codex and DeepSeek Harness into group chats. Build and monetize AI plugins with native UI, SOP orchestration and FDE solutions. 多智能体协作、智能体群聊、AI 插件开发与商业化、企业级 FDE 解决方案。

## README 摘录

<p align="center"><a href="README.md">English</a>　 /　 <a href="README.zh-CN.md">简体中文</a></p>

# LokoSpace AI Desktop

**Turn industry expertise into deliverable AI products.**

What have you always known how to do better, but never had the means to build?

LokoSpace brings enterprise FDE teams from fieldwork to delivery. Coordinate agents with Agent Harness, build approvals into SOPs and package the workflow as an AI plugin customers can install, test and subscribe to.

[Download](https://sheverai.com/lokospace/download/) · [Build your first plugin](#quickstart) · [FDE training](#training) · [Explore LokoSpace in Chinese](https://xingrui7878-crypto.github.io/LokoSpace-AI-Desktop/)

![LokoSpace AI Desktop](assets/en.png)

<a id="quickstart"></a>

## Open source · Run your first trade quote

Fork and clone the repository. Run the [quote adapter](examples/quote-adapter) with Node.js 22+ to compare the same order before and after integration.

```sh
npm ci
npm run demo:adapter
```

At $122.32 per unit for 800 units, both calculations return $97,856.

| Development environment | First steps |
|---|---|
| Inside LokoSpace | Open the plugin workspace. Local development needs no separate sign-in. Follow the agent’s guidance, then import and test your plugin. |
| Codex, Claude Code or another MCP client | [Connect LokoSpace MCP](#mcp), authorize your account and build with your agent. Import the plugin into LokoSpace. |

Check rules, costs, approvals and output against a customer order. After acceptance, [distribute privately or submit for listing](#fde) and charge for licenses, subscriptions or delivery.

[Developer tools and UI components](#sdk) · [Use cases](#cases)

[Desktop v2.5.0](https://sheverai.com/lokospace/download/) · [17 business use cases](https://sheverai.com/lokospace/cases/) · [12 plugin walkthroughs](https://sheverai.com/lokospace/developers/)

**From four hours to 40 minutes per technical inquiry.** An eight-person export team at a precision machinery company in southern China connected product specifications, certification records and an English, German and Spanish glossary to LokoSpace. AI agents draft replies and flag uncertain specifications for review. The team handled 2.1 times as many inquiries per month without adding staff. [Read the case study](https://sheverai.com/lokospace/cases/ft-machinery)

## How LokoSpace fits together

[![Feature map](assets/map-en.svg)](assets/map-en.svg)

Module names describe how the tools are used. Open any diagram for the full-size view.

[Desktop workspace](#desk) · [Agent groups](#agents) · [Task center](#tasks) · [Mobile app](#mobile) · [Learn and create](#learn) · [LokoStation R7](#station) · [Marketplace](#market) · [Enterprise](#enterprise)

## Loko Link · One task across four platforms

Dictate a request on your phone and work on the files at your desk. Use **Loko Dispatch** to send a teammate the task and its summary, then follow the progress.

[![Cross-device handoff](assets/link-en.svg)](assets/link-en.svg)

**When a customer changes an order**, send the call summary and new requirements to the estimator from your phone. They update the quote on desktop. Check the delivery date on mobile before sharing the revised quote.

**Loko Relay** lets mini apps submit tasks and receive results. On the same Wi-Fi network, scan to connect directly to your computer. Open synced recordings and materials on another device.

**Loko Memory** keeps personal preferences and group conventions in their respective workspaces.

<a name="desk"></a>

## 01 · Loko Desk · Desktop workspace

Start with your Personal Agent. Research in Loko Browser, review documents, spreadsheets and slides in Office, and keep files with the project.

[![LokoSpace](assets/client-desktop-labels.svg)](assets/client-desktop.png)

| Office suite | Loko Browser |
|:--|:--|
| [![Office](assets/client-office-labels.svg)](assets/client-office.png) | [![Browser](assets/client-browser-labels.svg)](assets/client-browser.png) |

<a name="agents"></a>

## 02 · Loko Crew · Agent groups

Ask a product manager to clarify requirements, a finance agent to check the figures and a legal agent to flag contract risks. Bring in local coding agents when you’re ready to build.

[![AI coworkers and tools](assets/team-labels.svg)](assets/team.jpg)

[![LokoSpace](assets/client-employees-labels.svg)](assets/client-employees.png)

### Bring Codex, Claude Code and DeepSeek Harness into one group chat

Open My Employees → Connect a local agent. Pick an installed agent, choose its window and model, assign a role and create or join a group.

**Try this in chat**

> Codex, implement export. Claude Code, review error handling. DeepSeek Harness, draft an acceptance checklist.

### Which local coding agents can join a group chat?

Alongside Claude Code, Codex and DeepSeek Harness (DSH), LokoSpace checks for **OpenCode, Gemini CLI, Cursor Agent, GitHub Copilot CLI, Qwen Code, Kimi Code, CodeBuddy and Antigravity**. Install and sign
