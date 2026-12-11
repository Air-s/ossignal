# 51bodila/all-uncensored-ai

来源: https://github.com/51bodila/all-uncensored-ai

---

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

## README 摘录

<p align="center">
  <img alt="all-uncensored-ai: three pixel-censored logos marked Uncensored above the wordmark. The strongest uncensored AI your computer can run. Local. Free. One command." src="assets/hero.png" width="100%">
</p>

<p align="center">
  <b>Your own uncensored AI on your computer or your phone. Free, offline and private: no account, no limits, no refusals.</b><br>
  One command checks your device, picks the best of hundreds of ranked models (uncensored builds next to the makers' originals), installs and tunes it. On a phone you get the exact file and 4 steps, and every model is on <a href="https://0xcodila.com/uncensored-ai/">0xcodila.com/uncensored-ai</a>.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-111111?style=flat-square"></a>
  <img alt="Computers: Windows, macOS, Linux" src="https://img.shields.io/badge/computer-Windows%20%7C%20macOS%20%7C%20Linux-111111?style=flat-square">
  <a href="PHONE.md"><img alt="Phones: iPhone and Android" src="https://img.shields.io/badge/phone-iPhone%20%7C%20Android-111111?style=flat-square"></a>
  <a href="https://x.com/0xCodila"><img alt="Follow @0xCodila" src="https://img.shields.io/badge/Follow-%400xCodila-111111?style=flat-square&logo=x&logoColor=white"></a>
</p>

Cloud AIs refuse or hedge on plenty of harmless questions, and every chat goes to their servers. Choosing a local uncensored model yourself means comparing over 100 models and their quants against your VRAM, and then Ollama's 4K default context (on cards under 24 GB) makes long chats forget how they started. uai does the choosing and the setup:

- It reads your GPU, RAM and free disk, then picks the strongest uncensored model that fits, or tells you if the one you chose fits.
- It installs Ollama and the model, then builds `my-ai` with a context sized to your free memory (8K to 64K).
- It tests the speed, and `uai test` asks 20 harmless questions that mainstream assistants often refuse.

Measured on an RTX 3060 12 GB with Windows 11 and Ollama 0.40.21: Qwen3.5-9B-heretic-v2 Q4_K_M ran at 38.5 to 41 tokens/s with a 32K context and answered 20 of 20 in `uai test`. With the Ollama server default at 4,096, `my-ai` still loaded with 32,768 tokens. Mac, Linux and phones are not measured yet.

| | uai | [Ollama](https://github.com/ollama/ollama) alone | [llmfit](https://github.com/AlexsJones/llmfit) | [Locally Uncensored](https://github.com/PurpleDoubleD/locally-uncensored) |
|---|---|---|---|---|
| Finds a model that fits your hardware | Yes: the best uncensored model and the best original, side by side | You choose | Yes, from hundreds of models | Marks what fits, you choose |
| Ranks by how freely a model answers and how much it knows | Yes ([UGI and NatInt](https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard)) | No | Scores quality, speed, fit and context | Uncensored and mainstream models in one catalog |
| Context length | 8K to 64K, sized to free memory | [4K default](https://docs.ollama.com/context-length) under 24 GB VRAM | Scores each model on context | Folds older turns into a summary |
| Refusal test | `uai test`, 20 questions | No | Speed benchmark (`llmfit bench`) | Benchmarks speed, cost and correctness |
| How you use it | Terminal or a coding agent | Terminal, API or app | Terminal UI, CLI or web dashboard | Desktop app for chat, images and video; Android app |
| License | MIT | MIT | MIT | AGPL-3.0 |

## Install

**macOS and Linux**

```bash
curl -fsSL https://raw.githubusercontent.com/51bodila/all-uncensored-ai/main/install.sh | bash
```

**Windows (PowerShell)**

```powershell
irm https://raw.githubusercontent.com/51bodila/all-uncensored-ai/main/install.ps1 | iex
```

The installer puts the app in `~/.uncensored-ai/app`, adds the `uai` command to your PATH and starts the setup. If Python 3.9 or newer is missing, it installs one with the official uv installer.

**Or use a coding agent.** Paste this repo into Claude Code, Codex, Gemini CLI or any coding agent and say: set it up. The agent follows [AGENTS.md](AGENTS.md) and runs the same steps for you.

**Or clone it.**

```bash
git clone https://github.com/51bodila/all-uncensored-ai.git
cd all-uncensored-ai
python3 uai.py
```

This needs Python 3.9 or newer and nothing else. On Windows, run `python uai.py`.

## On your phone

No computer needed. [PHONE.md](PHONE.md) has the best uncensored model for every iPhone and Android by RAM, with the exact file and 4 steps in the free PocketPal AI app. It also has a prompt you can paste into the ChatGPT, Claude or Gemini app to get the right file for your phone.

## Connect GrokBot

GrokBot can send tasks to your own model and get the answers back. `uai grokbot` starts a small bridge on your computer and a private Cloudflare link to it, protected by a key. The bridge only returns text from your model: it never runs commands and reads files only from an "Uncensored Brain" folder on your Desktop. [GROKBOT.md](GROKB
