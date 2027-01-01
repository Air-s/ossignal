# bytedance/DreamLite2

来源: https://github.com/bytedance/DreamLite2

---

🔥 Official impl. of "DreamLite2: Efficient On-Device Image Generation and Editing with Hybrid Diffusion Transformer".

## README 摘录

<h1 align="center">
  DreamLite2: Efficient On-Device Image Generation and Editing with Hybrid Diffusion Transformer
</h1>

<p align="center">
  <a href="https://huggingface.co/ByteDance/DreamLite2">
    <img src="https://img.shields.io/badge/Weights-DreamLite2-E4B600?style=flat&amp;logo=huggingface&amp;logoColor=FFD21E" alt="Weights: DreamLite2" height="28">
  </a>
  <a href="https://huggingface.co/spaces/ECHRAO/DreamLite2">
    <img src="https://img.shields.io/badge/Hugging%20Face-Spaces-2387C5?style=flat&amp;logo=huggingface&amp;logoColor=FFD21E" alt="Hugging Face: Spaces" height="28">
  </a>
  <a href="https://arxiv.org/abs/2612.12225">
    <img src="https://img.shields.io/badge/Paper-DreamLite2-B3262D?style=flat&amp;logo=arxiv&amp;logoColor=white" alt="Paper: DreamLite2" height="28">
  </a>
  <br>
  <a href="https://echrao.github.io/DreamLite2/">
    <img src="https://img.shields.io/badge/Project%20Page-Showcase-70AD17?style=flat&amp;logo=googleanalytics&amp;logoColor=white" alt="Project Page: Showcase" height="28">
  </a>
  <a href="https://github.com/ByteVisionLab/DreamLite">
    <img src="https://img.shields.io/badge/Previous%20Work-DreamLite-7C52B8?style=flat&amp;logo=github&amp;logoColor=white" alt="Previous Work: DreamLite" height="28">
  </a>
  <a href="https://carlofkl.github.io/MoI-Bench-project/">
    <img src="https://img.shields.io/badge/Benchmark-MoI--Bench-E89113?style=flat&amp;logo=googleanalytics&amp;logoColor=white" alt="Benchmark: MoI-Bench" height="28">
  </a>
</p>

## 🌿 Overview

We introduce **DreamLite2**, a compact Diffusion Transformer (**0.39B**) that unifies text-to-image generation with instruction-guided single- and multi-image editing on mobile devices.

DreamLite2 combines hybrid attention with lightweight latent compression to reduce computational costs. Through two-stage step distillation, DreamLite2 achieves four-step inference, enabling both **1024 × 1024** text-to-image generation and single-image editing in **under 3 seconds** on an iPhone 17 Pro. We further explore **interactive editing** on mobile devices, enabling users to guide edits through freehand annotations for precise spatial control beyond textual instructions.

<p align="center">
  <img src="./assets/cover.webp" width="100%" alt="DreamLite2 generation and editing examples, including a jacket color change, a pencil sketch of a cat, and a crescent moon above a castle">
</p>


<p align="center">
  <img src="./assets/framework.png" width="100%" alt="DreamLite2 architecture showing the three input modes, the hybrid DiT block, and the downsampling and upsampling modules"><br>
  <em>The overall unified architecture of DreamLite2. The VAE and downsampling wing map a 1024 × 1024 image to a 32 × 32 grid of visual tokens. The first two and last two DiT blocks use full attention, while the 16 middle blocks use linear attention.</em>
</p>

## 📰 News

- **[2026.12]** 🎉🎉🎉 Check out [AndroidDreamLite2](https://github.com/scsonic/AndroidDreamLite2), a community implementation of DreamLite2 for on-device image generation and editing on Android. Thanks to [scsonic](https://github.com/scsonic) for the contribution!
- **[2026.12]** 🎉🎉🎉 We officially released the [inference code](./infer.py) and [model weights](https://huggingface.co/ByteDance/DreamLite2).
- **[2026.12]** 🎉🎉🎉 Introducing DreamLite2! Check out our [project page](https://echrao.github.io/DreamLite2/) and [arXiv paper](https://arxiv.org/abs/2612.12225).

## 🎬 On-Device Demos

Visit the [project page](https://echrao.github.io/DreamLite2/#on-device-demos) to watch image generation, single-image editing, multi-image composition, and interactive editing on an iPhone 17 Pro.

## ⚙️ Getting Started

### 1. Set up the environment

DreamLite2 requires `transformers>=5.16.1` for Qwen3.5 support.

```bash
# Clone the repository
git clone https://github.com/bytedance/DreamLite2.git
cd DreamLite2

# Create and activate a conda environment
conda create -n dreamlite2 python=3.11 -y
conda activate dreamlite2

# Install dependencies
pip install -r requirements.txt
```

### 2. Prepare the checkpoints

Both checkpoints are available in the [ByteDance/DreamLite2](https://huggingface.co/ByteDance/DreamLite2). Each includes the transformer, Qwen3.5 text encoder, tokenizer, TAEF2 autoencoder, and scheduler configuration.

| Checkpoint | Python pipeline | Default steps | Guidance |
| --- | --- | ---: | --- |
| [DreamLite2-base](https://huggingface.co/ByteDance/DreamLite2/tree/main/DreamLite2-base) | `DreamLite2Pipeline` | 20 | Classifier-free guidance (CFG) |
| [DreamLite2-mobile](https://huggingface.co/ByteDance/DreamLite2/tree/main/DreamLite2-mobile) | `DreamLite2MobilePipeline` | 4 | CFG-free |

Run either command from the repository root to download the corresponding checkpoint, or run both to compare the two variants.

```bash
# Base
hf download ByteDance/DreamLite2 --include "DreamLite2-base/*" --local-dir models

# Mobile
hf download ByteDance/DreamLite2 --include "DreamLite2-mo
