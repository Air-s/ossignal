# houlong-xiong/Harmonic-Reasoning

来源: https://github.com/houlong-xiong/Harmonic-Reasoning

---

Think and act simultaneously — asynchronous continuous-time rolling denoising for reactive VLA policies.

## README 摘录

# Harmonic Reasoning for Reactive VLA Policies

An open-source PyTorch implementation of **GEN-0–inspired Harmonic Reasoning** built on top of Physical Intelligence's [openpi](https://github.com/Physical-Intelligence/openpi) ($\pi_0$ / $\pi_{0.5}$). It trains flow-based Vision-Language-Action (VLA) policies to **think and act simultaneously** across asynchronous, continuous-time streams of sensing and acting tokens—achieving reactive closed-loop control while preserving long-horizon coherence on a single unified model.

> **Disclaimer:** This is an independent open-source implementation inspired by the *Harmonic Reasoning* concept described in Generalist AI's [GEN-0 blog post](https://generalistai.com/blog/gen-0) (November 2025), realized on top of [openpi](https://github.com/Physical-Intelligence/openpi) ($\pi_0$ / $\pi_{0.5}$). It is not affiliated with, endorsed by, or an official release from Generalist AI or Physical Intelligence.

## Why Harmonic Reasoning? ("Physics Doesn't Stop")

As highlighted in [Generalist AI's GEN-0 announcement](https://generalistai.com/blog/gen-0):

> *"Although for language chatbots it is straightforward to spend more time thinking before responding, the same is not as simple for physical systems acting in the real world – physics doesn't stop. To address this problem, Harmonic Reasoning involves a fundamentally new approach to training models, and creates a 'harmonic' interplay between asynchronous, continuous-time streams of sensing and acting tokens. This allows us to scale to very large model sizes without depending on System1-System2 architectures or inference-time guidance."*

Standard action-chunking VLAs face a core dilemma: executing a long open-loop chunk ignores new sensory observations, while replanning frequently breaks the trajectory into independently sampled chunks that can oscillate between modes. Existing workarounds either split intelligence across separate fast/slow models (System 1–System 2) or rely on inference-time guidance solvers to stitch chunks together.

| Paradigm | How Sensing & Acting Interact | Model Architecture | Key Trade-off |
| --- | --- | --- | --- |
| **Standard Action Chunking** ($\pi_0$, $\pi_{0.5}$) | Stop → encode observation → run full multi-step denoising → execute chunk open-loop | Single unified VLA | Blind to disturbances during execution, or mode-switching jitter under frequent replanning |
| **System 1 – System 2** (e.g., Helix) | Decoupled slow semantic planner feeding a separate fast visuomotor policy | Two distinct models | Requires designing, training, and scaling two separate architectures |
| **Inference-Time Guidance** (e.g., RTC) | Standard uniform noise training + inference-time inpainting/guidance across chunk boundaries | Single VLA + guidance solver | Adds inference-time guidance overhead and train/test mismatch |
| **Harmonic Reasoning (This Repo)** | **Training-time staircase schedule + rolling single-step denoising + asynchronous sensing/VLM/DiT/execution streams** | **Single unified VLA (architecture & weights unchanged)** | Requires staircase flow fine-tuning/training (supported out of the box) |

## Architecture Overview

![Harmonic Reasoning Architecture](docs/images/harmonic_reasoning_architecture.svg)

This repository realizes Harmonic Reasoning on flow-matching VLAs without changing the underlying $\pi_0$ / $\pi_{0.5}$ network architecture:

1. **Training-Time Harmonic Schedule (Staircase Flow Matching).** The $H$-step action horizon is partitioned into $K$ blocks of $S$ actions ($H = K \cdot S$). Rather than noising the entire chunk to a single scalar flow time $\tau$, block $k$ is noised to the deterministic staircase time $\tau_k = (k + 1) / K$. Near-future tokens are nearly clean while far-future tokens start as pure noise, so every training pass supervises all $K$ denoising stages simultaneously (`PI0Pytorch.harmonic_time`, per-token adaRMS conditioning in `modeling_gemma.py`, plus an optional `harmonic_block_causal_mask`).
2. **Continuous Rolling Denoising (Think and Act Simultaneously).** At inference, the policy maintains a rolling action buffer $x = [B_0, \dots, B_{K-1}]$. Each update conditions on the latest observation and applies a **single** Euler step $x \leftarrow x - v(x, \tau, o)/K$ across the whole horizon: $B_0$ arrives at $\tau = 0$ and is immediately emitted for execution, the remaining blocks shift left by one stage, and fresh Gaussian noise enters at the tail. Every executed block is progressively refined across $K$ consecutive observations, keeping near-term actions crisp and far-term plans continuously adaptable.
3. **Asynchronous Continuous-Time Streams (No System 1–2 Split, No Guidance).** `openpi.harmonic.streaming.HarmonicStreamRunner` decouples sensing, parallel VLM reasoning ($M$ worker processes streaming prefix KV caches via CUDA IPC into a capture-time-monotone *latest-ready* cache), single-step DiT rolling updates, and continuous motor execution into four concurrent str
