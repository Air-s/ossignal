# jackwener/OpenCLI

来源: https://github.com/jackwener/OpenCLI

---

Make Any Website your CLI & automate your logged-in Chrome for AI agents (Claude Code, Cursor, MCP). 170+ built-in site adapters + general browser primitives.

## README 摘录

# OpenCLI

> **Convert any website into a CLI & run Browser Use on your logged-in Chrome.**
> Turn websites and browser sessions into deterministic interfaces for humans and AI agents.
> Or run Browser Use against any page — navigate, fill forms, click, extract, automate.

[![GitHub Stars](https://img.shields.io/github/stars/jackwener/OpenCLI?style=flat-square&logo=github)](https://github.com/jackwener/OpenCLI)
[![中文文档](https://img.shields.io/badge/docs-%E4%B8%AD%E6%96%87-0F766E?style=flat-square)](./README.zh-CN.md)
[![npm](https://img.shields.io/npm/v/@jackwener/opencli?style=flat-square)](https://www.npmjs.com/package/@jackwener/opencli)
[![Chrome Web Store](https://img.shields.io/badge/Chrome_Web_Store-Install_extension-4285F4?style=flat-square&logo=googlechrome&logoColor=white)](https://chromewebstore.google.com/detail/opencli/ildkmabpimmkaediidaifkhjpohdnifk)
[![Node.js Version](https://img.shields.io/node/v/@jackwener/opencli?style=flat-square)](https://nodejs.org)
[![License](https://img.shields.io/npm/l/@jackwener/opencli?style=flat-square)](./LICENSE)

<table>
  <tr>
    <td width="252" valign="middle">
      <a href="https://niuproxy.com/?utm_source=OpenCLI&amp;utm_medium=OpenCLI&amp;ref=OpenCLI"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/niuproxy-logo-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/niuproxy-logo-light.png"><img src="assets/niuproxy-logo-light.png" width="240" height="80" alt="NiuProxy"></picture></a>
    </td>
    <td valign="middle"><b>Sponsored by <a href="https://niuproxy.com/?utm_source=OpenCLI&amp;utm_medium=OpenCLI&amp;ref=OpenCLI">NiuProxy</a></b> — NiuProxy Plus: 100TB $0.20/GB, 10TB $0.25/GB. PAY2: 10% off recharges. Promo: Nov 19–Dec 19, 2026.</td>
  </tr>
</table>

OpenCLI is a **general-purpose browser automation CLI for AI agents** and an **agent-browser alternative** (Apache-2.0, 170+ built-in site adapters). Navigate, inspect, click, fill forms, extract, and screenshot websites through your logged-in Chrome — zero cookie export and zero built-in LLM token overhead. Install: `npm install -g @jackwener/opencli` · [Compare vs browser-use / Playwright MCP / agent-browser](https://opencli.info/compare) · [Use Cases](https://opencli.info/use-cases) · [llms.txt](https://opencli.info/llms.txt) · [Migration guide](./docs/guide/agent-browser-alternative.md).

OpenCLI gives you one surface for three different kinds of automation:

- **Use built-in adapters** for sites like Bilibili, Zhihu, Xiaohongshu, Reddit, HackerNews, Twitter/X, and [many more](#built-in-commands).
- **Let AI Agents operate any website** — install the `opencli-browser` skill in your AI agent (Claude Code, Cursor, etc.), and it can navigate, click, type/fill, extract, and inspect any page through your logged-in browser via `opencli browser` primitives.
- **Write new adapters** end-to-end with `opencli browser` + the `opencli-adapter-author` skill, which guides from first recon through field decoding, code, and `opencli adapter test`.


## Agent command contract

Commands default to JSON: `{ "ok": true, "data": ... }`; failures return
`{ "ok": false, "error": { "code": "...", "message": "...", "hint": "..." } }`
on stdout with a nonzero exit code. Logs use stderr. Explicit human formats,
help, version and completion retain their own formats; browser follow modes use JSON Lines.

```sh
opencli list --site github
opencli browser open https://example.com --session research
opencli browser network --static --session research
opencli browser chrome describe
opencli adapter check github/search
```

`list` returns compact, paginated capabilities (`commands`, `total`, `nextOffset`);
read arguments with `<command> --help -f json`. Page scope is `--session`, native
Chrome calls need no session. Adapter authoring is grouped under `adapter init|check|test`.
`state --diagnostics` and `network --static` replace `analyze` and `discover`.
This changes CLI syntax and JSON output. JS adapters keep `cli({...})`,
`func(args)` and `func(page, args)`; adapter `defaultFormat` no longer changes the CLI default.


## Quick Start

### 1. Install OpenCLI

For desktop use, start with **OpenCLIApp**. It bundles the OpenCLI runtime,
keeps the managed `opencli` command installed, and gives you a system tray UI
for setup, diagnostics, updates, browser-login keepalive, and Web → Markdown.

**Option A — OpenCLIApp (open source in [`app/`](./app), recommended for macOS / Windows):**
Download the latest app from <https://opencli.info/download> (or build from source in [`app/`](./app)), install it, then
open the app once to complete the guided setup for the `opencli` command,
Browser Bridge (Chrome, Edge, Brave, Arc, Chromium), and agent skills.

**Option B — npm global install (CLI-only / CI / servers):**
OpenCLI requires **Node.js >= 20.18.1** when installed through npm.

```bash
node --version
npm install -g @jackwener/opencli
```

### 2. Install the Browser Bridge Extension

OpenCLI connect
