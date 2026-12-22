# sgl-project/sglang 发布 v1.0.1

来源: https://github.com/sgl-project/sglang/releases/tag/v1.0.1

---

# Highlights

*2256 PRs from 485 contributors.*

## New models

| Model | Type | Cookbook |
|---|---|---|
| Qwen4-35B-A3B | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B) |
| Mistral-Large-4 | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/Mistral/Mistral-Large-4) |
| Inkling-2-Small | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Small) |
| Inkling-2-Mini | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini) |
| Hy4 | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4) |
| Hy4-flash | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4-flash) |
| Amazon Ergo | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo) |
| Step-5-Preview | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/StepFun/Step-5-Preview) |
| GigaChat4 | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/GigaChat/GigaChat4) |
| Ling-3.2 (flash, air) | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.2-flash) |
| MiniCPM5-15B-A2.5B | LLM / VLM | |
| ZAYA1.5 | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/Zyphra/Zaya1.5) |
| Nemotron 3.5 Parse | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/NVIDIA/Nemotron3.5-Parse) |
| Nemotron 3.5 Decision | LLM / VLM | [link](https://docs.sglang.io/cookbook/autoregressive/NVIDIA/Nemotron3.5-Decision) |
| Nemotron 3.5 Rerank | Rerank | [link](https://docs.sglang.io/cookbook/autoregressive/NVIDIA/Nemotron3.5-Rerank) |
| Vidu S3 (Avatar, Editing) | Diffusion | [link](https://docs.sglang.io/cookbook/diffusion/GensPI/Vidu-S3) |
| MAGI-2-preview | Diffusion | [link](https://docs.sglang.io/cookbook/diffusion/MAGI/MAGI-2) |
| Ideogram 4.6 | Diffusion | [link](https://docs.sglang.io/cookbook/diffusion/Ideogram/Ideogram4) |
| Ming-Image-0.2-Design-Layer | Diffusion | [link](https://docs.sglang.io/cookbook/diffusion/inclusionAI/Ming-Image) |
| Motubrain 2.0 | VLA | [link](https://docs.sglang.io/cookbook/diffusion/GensPI/Motubrain-2.0) |
| LingBot-VLA-2.0 | VLA | [link](https://docs.sglang.io/cookbook/diffusion/LingBot-VLA/LingBot-VLA-2.0) |

## What's new

* SGLang now runs on PyTorch 2.15 for CUDA 13.4 (#51372).
* SGLang can now run a model's middle layers more than once at inference time, with no retraining needed. With `--training-free-loop`, gpt-oss-20b at low reasoning effort scores 7.6 points higher on AIME 2025 and uses about 40% more reasoning tokens (#54222).
* Kimi-K3.1 prefill on GB300 can run about 12% faster with `--shared-experts-dwdp-size` (#54663) or hold about 9% more KV cache with `--dense-dwdp-size` (#54827).
* Muse Spark Open now reaches 1.8x to 2.2x the throughput on 8x H200 in multi-turn agent workloads (#52182), and each user gets output about 26% faster on 8x B200 (

## README 摘录

# SGLang: Fast inference for LLMs and multimodal models

<p align="center" id="sglangtop">
<img src="https://raw.githubusercontent.com/sgl-project/sglang/main/assets/logo.png" alt="SGLang" width="400">
</p>

<p align="center">
  <a href="https://pypi.org/project/sglang/"><img src="https://img.shields.io/pypi/v/sglang?style=flat&amp;label=PyPI&amp;labelColor=555555&amp;color=orange" alt="PyPI version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-green?style=flat&amp;labelColor=555555" alt="License: Apache 2.0"></a>
  <a href="https://pypistats.org/packages/sglang"><img src="https://img.shields.io/pypi/dm/sglang?style=flat&amp;label=Downloads&amp;labelColor=555555&amp;color=blue" alt="PyPI downloads per month"></a>
</p>

<p align="center">
  <a href="https://docs.sglang.io/">Docs</a> |
  <a href="https://cookbook.sglang.io/">Cookbook</a> |
  <a href="https://www.sglang.io/">Website</a> |
  <a href="https://lmsys.org/blog/">Blog</a> |
  <a href="https://slack.sglang.io/">Slack</a>
</p>

SGLang is an open-source inference framework for large language, vision-language, and diffusion models, optimized for agentic workloads, large-scale serving, and RL rollouts. [SGLang Diffusion](https://docs.sglang.io/docs/sglang-diffusion) is its built-in engine for image, video, audio, and action generation, included in this repository and the `sglang` Python package.

👋 Get started below, or meet the community at [SGLang Events](https://www.sglang.io/events), including meetups, developer meetings, workshops, and office hours.

> **[SGLang Summit 2026: Meet the builders of open AI](https://www.sglang.io/summit)**<br>
> **Our flagship annual gathering · November 12–13 · San Francisco**
>
> Go deep on inference, training, and AI hardware through technical talks, live demos, and hands-on workshops. Bring your deployment challenges and meet the engineers and researchers building the stack.

## Get Started

Pull the Docker image, which includes SGLang and its dependencies:

```bash
docker pull lmsysorg/sglang:latest
```

Alternatively, install SGLang in an activated Python environment with uv:

```bash
uv pip install --prerelease=allow sglang
```

This takes PyTorch's CUDA 13.2 build from PyPI, while SGLang is built and tested with CUDA 13.4. See the [install guide](https://docs.sglang.io/docs/get-started/install#method-1-with-pip-or-uv) for the command that installs the tested build.

Next, launch your model:

- [Quickstart](https://docs.sglang.io/docs/get-started/quickstart): Run your first model and send a request.
- [Cookbook](https://cookbook.sglang.io/): Choose your model and hardware to get a ready-to-run launch command.

## Supported Hardware

SGLang supports a wide range of GPUs, TPUs, NPUs, CPUs, and Apple Silicon platforms.

| Platform | Representative hardware |
| --- | --- |
| [NVIDIA](https://docs.sglang.io/docs/hardware-platforms/nvidia-gpus) | B200/B300/GB200/GB300; H100/H200/H800/H20; A100; RTX 30/40/50 series, RTX 6000 Ada / PRO 6000; DGX Spark, Jetson Orin |
| [AMD](https://docs.sglang.io/docs/hardware-platforms/amd_gpu) | Instinct MI300X, MI325X, MI350X, MI355X |
| [Google TPU](https://docs.sglang.io/docs/hardware-platforms/tpu) | v6e, v7; [SGLang-TorchTPU](https://github.com/sgl-project/sglang-torchtpu) / [SGL-JAX](https://github.com/sgl-project/sglang-jax) |
| Intel ([GPU](https://docs.sglang.io/docs/hardware-platforms/xpu) / [CPU](https://docs.sglang.io/docs/hardware-platforms/cpu_server)) | Arc / Arc Pro B-Series GPUs, Xeon CPUs |
| [Apple Silicon](https://docs.sglang.io/docs/hardware-platforms/apple_metal) | Macs via Metal / MLX |
| [Huawei Ascend](https://docs.sglang.io/docs/hardware-platforms/ascend-npus/getting-started/installation) | A2, A3, 950PR/DT NPUs |
| [Moore Threads](https://docs.sglang.io/docs/hardware-platforms/mthreads_gpu) | MTT S5000 GPUs |

Integrations in progress: AWS Trainium, [Alibaba T-Head PPU](https://github.com/sgl-project/sglang/issues/37519), [Cambricon MLU](https://github.com/sgl-project/sglang/pull/26898), Qualcomm QAIC, MetaX, Hygon HCU/DCU, Iluvatar CoreX, and more.

SGLang-TorchTPU brings the SGLang serving engine to Google TPUs through PyTorch, torch_tpu, and Pallas kernels. It supports LLM and vision-language serving on TPU7x (Ironwood), including tensor and expert parallelism across hosts. SGL-JAX provides the JAX-based TPU serving path.

See the [Cookbook](https://cookbook.sglang.io/) and platform guides for model compatibility and setup.

## SGL Ecosystem

| Area | Projects | Purpose |
| --- | --- | --- |
| Diffusion | [SGLang Diffusion](https://docs.sglang.io/docs/sglang-diffusion/installation) | Built into SGLang for image, video, audio, and action generation. |
| Audio | [SGLang Omni](https://github.com/sgl-project/sglang-omni) | Audio model serving for text-to-speech (TTS) and automatic speech recognition (ASR). |
| Speculative Decoding | [SpecForge](https://github.com/sgl-project/SpecForge) | Train draft models for speculativ
