# lusor-ai/lusor

来源: https://github.com/lusor-ai/lusor

---

Bring agents to mobile. Deploy real iPhones and Android devices in the cloud at scale.

## README 摘录

[![Lusor: Bring agents to mobile. Real Cloud iPhones and Androids. Open Source.](.github/assets/lusor-readme-header.png)](https://data.lusor.ai/demos/lusor-snapmotion-1080p60.mp4)

<p align="center">
  <a href="https://data.lusor.ai/demos/lusor-snapmotion-1080p60.mp4"><strong>Watch the product video</strong></a>
</p>

<p align="center">
  <a href="https://docs.lusor.ai"><img src="https://badgen.net/badge/docs/docs.lusor.ai/111111" alt="Docs"></a>
  <a href="https://www.npmjs.com/package/@lusor/sdk"><img src="https://badgen.net/npm/v/@lusor/sdk?color=111111&label=%40lusor%2Fsdk" alt="@lusor/sdk on npm"></a>
  <a href="https://www.npmjs.com/package/lusor-ai"><img src="https://badgen.net/npm/v/lusor-ai?color=111111&label=lusor-ai" alt="lusor-ai on npm"></a>
  <a href="NOTICE"><img src="https://badgen.net/badge/license/MIT/111111" alt="MIT license"></a>
  <a href="https://github.com/lusor-ai/lusor"><img src="https://badgen.net/github/stars/lusor-ai/lusor?color=111111&label=stars" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="https://x.com/lusor_ai"><img src="https://img.shields.io/badge/Follow%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" alt="Follow on X"></a>
  <a href="https://discord.gg/9tET4gQPV4"><img src="https://img.shields.io/badge/Join%20the%20Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Join the Discord"></a>
</p>

<!-- Keep these links. Translations will automatically update with the README. -->
[Deutsch](https://zdoc.app/de/lusor-ai/lusor) | 
[English](https://zdoc.app/en/lusor-ai/lusor) | 
[Español](https://zdoc.app/es/lusor-ai/lusor) | 
[Français](https://zdoc.app/fr/lusor-ai/lusor) | 
[日本語](https://zdoc.app/ja/lusor-ai/lusor) | 
[한국어](README.ko.md) | 
[Português](https://zdoc.app/pt/lusor-ai/lusor) | 
[Русский](https://zdoc.app/ru/lusor-ai/lusor) | 
[中文](https://zdoc.app/zh/lusor-ai/lusor)

**Drive real iPhone and Android apps from Claude, ChatGPT, Cursor, Codex, Grok, Hermes, or Pi, or from code with `@lusor/sdk` and `npx lusor-ai`.** Simulators test the apps you build. Lusor runs the real apps people actually live in. iOS Simulators run apps you compile yourself without App Store installs or signed-in consumer state; Lusor scrapes, crawls, and interacts with real iOS and Android apps on your own phone or on a Lusor Phone in the cloud. Run deterministic `phone.*` scripts when a flow is known, fall back to an AI agent when screens change, or connect Playwright to Chrome on Android over CDP.

| Start with | Command or URL |
| --- | --- |
| Local CLI | `npx lusor-ai` |
| Remote MCP | `https://mcp.lusor.ai/mcp` |
| Kits and App Skills | `npx skills add lusor-ai/lusor` |

- **Local Android CLI.** Run `npx lusor-ai` over Wi-Fi (`adb connect` or Wireless Debugging), USB `adb`, or an Android Emulator with no Mac and no Lusor account.
- **Local iPhone CLI.** Running `npx lusor-ai` locally on iPhone requires a Mac with Xcode to run the Lusor WebDriverAgent runner over an isolated tunnel (`--wda-url`), USB `iproxy`, or an iOS Simulator.
- **Personal iPhone pairing on iOS 27.** The TestFlight beta app pairs an iPhone over Wi-Fi without a computer and requires a Lusor account. On iOS 17 to 26, pair through Lusor for Mac.
- **Lusor Cloud Phones.** Hosted Cloud Android phones ($40/month per phone) need no local hardware and require a Lusor account and plan.
- **Opt-in local recordings.** Local CLI runs record video only when you pass `--record` and save `recording.mp4` and `steps.json` on your machine.
- **AndroidWorld benchmark.** The 9 November 2026 production Lusor build scored 116/116 on AndroidWorld on Mobilerun's grader and 114/116 on Google's original grader, with a 48.2 s median per task and $2.95 total model cost. See [AndroidWorld results](https://lusor.ai/benchmarks/androidworld). The open-source CLI and local runner in this repository have not been benchmarked.

[Docs](https://docs.lusor.ai) · [llms.txt](https://docs.lusor.ai/llms.txt) · [How Lusor compares](#how-lusor-compares)

Star this repository to follow new releases.

## Set up with your AI agent (1 prompt)

Paste this prompt into Claude Code, Codex, Cursor, ChatGPT, Grok, Hermes, OpenCode, or Pi:

```text
Set up Lusor for my iPhone or Android. Read https://lusor.ai/agent-onboarding/SKILL.md, help me connect my phone locally or through Lusor MCP, then verify the connection by reading one screen in Settings. Ask before changing configuration or spending credits.
```

Full walkthrough: [onboarding.md](onboarding.md) · [lusor.ai/agent-onboarding/SKILL.md](https://lusor.ai/agent-onboarding/SKILL.md)

## Built on Pi

Lusor runs on the [Pi](https://pi.dev) coding agent runtime (`@earendil-works/pi-coding-agent`). One shared `InteractEngine` narrow waist connects coding agents, `@lusor/sdk`, and `npx lusor-ai` to deterministic `phone.*` scripts, generational `{ ref, seq }` snapshot refs, and real Android and iPhone drivers. Read the architecture post at [lusor.ai/blog/built-on-pi](https://lusor.
