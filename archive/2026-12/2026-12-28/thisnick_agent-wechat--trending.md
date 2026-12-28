# thisnick/agent-wechat

来源: https://github.com/thisnick/agent-wechat

---

Open source WeChat client alternative for desktop, CLI, API & AI agents (OpenClaw) · 开源微信客户端

## README 摘录

# Agent WeChat

English | [简体中文](README.zh-CN.md)

<a href="https://trendshift.io/repositories/202471"><img src="https://trendshift.io/api/badge/repositories/202471" alt="thisnick/agent-wechat on Trendshift" width="250" height="55"></a>

**Open source WeChat client alternative for desktop, AI agents, and automation.**

开源微信客户端：支持桌面端、命令行（CLI）、HTTP API 与 OpenClaw AI 智能体，无需运行官方微信。

Use WeChat as a native desktop app, from the terminal or HTTP API, or through an AI agent — without running the official WeChat app. Based on the official WeChat for Linux implementation, Agent WeChat aims to bring full WeChat client features to desktop, CLI, API, and your AI agent.

[Get started](#get-started) · [Why Agent WeChat](#why-agent-wechat) · [Features](#whats-supported) · [OpenClaw](#openclaw) · [Documentation](https://thisnick.github.io/agent-wechat/) · [Downloads](https://github.com/thisnick/agent-wechat/releases)

## See it in action

https://github.com/user-attachments/assets/62a60a63-18c3-40c0-a450-31c80e4d6070

Official WeChat client chatting with Agent WeChat.

![Agent WeChat desktop client showing quoted replies and photo sharing; other chats are blurred](docs/public/demo/desktop.jpg)

## Why Agent WeChat

- **No official app or RPA.** Talks to WeChat directly in Rust — no GUI clicking, accessibility scraping, VNC containers, or Windows DLL/memory hooks that break on client updates.
- **Complete API and CLI access to your WeChat account.** Covers everyday WeChat features end to end: DMs, groups, original photos & video, voice notes, Channels, stickers, voice & video calls, Moments, Favorites, transfers, and contact privacy.
- **Feature parity for automation.** Desktop app, `wx` CLI, HTTP/WebSocket API, and the OpenClaw plugin all share one backend — adding finer control for scripts and agents (JSON CLI, event streams, scoped API tokens, headless media calls, offline profile reads).
- **Compatible with official Linux profiles.** Reads and writes supported WeChat for Linux profiles in place (while the official app is closed), or runs standalone.
- **Embeddable in Rust, WebAssembly, and Node.js.** Need full low-level control? Use the pure-Rust, `wasm32`-compatible `wechat-protocol` crate directly in Node.js/WebAssembly or your own native app without running a daemon.

## Get started

### Desktop app

1. Download an installer from [GitHub Releases](https://github.com/thisnick/agent-wechat/releases) (bundles the UI, `wx` CLI, and FFmpeg).
2. Choose **Use this device** for a local hub, or **Connect to another hub**.
3. Add a WeChat profile and approve sign-in on your phone.

See the [desktop guide](https://thisnick.github.io/agent-wechat/start/desktop/) and [platform status](RELEASING.md#platform-release-candidate-acceptance).

### CLI and HTTP API

```bash
npm install -g --allow-scripts=@agent-wechat/cli @agent-wechat/cli
wx serve
```

In a second terminal, sign in (or pass `--official` to attach a backed-up, closed WeChat for Linux profile):

```bash
wx auth login
wx chats list
wx messages send CHAT_ID --text "Hello from wx"
wx moments list --limit 10
wx favorites list --limit 10
wx events --watch
```

See [install options](https://thisnick.github.io/agent-wechat/start/install/) (pnpm, binaries, Docker), [CLI usage](https://thisnick.github.io/agent-wechat/use/read/), [HTTP API](https://thisnick.github.io/agent-wechat/api/overview/), and [server hosting](https://thisnick.github.io/agent-wechat/start/run/). Install FFmpeg on the daemon host for voice and video.

### OpenClaw

Connect an AI agent to WeChat with the official plugin:

```bash
openclaw plugins install @agent-wechat/agent-wechat
```

Follow [OpenClaw setup](https://thisnick.github.io/agent-wechat/start/openclaw/) to pick an account and configure DM/group allowlists (disabled by default). Agents get multimodal text, vision images, transcribed & native voice notes, video/file attachments, stickers, voice calls, `@mention` gating, and 21 structured tools (`wechat_history`, `wechat_search`, `wechat_media`, `wechat_forward`, `wechat_contacts`, `wechat_official_accounts`, `wechat_stickers`, `wechat_call`, optional `wechat_archive_*`, and more). See [agent tools](https://thisnick.github.io/agent-wechat/openclaw/tools/) and [access policies](https://thisnick.github.io/agent-wechat/openclaw/access/).

## What's supported

| Area | Capabilities |
| --- | --- |
| **Messages & rich content** | DMs and groups; text, quotes, `@mentions`, link/music cards, contact cards, locations, Group Notes (`接龙`), pats (`拍一拍`), recalls, Official Account articles as Markdown, Mini Program lookup and package download, WeCom media, and forwarding (1–100 messages or chat histories). |
| **Media & Channels** | Compressed or original-resolution images (including tall screenshots) and videos; files; native SILK voice notes (>60 s playback); inline HTTP Range video & WeChat Channels streaming; automatic download cache. |
| **Voice & video calls** | 1:1 and group voice & video calls in the desk
