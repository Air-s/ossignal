# vanwayplus/open_solved_jepa

来源: https://github.com/vanwayplus/open_solved_jepa

---

Open 'Solved JEPA'

## README 摘录

<div align="center">

# open_solved_jepa

**Unofficial Reproduction & Empirical Audit of *"I Have Solved JEPA / Platonic INTACT"* (Zero-Template Centered `CKA + Δz`)**

<p>
  <a href="https://vanwayplus.github.io/open_solved_jepa/"><img src="assets/badges/blog.svg" height="24" alt="Project Blog (GitHub Pages)"></a>
  <a href="https://x.com/Evanwwwwei"><img src="assets/badges/author_x.svg" height="24" alt="Repro Author X (@Evanwwwwei)"></a>
  <a href="https://x.com/DavidSunok47"><img src="assets/badges/orig_x.svg" height="24" alt="Original X Post (@DavidSunok47)"></a>
  <a href="https://x.com/HaoZhang623"><img src="assets/badges/thread_x.svg" height="24" alt="Follow-up X Thread (@HaoZhang623)"></a>
</p>
<p>
  <a href="docs/TECHNICAL_REPORT.md"><img src="assets/badges/report_en.svg" height="24" alt="English Technical Report"></a>
  <a href="docs/FAQ_CN.md"><img src="assets/badges/faq_cn.svg" height="24" alt="中文大白话解读 & FAQ"></a>
  <a href="benchmarks/"><img src="assets/badges/benchmarks.svg" height="24" alt="Benchmark Suite & Leaderboard JSONs"></a>
</p>

</div>

> [!IMPORTANT]
> **Unofficial Reproduction Disclaimer (非官方复现声明)**:
> - **EN**: This repository is **NOT the original author's official code release** and is unaffiliated with Junhan Sun ([@DavidSunok47 on X](https://x.com/DavidSunok47)). Following the viral Dec 13, 2026 X post (*"I have completely solved JEPA. A new era—the multimodal era—is coming. I will open-source it."* — see [@DavidSunok47](https://x.com/DavidSunok47) and quote thread [@HaoZhang623](https://x.com/HaoZhang623)), for which official code/paper have not yet been published, **this repository is strictly an independent community reproduction and stress-test version** built with **zero hand-written antonym templates** on top of the author's prior open-source [SADL](https://github.com/zju3dv/SADL) / [INTACT-JEPA](https://github.com/zju3dv/INTACT-JEPA) primitives.
> - **中文**：本仓库**不是原作者官方开源版本**，仅为**第三方独立复现与压力测试版本**。针对 X 热帖（[@DavidSunok47](https://x.com/DavidSunok47) 与转述帖 [@HaoZhang623](https://x.com/HaoZhang623)），因官方尚未发布论文与代码，本项目基于作者过往开源的 `SADL` / `INTACT-JEPA` 组件与**零手写模板的纯居中 `CKA + Cosine` 物理位移 $`\Delta z`$ 对齐**进行端到端重建与实测审计。

---

## Contents / 目录

1. [Spec-by-Spec Replication Table (`Leaked Original` vs. `Our V0 Reproduction`)](#1-spec-by-spec-replication-table-leaked-original-vs-our-v0-reproduction)
2. [Standalone Benchmark Suite (`benchmarks/`): Official 40-Task `LIBERO` & 3D Bidirectional Reversal](#2-standalone-benchmark-suite-benchmarks-official-40-task-l…[已脱敏])
3. [Core Mechanism & Alignment Architecture (De-Hyped)](#3-core-mechanism--alignment-architecture-de-hyped)
4. [Live 3D MuJoCo Demonstrations](#4-live-3d-mujoco-demonstrations)
5. [Internal Ablations & Three Hard Structural Limitations](#5-internal-ablations--three-hard-structural-limitations)
6. [Repository Structure & Quick Start](#6-repository-structure--quick-start)
7. [Citation & License](#7-citation--license)

---

## 1. Spec-by-Spec Replication Table (`Leaked Original` vs. `Our V0 Reproduction`)

| Spec / Module | Leaked Original *(unpublished ref)* | **Our `V0` Reproduction** (`src/`) |
| --- | --- | --- |
| **Parameters** | `~18M` | **`15.16M`** active training / **`10.16M`** inference (`16.22M` full class; [`src/bench_v0_latency.py`](src/bench_v0_latency.py)) |
| **Closed-Loop Latency (H200)** | `~2 ms` (`~500 Hz`) | **`1.62 ms`** eager (`616 Hz`) / **`0.44 ms`** CUDA Graph *(isolated `act_direct`)* |
| **Visual Backbone** | Small pure-VA visual encoder | ImageNet-pretrained `ResNet-18 + SpatialSoftmax` *(no robot/VLA pretraining)* |
| **Language Alignment** | `siglip_cka_delta_hybrid` (`val_cos ≈ 0.73`) | **Zero-Template Centered `SigLIP` + Bilinear $`\Delta z`$** (`val_cos = 0.739`, `CKA = 0.742`, `Goal R@1 = 100%`) |
| **Action Head** | Single-pass zero-search deterministic MLP (`INTACT`) | **Official `INTACT` `IntentActionActor`** *(direct import from `zju3dv/SADL`, 4-slot MLP)* |
| **Zero-Shot Unseen Speed & Reversal** | Conversational speed & antonym flip | Live drawer **`4.49×`** (`2.07 → 9.30 cm/s`; 160-trial batch **`37.5%`**) · 3D Bidir emergent reversal **`75.0%`** *(zero templates)* |

---

## 2. Standalone Benchmark Suite (`benchmarks/`): Official 40-Task `LIBERO` & 3D Bidirectional Reversal

All structured benchmark JSONs, evaluation protocols, and the unified machine-readable leaderboard live in the dedicated **[`benchmarks/`](benchmarks/)** directory ([`benchmarks/README.md`](benchmarks/README.md) · [`benchmarks/leaderboard.json`](benchmarks/leaderboard.json)). Every JSON is directly reproducible via [`src/`](src/).

### A. Official 40-Task `LIBERO` Closed-Loop Control (20-Shot, 360 Rollouts)

| Model / Protocol | Train Demos/Task | Params | Latency | `LIBERO-Spatial` | `LIBERO-Object` | `LIBERO-Goal` | `LIBERO-10` (Long) | **40-Task Macro Avg** |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`OpenVLA-OFT`** *(published ref)* | Full (50) | 7B |
