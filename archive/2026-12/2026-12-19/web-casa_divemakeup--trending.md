# web-casa/divemakeup

来源: https://github.com/web-casa/divemakeup

---

Open-source ~30 MB Go alternative to OpenAI Skydive for macOS 14+, Windows & Linux — real-time voice, click-through screen annotation, read-only by default, BYOK (Qwen, Gemini Live, OpenAI, Ollama) & MCP.

## README 摘录

<div align="center">

<p>
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a> · <a href="./README.zh-TW.md">繁體中文</a> · <a href="./README.ja.md">日本語</a> · <a href="./README.ko.md">한국어</a> · <a href="./README.de.md">Deutsch</a> · <a href="./README.es.md">Español</a> · <a href="./README.fr.md">Français</a>
</p>

<p>
  <img src="./docs/assets/readme/en/hero.svg" width="100%" alt="Dive Makeup — Open-source cross-platform Skydive alternative, real-time visual desktop tutor and controllable AI Computer Use companion in 100% Go and MyGo Native GPU" />
</p>

<p>
  <strong>Open-source, cross-platform Skydive alternative</strong> — a 100% Go + MyGo Native GPU real-time visual desktop tutor &amp; controllable AI Computer Use companion for macOS 14+, Windows 10/11, and Linux (Wayland &amp; X11).
</p>

<p>
  <a href="https://dive.makeup"><img src="https://img.shields.io/badge/Website-dive.makeup-2563EB?style=flat&labelColor=E8F3FF" alt="Website dive.makeup" /></a>
  <a href="https://github.com/web-casa/divemakeup/releases"><img src="https://img.shields.io/github/v/release/web-casa/divemakeup?style=flat&label=Release&labelColor=E8F3FF&color=2563EB" alt="Latest Release" /></a>
  <a href="https://github.com/web-casa/divemakeup/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/web-casa/divemakeup/ci.yml?branch=main&style=flat&label=CI&labelColor=E8F3FF&color=059669" alt="CI Status" /></a>
  <a href="./go.mod"><img src="https://img.shields.io/badge/Go-1.27.5%20%C2%B7%20CGO%3D0-0284C7?style=flat&labelColor=E8F3FF" alt="Go 1.27.5 CGO=0" /></a>
  <a href="./docs/adr/0002-m1-readonly-boundaries.md"><img src="https://img.shields.io/badge/Default%20Mode-M1%20Read--Only-059669?style=flat&labelColor=ECFDF5" alt="M1 Read-Only Default" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-4F46E5?style=flat&labelColor=EEF2FF" alt="Apache-2.0 License" /></a>
</p>

<p>
  <a href="#looking-for-an-open-source-skydive-alternative">Skydive Alternative</a> ·
  <a href="#product-screenshots">Screenshots</a> ·
  <a href="#whats-new-in-v051">What's New in v0.5.1</a> ·
  <a href="#downloads--platform-support">Downloads</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#architecture--isolation">Architecture</a> ·
  <a href="#qa-fuzzing--real-os-e2e">QA &amp; Verification</a> ·
  <a href="#design-records--compliance">Compliance</a>
</p>

</div>

---

## Looking for an Open-Source Skydive Alternative?

If you like the live screen-annotation and voice-guided desktop workflow pioneered by **OpenAI Skydive**, but need **Windows 10/11 &amp; Linux support**, **macOS 14+ compatibility**, **open-source auditability**, or **bring-your-own models (BYOK) &amp; local `$0` tutoring**, **Dive Makeup** is built cleanly from scratch for that exact role:

| Dimension | OpenAI Skydive (Proprietary) | Dive Makeup v0.5.1 (Open-Source Alternative) |
| :--- | :--- | :--- |
| **OS Support** | macOS 26+ only at launch | **macOS 14+ (`arm64`/`amd64`)**, **Windows 10/11 (`amd64`/`arm64`)**, **Linux Wayland &amp; X11 (`amd64`/`arm64`)** |
| **License &amp; Runtime** | Closed-source companion inside ChatGPT | **100% Clean-Room Apache-2.0** pure Go + MyGo `v1.0.0-beta.14` Native GPU (~30 MB RSS, zero Electron / WebView) |
| **Models &amp; Pricing** | Locked to ChatGPT Pro / Business Premium | **4-Tier BYOK Model Studio + Capability Catalog** — Realtime (Qwen Omni, Gemini Live, OpenAI `gpt-realtime-2.1`, Custom), L1 Decision (L0 Local / Gemini Decision 2 / Cloudflare Clef / OpenAI Decisions `gpt-6-luna` / TypeSafe Jev / Flash), L2 Grounding (`ParentTitle > Name` AX/UIA + SoM + VLM), L3 Planner + Independent STT/TTS &amp; CLI Bridges |
| **Default Permissions** | High-privilege desktop automation | **M1 Read-Only by Default** (zero OS write packages linked; explicit opt-in for M1.5 writes; **S01–S32** security matrix incl. `window_close` hard floor) |
| **Agent Interop** | Closed runtime | **MCP 2.0 (`stdio` + loopback HTTP/SSE)** with Observe-First guard, `<15ms` preemptive stop, LIFO `ActionJournal` undo &amp; SQLite WAL VFS |

---

## Product Screenshots

Every screenshot below is captured directly from Dive Makeup `v0.5.1` running natively on macOS 14 Sonoma (2× Retina CoreText SF Pro) and Windows 11 24H2 (Direct3D 11).

<table>
  <tr>
    <td width="50%" align="center">
      <img src="./docs/screenshots/en/macos-real-desktop.png" width="100%" alt="Dive Makeup floating LiveBar on real macOS 14 Sonoma desktop" />
      <br /><sub><strong>Real macOS 14 Sonoma (2× Retina)</strong> — Native menu bar + floating click-safe LiveBar</sub>
    </td>
    <td width="50%" align="center">
      <img src="./docs/screenshots/en/windows-real-desktop.png" width="100%" alt="Dive Makeup LiveBar and Onboarding on real Windows 11 24H2 desktop" />
      <br /><sub><strong>Real Windows 11 24H2 (D3D11)</strong> — Floating LiveBar + minimal-permission Onboarding</sub>
    </td>
  </tr>
  <tr>
    <td wi
