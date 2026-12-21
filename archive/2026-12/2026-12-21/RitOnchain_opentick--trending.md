# RitOnchain/opentick

来源: https://github.com/RitOnchain/opentick

---

Open-source TradingView alternative in one native binary, written in Anthropic's Rattle. 130 KB UI, ~8 MB RAM, 0 dependencies. No signup, no API keys.

## README 摘录

<div align="center">

# ◢ OpenTick

**A lightweight, self-hosted, open-source alternative to TradingView, written in Anthropic's [Rattle](https://github.com/anthropics/rattle).**

The whole terminal UI is **130 KB**, 30 days of live data for 4 markets takes **about 8 MB of RAM**, and it has **0 dependencies**.<br>
8 timeframes · 8 indicators · 11 drawing tools · price alerts · bar replay · depth of market · paper trading.<br>
One native binary. No signup, no API keys.

[![License: MIT](https://img.shields.io/badge/license-MIT-16c784)](LICENSE)
[![Written in Rattle](https://img.shields.io/badge/written%20in-Rattle-d97757)](https://github.com/anthropics/rattle)
[![Platform](https://img.shields.io/badge/platform-x86--64%20Linux-3b82f6)](#run-it-natively)
[![CI](https://github.com/RitOnchain/opentick/actions/workflows/ci.yml/badge.svg)](https://github.com/RitOnchain/opentick/actions/workflows/ci.yml)
[![Follow @RitOnchain on X](https://img.shields.io/badge/Follow-%40RitOnchain-000000?logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

**[▶ Live demo](https://ritonchain.github.io/opentick/)** · [Run it natively](#run-it-natively) · [API](#http-api) · [How it's built](#how-its-built) · **[Follow the creator](https://x.com/intent/follow?screen_name=RitOnchain)**

<img src="docs/screenshot.png" alt="OpenTick terminal: BTCUSD 15-minute candles with SMA, EMA, Fibonacci retracement and a trend line, RSI and MACD panes, a long position with its stop loss, and the order ticket" width="100%">

<br/><a href="https://quants.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/quants-explore-dark.png"><img alt="AI Trader Library, supported by quants.md. Explore now" src="assets/quants-explore-light.png" width="100%"></picture></a>

</div>

## OpenTick in numbers

| | |
|---|---|
| Terminal UI, chart engine included | **130 KB**, one HTML file compiled into the binary |
| Market data in memory | **about 8 MB** for 4 markets: 30 days of 1-minute candles plus 2 years of daily |
| Runtime dependencies | **0**: no npm, no CDN, no framework, no database |
| Install steps for users of the binary | **1**: copy one file and run it |
| Docker image | **`FROM scratch`**: the binary and nothing else |
| Rattle source | **about 3,600 lines** in 9 crates and their tests |
| Live demo | runs in your browser tab with **no server at all** |

## Why OpenTick

- **Tiny.** The whole terminal UI, chart engine included, is a single ~130 KB HTML file compiled into the binary. Live market state for four symbols is about 8 MB of RAM (30 days of one-minute candles plus two years of daily candles).
- **No dependencies.** No npm, no CDN, no framework, no database. Rattle has no package manager, so the server uses only Rattle's own standard library.
- **Fast.** On the author's own 32 GB x86-64 Linux machine, the Rattle build ran about 10× faster than Rust.
- **Checked by a machine.** Rattle proves the code memory-safe down to the x86-64 executable, and the core domain types carry `requires` / `ensures` contracts checked by the AnTT proof assistant.
- **Yours.** It runs on your machine. Your drawings and settings stay in your browser.

## Features

| | |
|---|---|
| **Charts** | Candlesticks with volume, 8 timeframes (1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w), pan, zoom, pinch-zoom on touch, crosshair with OHLC readout, last-price, bid and ask tags |
| **Indicators** | SMA, EMA, Bollinger Bands, VWAP (daily session), RSI, MACD (12, 26, 9), Stochastic, ATR, each with adjustable periods |
| **Drawing tools** | Trend line, ray, extended line, horizontal line, vertical line, rectangle, Fibonacci retracement, long position, short position (risk:reward), measure, text note, magnet snapping to OHLC. Drawings are stored in time and price, so they stay on the level they mark across timeframes |
| **Price alerts** | Put an alert on any horizontal line, trend line or ray. The server watches every tick and notifies you when price crosses it (with a 30-second cooldown) |
| **Bar replay** | Pick any bar, hide everything after it, and play the chart forward at 1×, 2×, 5× or 10×, or step bar by bar. Replay moves the chart only: orders, positions and alerts keep running on current prices |
| **Paper trading** | $100,000 account. Market, Limit, Stop and Stop-Limit orders, stop loss and take profit, partial and full closes, editable SL/TP, 10× margin, 0.04% fees on entry and exit, order lines on the chart, fills and trade history. Margin is checked again when a pending order fills, and positions are liquidated (biggest loss first) if equity falls below half the margin they use. Money is fixed-point (micro-dollars), so balances never drift |
| **Depth of market** | 14-level L2 ladder with cumulative size, spread and order-book imbalance |
| **Watchlist** | BTCUSD, ETHUSD, SOLUSD and XRPUSD with live prices and 24-hour change |
| **Mobile** | The layout stacks on phones, and charts pan and pinch-zoom by touch |

The live demo uses real 
