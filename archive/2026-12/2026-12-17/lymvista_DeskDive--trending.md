# lymvista/DeskDive

来源: https://github.com/lymvista/DeskDive

---

Open-source 16 MB Rust alternative to OpenAI Skydive for Linux, Windows & macOS. <6 ms capture, DeepSeek / Gemini Live / Ollama / any model + stdio MCP.

## README 摘录

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/deskdive-logo-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/deskdive-logo-light.png">
  <img alt="DeskDive" src="assets/deskdive-logo-light.png" width="320">
</picture>

# DeskDive

**16.3 MB native Rust open-source alternative to OpenAI Skydive. Millisecond local clicks with any model.**

<p>
  English | <a href="README.zh-CN.md">简体中文</a>
</p>

<p>
  <a href="#download">Download</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#models-and-cost">Models &amp; Cost</a> ·
  <a href="#use-deskdive-from-coding-agents-mcp">MCP</a> ·
  <a href="#safety-and-what-leaves-your-computer">Safety</a> ·
  <a href="#measured-benchmarks">Benchmarks</a> ·
  <a href="#faq">FAQ</a>
</p>

<p>
  <a href="https://github.com/lymvista/DeskDive/discussions">Discussions</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="GOVERNANCE.md">Governance</a> ·
  <a href="SECURITY.md">Security</a> ·
  <a href="https://lymvista.github.io/DeskDive/">Website</a>
</p>

<p>
  <a href="https://github.com/lymvista/DeskDive/releases/tag/v0.2.0"><img alt="Release v0.2.0" src="https://img.shields.io/badge/release-v0.2.0-D94E28?style=flat-square"></a>
  <a href="LICENSE-MIT"><img alt="License: MIT OR Apache-2.0" src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-111214?style=flat-square"></a>
  <img alt="Rust 1.89+" src="https://img.shields.io/badge/rust-16.3%20MB%20binary-111214?style=flat-square">
  <img alt="Platforms" src="https://img.shields.io/badge/platform-Linux%20|%20macOS%20|%20Windows-555555?style=flat-square">
  <a href="skills/deskdive/SKILL.md"><img alt="MCP stdio server" src="https://img.shields.io/badge/MCP-stdio%20server-111214?style=flat-square"></a>
</p>

<img alt="DeskDive live capture driving Google Chrome and Excalidraw with click-through HUD exclusion, destructive review gate, and instant stop" src="assets/deskdive-demo.gif" width="880">

<sub>Live X11 capture driving Google Chrome + Excalidraw: click-through HUD excluded from capture frames, explicit `Confirm action?` gate on canvas reset, `10.74 ms` Stop ack, and `15.89 ms` Cancel ack.</sub>

</div>

DeskDive compiles to a single **16.3 MB** native Rust binary with no Electron or Chromium shell. Local desktop operations run in milliseconds: **under 6 ms** 1080p capture (`5.74 ms` p50), **10–15 ms** real-desktop clicks and emergency stop (`10.74 ms`), **49 ms/step (~20 actions/sec)** full desktop control loops, and **under 25 ms/step (~40 steps/sec)** local GPU pointer control with `Dexter-1-0.8B` on an RTX 4090.

Bring **any model** (`DeepSeek`, `Gemini 4 Live`, `Ollama`, local GPU workers, or any OpenAI-compatible API), or attach `deskdive mcp` straight to Claude Code, Codex, Cursor, or OpenCode. Common everyday tasks:

- Ask by voice or text to inspect an open window, summarize a UI error, or fill out a form across desktop apps.
- Point a coding agent at your live browser via MCP to reproduce a layout bug, apply a fix, and verify the rendered result.
- Run fully offline with local `Ollama` + local Whisper STT (`openai-transcribe`) so screen frames and audio never leave your machine.
- Step in physically with your mouse or keyboard at any time to pause, or lock destructive clicks behind a local `Confirm` button.

---

## Download

### Let your coding agent install and wire it

Paste this into Claude Code, Codex, Cursor, or OpenCode (or install the skill directly with `npx skills add lymvista/DeskDive`):

```text
Read https://raw.githubusercontent.com/lymvista/DeskDive/main/skills/deskdive/SKILL.md and set up DeskDive for me. Install the binary, run `deskdive doctor --json`, and add the `deskdive` stdio entry from `deskdive mcp --print-config` without modifying existing providers or environment variables.
```

### Install directly or download a release binary

```sh
# Linux or macOS
curl -fsSL https://raw.githubusercontent.com/lymvista/DeskDive/main/scripts/install.sh | sh

# From source (Rust 1.89+)
cargo install --locked --git https://github.com/lymvista/DeskDive
```

```powershell
# Windows (PowerShell)
irm https://raw.githubusercontent.com/lymvista/DeskDive/main/scripts/install.ps1 | iex
```

Direct [`v0.2.0` release](https://github.com/lymvista/DeskDive/releases/tag/v0.2.0) downloads ([`SHA256SUMS`](https://github.com/lymvista/DeskDive/releases/download/v0.2.0/SHA256SUMS)):

| Platform | Direct download | Target triple |
| --- | --- | --- |
| Windows x64 | [`deskdive-x86_64-pc-windows-msvc.zip`](https://github.com/lymvista/DeskDive/releases/download/v0.2.0/deskdive-x86_64-pc-windows-msvc.zip) | `x86_64-pc-windows-msvc` |
| macOS Apple Silicon | [`deskdive-aarch64-apple-darwin.tar.gz`](https://github.com/lymvista/DeskDive/releases/download/v0.2.0/deskdive-aarch64-apple-darwin.tar.gz) | `aarch64-apple-darwin` |
| macOS Intel | [`deskdive-x86_64-apple-darwin.tar.gz`](https://github.com/lymvista/DeskDive/releases/download
