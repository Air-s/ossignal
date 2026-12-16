# facebookresearch/ArtRL

来源: https://github.com/facebookresearch/ArtRL

---

Evolve tasks online. Watch your RL climb. ArtRL runs coding agents beside any RL loop to adaptively rewrite tasks and scale Terminal-Bench 2.1 (9B: 22.2% → 40.2%).

## README 摘录

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/artrl-logo-dark.svg">
    <img src="assets/artrl-logo.svg" alt="ArtRL" width="250">
  </picture>
</p>

<h3 align="center">Adaptively Rewriting Tasks Online for Agentic RL</h3>

<p align="center"><em>Evolve tasks online. Watch your RL climb.</em></p>

<p align="center">
  <a href="https://yichuan-w.github.io/">Yichuan Wang</a><sup>1,2,*</sup>,
  <a href="https://zhifei.li/">Zhifei Li</a><sup>3,*</sup>,
  <a href="https://github.com/Fangzhou66">Fangzhou Zhao</a><sup>1,*</sup>,
  <a href="https://jiachengzhuml.github.io/">Jiacheng Zhu</a><sup>2</sup>,
  <a href="https://shuhuayu.github.io/">Shuhua Yu</a><sup>2</sup>,
  <a href="https://github.com/tianyu-l">Tianyu Liu</a><sup>2</sup>,
  <a href="https://github.com/dcci">Davide Italiano</a><sup>2</sup>,<br>
  <a href="https://www.cs.princeton.edu/~ravian/">Ravi Netravali</a><sup>3</sup>,
  <a href="https://tridao.me/">Tri Dao</a><sup>3</sup>,
  <a href="https://people.eecs.berkeley.edu/~alexdimakis/">Alex Dimakis</a><sup>1</sup>,
  <a href="https://people.eecs.berkeley.edu/~istoica/">Ion Stoica</a><sup>1</sup>,
  <a href="https://people.eecs.berkeley.edu/~matei/">Matei Zaharia</a><sup>1</sup>,
  <a href="https://people.eecs.berkeley.edu/~jegonzal/">Joseph E. Gonzalez</a><sup>1</sup>
</p>

<p align="center">
  <sup>1</sup>UC Berkeley &middot; <sup>2</sup>Meta Superintelligence Labs &middot; <sup>3</sup>Princeton University &middot; <sup>*</sup>Equal contribution
</p>

<p align="center">
  <a href="https://artrl.ai/"><b>&#127760; ArtRL.ai</b></a> &nbsp;&middot;&nbsp;
  <a href="https://arxiv.org/pdf/2612.21970"><b>arXiv</b></a> &nbsp;&middot;&nbsp;
  <a href="#results">Results</a> &nbsp;&middot;&nbsp;
  <a href="#how-it-works">How It Works</a> &nbsp;&middot;&nbsp;
  <a href="#install">Install</a> &nbsp;&middot;&nbsp;
  <a href="#quick-start">Quick Start</a> &nbsp;&middot;&nbsp;
  <a href="#integrations">Integrations</a> &nbsp;&middot;&nbsp;
  <a href="#reproduce-our-paper">Reproduce</a> &nbsp;&middot;&nbsp;
  <a href="#citation">Citation</a>
</p>

---

When RL tasks get too easy or stay impossible, fixed training stalls. ArtRL runs coding agents beside your trainer to rewrite those tasks harder or easier, verify them in sandboxes, and hot-reload them without pausing training.

## Results

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/results_curves-dark.svg">
    <img src="assets/results_curves.svg" alt="Terminal-Bench 2.1 scaling curves across Qwen3.5 9B, 35B-A3B, and 122B-A10B over RL steps, and held-out transfer on SWE-bench Pro V2 and AutomationBench" width="100%">
  </picture>
</p>

While Fixed RL plateaus once seed tasks saturate, ArtRL keeps climbing across every model scale and transfers out of domain:

- **Smaller models beat larger tiers:** On Terminal-Bench 2.1, 9B (`40.2%`) passes 35B Fixed RL (`39.6%`) and beats 15K-task Tmax-9B (`26.5%`) using just 1,235 seeds.
- **Raises the ceiling, not just pass@1:** Online rewrites keep expanding pass@5 and pass@32 so the agent solves harder tasks.
- **Transfers cleanly with zero overhead:** Gains carry to unseen domains (`93.9%` AIME 2025) and harnesses (`+5` to `+11` pts), cut attempted reward hacks in half (`0%` success), and add no step-time overhead.

## How It Works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/overview-dark.svg">
    <img src="assets/overview.svg" alt="ArtRL training pipeline: RL trainer emitting all-pass/all-fail signals to asynchronous coding agents with two-level memory, decoupled verification, and sandboxed safeguards" width="100%">
  </picture>
</p>

While Fixed RL wastes all-pass and all-fail rollouts, ArtRL turns them back into live training signal via three core techniques:

- **Trace-guided rewrites:** Reads failing rollouts to add hints, or passing rollouts to add harder constraints.
- **Blinded verification &amp; memory:** Uses revision history to tune difficulty, while a separate agent writes tests without seeing the reference solution.
- **Async background loop:** Runs on CPU beside any trainer and swaps updated tasks in with zero training wait.

## Install

Requires Python `3.12+` and [uv](https://docs.astral.sh/uv/):

```bash
git clone https://github.com/facebookresearch/ArtRL.git && cd ArtRL
uv pip install -e ".[all]" && art-rl test smoke
```

For Linux GPU weight sync with TorchTitan, also install [TorchStore](https://github.com/meta-pytorch/torchstore) (`uv pip install --no-deps "git+https://github.com/meta-pytorch/torchstore.git@5a4d5d3f4d653f2ed7cc913a66e49f822dfd6c1d"`), or run `uv sync --project tmax/runbook` for the pinned paper environment.

## Quick Start

### 1. Any RL Loop (4 Lines)

Works with **TorchTitan, SkyRL, Tinker, veRL, TRL, OpenRLHF**, or any custom trainer loop:

```python
from art_rl import ArtRL
pool = ArtRL.open("./exp", seed_tasks="examples/quickstart_rewrit
