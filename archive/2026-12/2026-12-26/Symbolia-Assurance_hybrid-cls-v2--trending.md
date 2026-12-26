# Symbolia-Assurance/hybrid-cls-v2

来源: https://github.com/Symbolia-Assurance/hybrid-cls-v2

---

Efficient KV-Cache & Fast-Weight Prefill for coding and language

## README 摘录

# Hybrid CLS-v2: O(1) Constant-Memory KV-Cache & Fast-Weight Prefill

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-blue.svg)](LICENSE)
[![Paper: PDF](https://img.shields.io/badge/Paper-PDF-red.svg)](paper.pdf)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](pyproject.toml)
[![PyTorch 2.2+](https://img.shields.io/badge/PyTorch-2.2%2B-EE4C2C.svg)](pyproject.toml)
[![Rust: Pure std, forbid(unsafe_code)](https://img.shields.io/badge/Rust-pure--std%20%7C%20forbid(unsafe)-DEA584.svg)](hybrid_cls_v2/rust_fast/Cargo.toml)

> **Implementation Paper:** [Compiled PDF (`paper.pdf`)](paper.pdf) · [Markdown (`paper/PAPER.md`)](paper/PAPER.md) · [LaTeX Source (`paper/paper.tex`)](paper/paper.tex) · [High-Res Figures (`assets/`)](assets/)

**Constant `27.19 MiB` cold persistent register (`141.7–143.9 MiB` hot materialized GPU session, strictly flat `20.766 GiB ± 0.3 MiB` post-prefill steady-state serving VRAM — `2.47 GiB` *lower* than Full KV's `23.233 GiB` at `64k`) on a live 35B model (`Qwen4-35B-A3B-TableFree`, 4-bit base) on a single 48 GB NVIDIA L40S GPU — `100.0%` end-to-end generative parity across Pure-Neural Zero-Regex (`salience_mode="intrinsic"`: `16/16` Legal Contracts + `16.48x` `update_diff`, `6/6` Original & Flipped French/SQL with `0%` zero-ctx on flipped, `4/4` 3-Hop `4k→64k`), Neurosymbolic Hybrid (`salience_mode="hybrid"`: `16/16` RULER `4k→64k` with `0/16` escalations / `WITHIN_CAPACITY`, `16/16` Legal Contracts, `75%` raw / `100%` fail-closed E2E Code Q&A with `0` silent false passes), and a live 35B 5-way Neocortex vs. Hippocampus ablation (`neocortex_only` with `0` Hippocampus tokens drops held-out continuation NLL `-0.102` to `-0.106` nats with `5/5 = 100%` active-LoRA general capability retention at `< 0.01` nats drift).**

`hybrid_cls_v2` is a domain-general, zero-proprietary-dependency PyTorch + optional pure-std Rust implementation of **Hybrid Complementary Learning Systems v2 (CLS-v2)**: a bounded **O(1)** constant-memory serving register for real-world long-context LLM workloads with sparse high-salience structure — **coding & autonomous AI agents**, **long-document & multilingual Q&A** (legal contracts, financial filings, SQL/IAM policies, clinical notes, research corpora), **multi-session / edge serving**, and **high-assurance systems**. It does **not** claim to bypass Shannon's capacity bound for arbitrary incompressible dense recall; instead, it collapses linear **O(L)** KV-cache growth within capacity `L*` into:
- a trust-region-bounded fast-weight **Neocortex** (**≥ 90%** of budget `B`),
- a **Neurosymbolic Hippocampus** (**≤ 10%** of `B`, materialized once per session) supporting both **Pure Neural (`intrinsic`, `0` regexes)** and **Neurosymbolic Hybrid (`hybrid`, optional plugins)** modes,
- a **3-Regime Ambient Noise Gate**, and
- a calibrated fail-closed **Whole-Symbol `SPILL` Boundary** past the Shannon capacity cliff `L*`.

### Memory Accounting & Neurosymbolic Hippocampus (`intrinsic` vs. `hybrid`)

**All Four Measured Memory Tiers (Explicit Accounting, `Qwen4-35B-A3B-TableFree` on L40S):**
- **Cold persistent register (`CLSV2Register`):** strictly **`27.19 MiB` (`28,515,492 B`)** flat from `4k → 128k` (`28.51 MB` INT8 Neocortex LoRA + `6.29 KB` Hippocampus token IDs + `128 B` Bloom). This is the RAM/SSD/multi-session persistent footprint.
- **Hot materialized GPU session (`CLSV2Session`):** **`141.7–143.9 MiB` (`148.6–150.9 MB`)** active on GPU (`57.0 MB` unpacked BF16 LoRA + `91.6–93.9 MB` materialized Hippocampus KV in HuggingFace `HybridCache`; `9.6x` smaller than `1.45 GB` Qwen4 hybrid KV at `64k` and `~220x` smaller than `32 GiB` standard 35B GQA-8 BF16 KV at `128k`).
- **Post-prefill steady-state serving VRAM (`serving_steady_vram_bytes`):** strictly flat **`20.766 GiB ± 0.3 MiB`** across `4k → 64k` (`22.297 GB`) — **`250 MiB` lower than Full KV at `16k` (`21.008 GiB`), `578 MiB` lower at `32k` (`21.330 GiB`), and `2.47 GiB` LOWER than Full KV at `64k` (`23.233 GiB`)**. Query peak VRAM at `16k` is **`20.887 GiB`** (`380 MiB` lower than Full KV's `21.266 GiB`).
- **Transient prefill peak VRAM (`34.46 GiB` full-speed default / `23.424 GiB` in `v0.6.1` 24 GB Consumer GPU Mode):** peak CUDA allocation *during* the 1-step TTT backward chunk (`~20.6 GiB` 4-bit base weights + transient autograd activations, freed immediately after `prefill()`). In `v0.6.1`, `lm_head_chunk_size=128` is enabled by default (bit-identical gradients, zero speed loss, cuts FP32 logits overhead), and opt-in **`ttt_micro_chunk_size=192`** collapses live **35B** prefill peak by **`-11.03 GiB` (`34.46 → 23.424 GiB`)** — fitting full **35B `64k` prefill + serving inside a single 24 GB consumer RTX 4090 / 3090** ([`benchmarks/results/l40s_low_vram_v061_results.json`](benchmarks/results/l40s_low_vram_v061_results.json): `8/8 = 100%` RULER `16k`/`64k`, `0/8` escalations, `KL = 0.0064–0.0101`, `803.4 ms` `update_diff`, `343.1 ms` query p50; trades prefill speed
