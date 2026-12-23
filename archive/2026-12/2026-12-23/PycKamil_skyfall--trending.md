# PycKamil/skyfall

来源: https://github.com/PycKamil/skyfall

---

A local-first macOS computer-use agent powered by Gemma and Apple Core AI. It understands your screen and proposes actions without sending data to the cloud.

## README 摘录

<p align="center">
  <img src="docs/images/app-icon.png" alt="Skyfall app icon" width="112">
</p>

<h1 align="center">Skyfall</h1>

<p align="center">
  <strong>A local-first computer-use agent for macOS.</strong><br>
  Tell your Mac what to do. Skyfall reads the screen, plans locally, and shows you the next action.
</p>

<p align="center">
  <a href="https://github.com/PycKamil/skyfall/releases/latest"><strong>Download for macOS</strong></a><br>
  <sub>Alpha · Apple silicon · macOS 27 or later · downloads a 3.2 GB model during setup</sub>
</p>

<p align="center">
  <img src="docs/images/ui-demo.gif" alt="A request typed into the Skyfall bar; a card opens above it, shows each step, and asks before creating the Finance folder" width="900">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/platform-macOS%2027+-111827?style=flat-square" alt="macOS 27 and later">
  <img src="https://img.shields.io/badge/language-Swift%206-F05138?style=flat-square&logo=swift&logoColor=white" alt="Swift 6">
  <img src="https://img.shields.io/badge/inference-on--device-16875b?style=flat-square" alt="On-device inference">
  <img src="https://img.shields.io/badge/license-MIT%20%2F%20Apache--2.0-52606d?style=flat-square" alt="MIT or Apache 2.0 license">
</p>

<p align="center">
  <a href="#building-and-running">Build it</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#the-app">See the app</a> ·
  <a href="#voice">Voice</a> ·
  <a href="#local-models">Local models</a> ·
  <a href="#benchmarks">Benchmarks</a>
</p>

> [!WARNING]
> **Skyfall is alpha software.** It runs on nightly builds of
> [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) and its Apple Core AI
> support, not on a stable release. Expect bugs, wrong actions and breaking
> changes. Skyfall clicks and types for real in the apps you allow, so choose
> "Just Show Me" for anything you can't afford to lose. The exact versions are pinned in
> [`config/runtime.lock`](config/runtime.lock).

Skyfall lives in the menu bar. Choose a window or page, speak or type a
request, then review the proposed action. Planning and screen understanding
run on the Apple Neural Engine through LiteRT-LM and Gemma 4 E2B; vision
grounding helps with controls the accessibility tree cannot expose. Speech
uses Parakeet TDT with Silero VAD, or Apple's SpeechAnalyzer.

| Private by default | Review before action | Voice or text |
| --- | --- | --- |
| Screen frames, prompts, transcripts, and logs stay on this Mac. | Asks before it acts in an app; irreversible actions always ask first. | Use the menu bar, with optional on-device speech input. |

## Design goals

- Run planning and screen understanding through models installed on this Mac;
  reject hosted inference.
- Keep screen frames, prompts, transcripts and action logs on the Mac.
- Never call a hosted model API or accept a non-loopback inference endpoint.
- Ask before acting: no mouse or keyboard event reaches an app the user has
  not allowed, and only a physical click or a spoken yes allows one.
- Keep a global stop shortcut, and confirm irreversible actions.

Model downloads may use the internet. Once downloaded, inference is local, and
Skyfall itself never sends model inputs to a hosted service.

## How it works

Everything below runs on your Mac. Each request is turned into one proposed
action at a time; rules answer what they can before the model is asked:

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 320, "nodeSpacing": 30, "rankSpacing": 38}}}%%
flowchart TD
    request(["Request, typed or spoken<br/>Silero VAD + Parakeet"])
    request --> screen["Read the screen: accessibility tree"]
    screen --> rules["Instant rules, no model"]
    rules -->|no match| router["Gemma router: what kind of step?<br/>Neural Engine"]
    router -->|click| pick["Gemma picks the element<br/>Neural Engine"]
    pick -->|not in the tree| vision["Gemma looks at a screenshot<br/>GPU vision encoder"]
    rules -->|match| action(["Proposed action"])
    router -->|press, type, scroll, open| action
    pick -->|found and checked| action
    vision --> action
    router -->|answer, decline, ask| reply(["Reply to you"])
```

The first time it wants to act in an app, Skyfall asks: Allow Once, Always
Allow or Just Show Me. When it may act, it performs the action, looks at the
screen again and plans the next step until the request is finished:

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 220, "nodeSpacing": 30, "rankSpacing": 40}}}%%
flowchart LR
    action(["Proposed action"]) -->|"just show me"| shown(["Shown only"])
    action -->|"app allowed"| check["Check the target again,<br/>confirm if irreversible"]
    check --> act["Click, type<br/>or press"]
    act --> settle["Wait until the<br/>screen settles"]
    settle -->|"something left:<br/>plan the next step"| action
    settle -->|nothing left| done(["Done, or stopped<br/>with the reason"])
```

The details are in [Decision cascade](#decision-cascade) and
[Model backen
