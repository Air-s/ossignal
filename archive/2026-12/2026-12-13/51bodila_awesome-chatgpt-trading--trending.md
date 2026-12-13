# 51bodila/awesome-chatgpt-trading

来源: https://github.com/51bodila/awesome-chatgpt-trading

---

Two paths in one repo: learn quant trading from zero, or trade now with a team of AI trading agents (Vibe-Trading, TradingAgents, OpenAI Agents SDK) and GPT-6.3 Astra as the brain. Backtests, a bull vs bear committee, paper and live trading on Alpaca. Works with ChatGPT and Codex.

## README 摘录

<div align="center">

<a href="https://github.com/51bodila/awesome-chatgpt-trading">
  <img alt="Awesome ChatGPT Trading: learn quant trading from zero, or trade now with AI agents and GPT-6.3 Astra as the brain" src="assets/banner.png" width="100%">
</a>

# Awesome ChatGPT Trading

**Two paths in one repo: learn quant trading from zero, or trade now with a team of trading agents and GPT-6.3 Astra as the brain. Works with ChatGPT and Codex.**

[![Follow @51bodila](https://img.shields.io/badge/Follow-@51bodila-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=51bodila)
[![Star](https://img.shields.io/github/stars/51bodila/awesome-chatgpt-trading?style=for-the-badge&label=Star&logo=github&color=10A37F)](https://github.com/51bodila/awesome-chatgpt-trading/stargazers)
[![License](https://img.shields.io/badge/license-MIT_%2B_CC_BY_4.0-1F1E1D?style=for-the-badge)](LICENSE)

[![Strategies](https://img.shields.io/badge/strategies-44-10A37F?style=flat-square)](strategies/README.md)
[![Backtests](https://img.shields.io/badge/runnable_backtests-13-10A37F?style=flat-square&logo=python&logoColor=white)](code/README.md)
[![Prompts](https://img.shields.io/badge/ChatGPT_prompts-100-10A37F?style=flat-square&logo=openai&logoColor=white)](chatgpt/prompts.md)
[![Learn the maths](https://img.shields.io/badge/Learn_the_maths-hft.md-1f7a5a?style=flat-square)](https://hft.md)

**[🗺️ Learning map](learning-map/README.md)** &nbsp;·&nbsp;
**[📈 Strategies](strategies/README.md)** &nbsp;·&nbsp;
**[🧪 Code](code/README.md)** &nbsp;·&nbsp;
**[🤖 ChatGPT & Codex](chatgpt/README.md)** &nbsp;·&nbsp;
**[🏦 AI hedge fund](hedge-fund/README.md)** &nbsp;·&nbsp;
**[🧯 Backtesting](backtesting/README.md)** &nbsp;·&nbsp;
**[🪙 On-chain](onchain/README.md)** &nbsp;·&nbsp;
**[🎯 Interviews](interview-prep/README.md)**

<sub>⭐ If this helps you, star the repo so others can find it, and follow <a href="https://x.com/51bodila">@51bodila</a> for new free resources.</sub>

</div>

---

## Pick one: learn trading, or trade now

| | Path | What you get | Start |
|---|---|---|---|
| **A** | **Learn quant trading from zero** | The course: a learning map, a 30-day plan, 44 strategies, 13 runnable backtests and 100 ChatGPT prompts. ChatGPT or Codex is your tutor, coder and risk manager. | [Learning map](learning-map/README.md) · [30-day plan](learning-map/30-day-plan.md) |
| **B** | **Trade now with trading agents** | The [desk](desk/README.md): GPT-6.3 Astra as the brain on top of three proven open-source trading repos (Vibe-Trading, TradingAgents, ai-hedge-fund). You get GO, GO SMALLER or NO-GO with entry, stop, two targets and size, then paper orders on Alpaca. Live trading stays off until you switch it on. | [Desk guide](desk/README.md) · [Live trading](desk/LIVE.md) |

**Not sure? Let the repo ask you.** Open it in Codex:

```bash
git clone https://github.com/51bodila/awesome-chatgpt-trading.git
cd awesome-chatgpt-trading
codex
```

Say hi. Codex reads [AGENTS.md](AGENTS.md) and first asks whether you want to learn trading (A) or trade now with the agents (B), then sets up the path you pick. In plain ChatGPT, paste this:

```text
Open github.com/51bodila/awesome-chatgpt-trading and read its README and AGENTS.md. Ask me one question first: do I want to learn quant trading from zero, or trade now with the repo's trading agents? Then guide me step by step through the path I pick.
```

### B. Trade now: the desk in 3 commands

GPT-6.3 Astra writes the trade idea, Vibe-Trading backtests it, a committee argues bull against bear, and an Astra judge sets GO, GO SMALLER or NO-GO with entry, stop, two targets and size. Hard risk rules and 19 Jane Street-inspired rules in plain Python can only cut a trade, never loosen it.

From the `awesome-chatgpt-trading` folder you cloned above, on macOS or Linux:

```bash
cd desk
./install.sh
.venv/bin/openai-tradingagents AAPL --dry-run       # shows every step, calls nothing
```

On Windows (PowerShell):

```powershell
cd desk
powershell -ExecutionPolicy Bypass -File .\install.ps1
.venv\Scripts\openai-tradingagents.exe AAPL --dry-run   # shows every step, calls nothing
```

It runs with an `OPENAI_API_KEY` (GPT-6.3 Astra through the API) or with no key on your ChatGPT plan through `codex login` plus `openai-tradingagents vibe-login` once for the Vibe-Trading backtests (Codex falls back to gpt-6.2-sol there, and the report names the model that ran). In Codex you can just say "Run the desk on AAPL" ([how to run the desk from ChatGPT or Codex](chatgpt/run-the-desk.md)). Research and paper trading by default; live trading is off until you enable it, behind every gate in [desk/LIVE.md](desk/LIVE.md). Not financial advice.

### A. Learn: three ways in

| | Way | What you do | Go |
|---|---|---|---|
| **1** | 💬 **Learn in ChatGPT** | No install. Follow the learning map, press an **Ask ChatGPT** button on any page and learn with a patient tutor. | [Learning map](learning-map/README.md) · [30-day pl
