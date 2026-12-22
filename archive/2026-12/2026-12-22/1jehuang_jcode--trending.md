# 1jehuang/jcode

来源: https://github.com/1jehuang/jcode

---

High performance coding agent harness written in Rust, built for heavy multi-agent dev workflows

## README 摘录

<div align="center">

<p>
<a href="https://trendshift.io/repositories/25042?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-25042" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/25042" alt="1jehuang/jcode | Trendshift" width="250" height="55"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/jcode-mark-dark.png">
  <img src="assets/brand/jcode-mark.png" alt="jcode drafted torus logo" width="160">
</picture>

# jcode

<p>
  <strong>High-performance coding agents.</strong><br>
  Run agents in parallel with one shared background process.
</p>

[![Last Commit](https://img.shields.io/github/last-commit/1jehuang/jcode/master?style=flat-square&logo=github)](https://github.com/1jehuang/jcode/commits/master)
[![GitHub Stars](https://img.shields.io/github/stars/1jehuang/jcode?style=flat-square&logo=github)](https://github.com/1jehuang/jcode/stargazers)
[![GitHub Downloads](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2F1jehuang%2Fjcode%2Fmaster%2Fdocs%2Fbadges%2Fdownloads.json&style=flat-square&logo=github)](https://github.com/1jehuang/jcode/releases)

[![Discord](https://img.shields.io/badge/Discord-Join%20Community-5865F2?style=flat-square&logo=discord&logoColor=white)](https://discord.gg/nBe9vGyK9a)
[![Y Combinator](https://img.shields.io/badge/Y%20Combinator-S26-F26625?style=flat-square&logo=ycombinator&logoColor=white)](https://www.ycombinator.com/companies/jcode)
[![X (Twitter)](https://img.shields.io/badge/follow-%401jehuang-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/1jehuang)

</div>

<div align="center">

  <a href="https://github.com/1jehuang/jcode/releases/download/readme-assets/jcode-performance-demo-2026-10.mp4">
    <img src="https://github.com/1jehuang/jcode/releases/download/readme-assets/jcode-performance-demo-2026-10-30fps.webp" alt="jcode performance demonstration" width="900">
  </a>

  <p><em>jcode performance demonstration (1x speed)</em></p>

<a href="https://github.com/1jehuang/jcode/releases/download/readme-assets/jcode-yc-launch.mp4">
  <img src="https://github.com/1jehuang/jcode/releases/download/readme-assets/jcode-yc-launch.webp" alt="jcode YC launch video" width="800">
</a>

</div>

<div align="center">

## Installation

</div>

```bash
# macOS & Linux
curl -fsSL https://jcode.sh/install | bash
```

**Windows:** Open PowerShell (not Git Bash) and run:

```powershell
irm https://jcode.sh/install.ps1 | iex
jcode
```

The installer picks x64 or ARM64 automatically. You can use your existing terminal. See [Windows setup and troubleshooting](docs/WINDOWS.md) if `jcode` is not found.

Want to switch to prereleases (Linux x86_64) and live-update running sessions? Run:

```bash
curl -fsSL https://jcode.sh/install | bash -s -- --prerelease
```

Already on a recent build? You can also run `jcode update --prerelease` (or `/update prerelease` inside jcode), and switch back anytime with `jcode update --stable` (or `/update stable`). See [Update channels](docs/UPDATE_CHANNELS.md) and [Linux self-dev prereleases](RELEASING.md#linux-self-dev-prereleases).

**Video input:** Drop a clip into the terminal or run `jcode run --video clip.mp4 'What changes on screen?'`. GPT-6.3 Astra with an OpenAI API key can request frames and audio. A ChatGPT/Codex sign-in gets timestamped frames **without audio**. See [video attachments](docs/VIDEO_INPUT.md) for setup, other models and limits.

<div align="center">

## Benches

</div>

### RAM per additional session

Ten headless sessions used **62.02 MiB total** in our five-turn scripted test on December 20, 2026. The median cost per additional session fell from 1.41 MiB to **0.67 MiB**.

| Workload | Total, 1 session | Total, 10 sessions | Extra, before | Extra, after |
|:--|--:|--:|--:|--:|
| Headless, five turns | 56.09 MiB | 62.02 MiB | 1.41 MiB | **0.67 MiB** |
| Local terminal, five turns | 94.25 MiB | 159.09 MiB | 8.89 MiB | **7.21 MiB** |
| Fresh local terminal | 86.12 MiB | 145.01 MiB | 7.49 MiB | **6.55 MiB** |
| Fresh serverless terminal | 84.00 MiB | 148.90 MiB | 8.01 MiB | **7.19 MiB** |

Both totals are for the optimized build and include its shared daemon. Each value is the median of five runs on Linux. “Extra” is **(PSS for 10 − PSS for 1) ÷ 9** per run, where PSS is proportional set size.

Five-turn sessions used scripted model replies and real tools. Fresh terminals accepted input but ran no turns. Serverless counts client-side memory only.

[Method and reproduction steps](docs/benchmarks/session-pss-2026-12-20.md) · [Raw measurements (KiB)](docs/benchmarks/session-pss-2026-12-20.csv) · [Chart](https://jcode.sh/#benchmarks)

<details>
<summary>October 21, 2026 snapshot: comparison with other tools</summary>

The earlier headless comparison used live models. The scripted December test compared two jcode builds only.

#### Headless RAM

| Tool | First session | Each additional sessi
