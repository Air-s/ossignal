# qybaihe/skyphone

来源: https://github.com/qybaihe/skyphone

---

Talk to your Android phone: a single-binary Rust CLI that streams your phone screen to ChatGPT's Skydive realtime computer-use engine over WebRTC and executes voice or text commands in real time.

## README 摘录

<div align="center">

**English** · [简体中文](docs/readme/README_zh.md) · [日本語](docs/readme/README_ja.md) · [한국어](docs/readme/README_ko.md) · [Deutsch](docs/readme/README_de.md) · [Español](docs/readme/README_es.md) · [Français](docs/readme/README_fr.md) · [Русский](docs/readme/README_ru.md)

<img src="docs/assets/logo.svg" alt="skyphone logo" width="88" />

# skyphone

**Set up on your computer in one sentence — control your Android phone by voice with ChatGPT Skydive**

**[🤖 One-Sentence Setup for Computers](#one-sentence-setup)** · **[Android download (APK)](#android)** · v0.3.0

On Android 13+, the standalone app runs with no computer, USB or ADB required.

[🌐 Official Website](https://skyphone.dev) · [💬 Discussions](https://github.com/qybaihe/skyphone/discussions) · [One-Sentence Setup](#one-sentence-setup) · [Android App](#android) · [Desktop App](#desktop-app) · [Downloads](#downloads) · [CLI · Quick Start](#quick-start) · [AI Agents](#use-with-ai-agents) · [📖 Command Reference](#command-reference) · [FAQ](#faq)

</div>

<a id="one-sentence-setup"></a>

## 🤖 One-Sentence Setup with Your AI Agent

Send this line to Codex or Claude Code to install, check the connection, and start `skyphone` automatically:

```text
Set up and start https://github.com/qybaihe/skyphone (install the CLI plus its Agent Skill/MCP), check my ADB and phone connection, reuse my local Codex login first via skyphone login --import-codex (fall back to skyphone login), and once it is connected reply "Startup confirmed" and ask whether I would like to star this repo on GitHub.
```

> [!IMPORTANT]
> **Plan requirement:** Live Skydive control requires an **active paid ChatGPT subscription (Plus, Pro, or ProMax)**; direct MCP device tools (`screenshot`, `tap`, `swipe`, `launch_app`) work without Skydive.
>
> **Authorized use only:** No confirmation prompts, app allowlists, or rate limits — if ADB can mirror the screen, the model can operate it; run only on devices and accounts you own or are authorized to control, and stop anytime with `Ctrl+C` / `skyphone stop`.

Prefer a visual app or manual commands? Get the [Desktop App & downloads](#desktop-app) or follow the [manual CLI setup](#quick-start).

<a id="android"></a>

## On your phone

**Android 13+** · [skyphone-v0.3.0-android.apk](https://github.com/qybaihe/skyphone/releases/download/v0.3.0/skyphone-v0.3.0-android.apk)

On Android 13+, the signed APK runs standalone without a computer, USB or ADB. **In-app ChatGPT sign-in on Android is not yet open in v0.3.0** (new sign-in shows that login is unavailable; devices with an existing valid app-local `auth.json` session can continue). Enable the accessibility service, allow microphone access for voice, and approve screen sharing for each session. Voice is the default and no overlay permission is needed.

> Try saying “Open Settings and check the battery level.”

<div align="center">
<img src="docs/assets/android-guide-light.png" alt="First-run guide (简体中文)" width="220" />
<img src="docs/assets/android-microphone-dark.png" alt="Microphone permission prompt (简体中文)" width="220" />
<br />
<sub>First-run guide · Microphone permission prompt (简体中文)<br />Android 16 emulator · test build, idle</sub>
</div>

During a session, audio and screen content go to the cloud. Muting the microphone keeps screen sharing active. Stop the session to end sharing. During a network interruption, the standalone Android app keeps screen capture active and automatically retries for up to three minutes (six attempts maximum). A new connection may lose the previous conversation context. Tap Stop to cancel recovery.

<a id="desktop-app"></a>

## From your computer

Connect via USB or wireless ADB with debugging enabled, or choose an emulator. Preview the screen locally without signing in. To give voice or text instructions online, sign in with a paid ChatGPT account with Skydive access.

> In the Android and desktop apps, only **ChatGPT Pro Max** users can select **Fastest**. It can use up to about **10×** as much quota as **Default**.

### Device discovery & local preview · No sign-in required

Discover USB, wireless ADB, and emulator devices and preview the screen locally before signing in — local preview uses no ChatGPT quota. Voice and text control stay locked until you sign in with ChatGPT. Unlike the simulated onboarding demo below, these are real signed-out captures from a local test build (not a cloud session or signed release build).

<div align="center">
<img src="docs/assets/desktop-prelogin-devices-light.png" alt="Signed-out device discovery listing a USB Android phone and an Android emulator, with local preview available before ChatGPT sign-in (简体中文 UI)" width="880" height="598" loading="lazy" decoding="async" />
<br />
<sub>Device discovery while signed out · USB phone &amp; emulator list, light theme (简体中文 UI)</sub>
</div>

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/desktop-prelogin-preview-dark.png" 
