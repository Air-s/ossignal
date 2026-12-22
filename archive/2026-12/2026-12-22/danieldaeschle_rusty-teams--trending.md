# danieldaeschle/rusty-teams

来源: https://github.com/danieldaeschle/rusty-teams

---

A fast, native Microsoft Teams chat client.

## README 摘录

<div align="center">

<img src="crates/app/assets/icon/teams-fast-256.png" alt="Rusty Teams logo" width="112">

# Rusty Teams

**A native Microsoft Teams client, written in Rust. Runs on Windows, Linux and macOS. Just sign in.**

[![Rust](https://img.shields.io/badge/Rust-2024-dea584?logo=rust&logoColor=white)](https://www.rust-lang.org/)
[![GPUI](https://img.shields.io/badge/UI-GPUI-c4642d)](https://www.gpui.rs/)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-3b3b3b)](#platforms)
[![License: MIT](https://img.shields.io/badge/license-MIT-2ea043)](LICENSE)
[![Discord](https://img.shields.io/badge/chat-Discord-5865f2?logo=discord&logoColor=white)](https://discord.gg/SPQQp3DCH)

[Install](#install) · [Features](#features) · [How it works](#how-it-works) · [Roadmap](ROADMAP.md) · [Discord](https://discord.gg/SPQQp3DCH)

<a href="https://youtu.be/TbThfI_MqEI"><img src="site/assets/img/promo-youtube.jpg" alt="Rusty Teams product tour on YouTube" width="800"></a>

</div>

> [!NOTE]
> Unofficial, not affiliated with Microsoft. It uses the same web APIs as the Teams web app, which can change at any time.

## Install

```sh
# Linux and macOS (recommended)
curl -fsSL https://rusty-teams.app/install.sh | sh

# macOS with Homebrew
brew tap danieldaeschle/rusty-teams https://github.com/danieldaeschle/rusty-teams
brew install --cask danieldaeschle/rusty-teams/rusty-teams

# Nightly build of main
curl -fsSL https://rusty-teams.app/install.sh | sh -s -- --nightly
```

On Windows, run the installer from [Releases](https://github.com/danieldaeschle/rusty-teams/releases). Then sign in with your work account: nothing to register, so it works in company tenants too.

> [!NOTE]
> The macOS app is not notarized yet ([#876](https://github.com/danieldaeschle/rusty-teams/issues/876)), so macOS blocks the first start. Allow it under System Settings > Privacy & Security > Open Anyway.

A nightly updates to newer nightlies and then to the next release. Homebrew installs update with `brew upgrade`.

## Features

<details>
<summary><b>Chats and channels</b></summary>

- Pin order, chat folders, hidden teams, Muted and Meeting chats sections
- Channel posts as in Teams: one card per post, latest replies, inline reply, posts with a subject
- Channel tabs, Shared tab, per-channel notifications
- Read receipts, typing indicator, presence, own status and status message
- Activity feed for messages, @mentions and reactions
- Offline full-text search, `Ctrl+K` switcher

</details>

<details>
<summary><b>Messages and composer</b></summary>

- Send, edit, delete, react, quote-reply, forward, save, pin, @mentions
- Images, files, link previews, GIFs, stickers, Adaptive Cards
- Rich text with Markdown shortcuts, emoji picker, `:thumbsup:`-style shortcodes
- Scheduled send (`Ctrl+Shift+Enter`), drafts survive a restart
- Teams keyboard shortcuts, `Ctrl+.` lists them all

</details>

<details>
<summary><b>Calls and meetings</b> <i>(still unstable)</i></summary>

Expect dropped audio or video, failed joins and crashes. For an important call, keep Teams web or the official app at hand.

- 1:1 and group calls, incoming call toast, missed calls in Activity
- Join meetings from their chat: lobby, roster, speaking indicator
- Video, screen sharing, background blur, live captions
- Organizer controls: admit, mute, pin, spotlight, remove
- Mini window while you read other chats

</details>

<details>
<summary><b>Calendar</b></summary>

- Outlook calendar, optionally merged with Google Calendar accounts

</details>

<details>
<summary><b>Agents (MCP)</b></summary>

- Local MCP server, off by default (Settings > MCP)
- Choose which chats and channels agents can read. With write access, they can also send messages, edit or delete your messages, and add or remove your reactions.
- You review each change by default. You can [skip review temporarily in one chat](docs/agent-actions.md#message-permissions).
- One-click setup for Claude Code, Codex CLI, Copilot CLI, VS Code and Cursor
- Hand a message to a coding-agent CLI from the message toolbar

</details>

<details>
<summary><b>App</b></summary>

- Automatic updates on Windows, opt-in on Linux
- Guest orgs: switch between your home and guest tenants, with unread counts
- Single instance, tray icon

</details>

After each call, a pseudonymized call report is saved to the app data folder `call-reports` (newest 30). Settings > Devices turns it off.

## Platforms

| | Windows | Linux | macOS |
|---|---|---|---|
| Supported | x64 and ARM64 | x86_64 on Wayland | macOS 14+ on Apple Silicon only (no Intel builds) |
| Download | `.exe` | `.tar.gz`, AppImage, deb, rpm, Arch package, Flatpak | `.app` |
| Sign-in | Embedded WebView2 | Your browser, headless | Your browser, headless |
| Tray | Yes | StatusNotifierItem | Menu bar |
| Updates | Download in the background, restart when idle | Asks, when installed under `~/.local`. Flatpak does not check | Opens the release page |

<details>
