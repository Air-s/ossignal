# AliSharjeell/BUADive

来源: https://github.com/AliSharjeell/BUADive

---

Ultra Fast Computer Use Agent Built in Rust. Speak while it works. Change your mind mid task

## README 摘录

<div align="center">

<img src="assets/cursor.png" width="60" alt="">

# BUA Dive

**A Ultra Fast Computer Use Agent for Windows, macOS and Linux, built in Rust.**

**Completely free to use with your existing subscriptions.** BUA Dive adds no subscription fee or per-task charge.

Speak while it works. Change your mind mid-task. See every move.

[Windows](#install-on-windows-x64) · [macOS](#install-on-macos) · [Linux](#install-on-linux) · [Model Guide](MODELS.md) · [How it works](#how-it-works) · [Build from source](#developer-quick-start) · [Benchmarks](#benchmarks) · [Dive 5 Roadmap](DIVE5.md)

<img src="assets/bua-dive-demo.gif" width="880" alt="BUA Dive performing desktop tasks in real time with Gemini Pro Helium Low">

<sub>Recorded with Gemini Pro Helium Low. The montage includes cuts, but all footage plays at real-time speed.</sub>

**[Watch the full demo on YouTube](https://youtu.be/T0ufoQ_AD7Q)**

</div>

Say **“Open YouTube and find a Rust tutorial.”** By the time you reach “and”, BUA Dive can already be opening YouTube. The next update carries the whole sentence so the agent can search in the tab it just opened. Say “actually, make it about ownership” to steer the same run.

Press **Alt+Shift+Space** to talk, or type in the companion app. **Esc** or the square on the notch stops the run.

## Bring your own subscription

Already signed in to a supported CLI? Choose it under **Settings → Providers** and use the model access you already have. BUA Dive connects to **ChatGPT via Codex, Claude Code, Antigravity, Cursor, OpenCode, Grok, Kiro and Pi**. You can switch providers without buying a separate BUA Dive plan.

Your provider’s model access, quotas and charges still apply. If you choose an OpenAI, Anthropic or Gemini API key instead, your provider bills that usage separately. Speech recognition and local desktop shortcuts run on your PC.

### Codex Fast mode

With ChatGPT / Codex selected, turn on **Codex Fast mode** in the model settings, or pass `--fast` to a single task.

```sh
buadive run --provider codex --fast "Open Calculator and compute 12 + 34"
```

This requests priority processing for supported Codex models and can use more credits. It keeps the selected model and reasoning effort. With the switch off, BUA Dive inherits the Codex CLI's own speed setting. The flag also works with `test-suite`. Neither option edits your global Codex configuration. See [Codex speed and availability](https://developers.openai.com/codex/speed/).

### Add or switch accounts

Open **Settings → Providers → + Add provider**. Choose Codex, Claude or Antigravity, name the account, then choose **Sign in**. The vendor CLI opens its own login window. Select **Default** to return to the login you already use on this PC. Each named account has a separate CLI directory, model and reasoning effort.

For an API connection, choose **OpenAI compatible**, **Anthropic** or **Gemini**. Set the model ID, endpoint and key in **Model**, then choose **Test API**. API keys are saved in the local configuration file. Keep that file private.

Free Gemini keys have small limits for each model, shown in [AI Studio](https://aistudio.google.com/rate-limit). Turn on **Free Gemini key** in **Model** to save requests. BUA Dive then waits for the end of your sentence before asking the model and runs local commands without the readiness check described below. When Flash-Lite, Helium or 3.8 Flash is at its limit, busy or silent, another free model takes the turn. With Flash-Lite selected, Helium draws and plans long or difficult tasks.

**Sign out** asks for confirmation. Signing out of **Default** affects other apps using that same CLI login. **Remove** forgets a named connection in BUA Dive and leaves its local CLI files in place. Sign out first if you want to disconnect the login.

If OpenCode sign-in exits with code 1, open a terminal and run `opencode auth login`. Choose an integration and complete its prompts, then select **Refresh models** in BUA Dive. If the picker stalls and `opencode auth login --help` lists `--standalone`, try `opencode auth login --standalone` to bypass the background service. The app selects this mode automatically when available.

## Check your connection

Settings shows the email reported by Antigravity for the selected account. After switching accounts, allow a few seconds for the CLI to confirm the change. The notch shows a short plan while a task runs. The timeline keeps the plan with the actions it led to.

If the model is slow, the notch reports the wait after six seconds. A connection error, an authentication failure and a quota limit have separate messages. Interrupted planning requests can retry up to three times per run, after 1, 2 and 4 seconds. A turn that already dispatched an action won't automatically replay it. For authentication or quota errors, check your account or choose an available model.

## How it works

BUA Dive saves time by deciding which work Windows can do locally and which decisions nee
