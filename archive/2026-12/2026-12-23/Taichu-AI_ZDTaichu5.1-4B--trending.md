# Taichu-AI/ZDTaichu5.1-4B

来源: https://github.com/Taichu-AI/ZDTaichu5.1-4B

---

ZDTaichu5.1-4B: A Multimodal Foundation Model for Physical World Understanding and Long-Horizon Embodied Action

## README 摘录

<div align="center">

<img src="assets/taichu-logo.png" width="76" alt="ZDTaichu Logo" />

# ZDTaichu5.1-4B

**A Multimodal Foundation Model for Physical World Understanding and Long-Horizon Embodied Action**

<p>
  <a href="https://taichu-ai.github.io/ZDTaichu5.1-4B"><img src="https://img.shields.io/badge/Blog-Project%20Page-2563EB?style=flat-square" alt="Blog"></a>
  <a href="https://huggingface.co/TaichuAI/ZDTaichu5.1-4B"><img src="https://img.shields.io/badge/HuggingFace-Model-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="HF Model"></a>
  <a href="https://modelscope.cn/models/TaichuAI/ZDTaichu5.1-4B"><img src="https://img.shields.io/badge/ModelScope-Model-624AFF?style=flat-square" alt="MS Model"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-green?style=flat-square" alt="License"></a>
</p>
<p>
  <a href="https://huggingface.co/datasets/TaichuAI/ZDTaichu5.1-RUA-SFT"><img src="https://img.shields.io/badge/HF%20Dataset-RUA--SFT-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="HF SFT Data"></a>
  <a href="https://modelscope.cn/datasets/TaichuAI/ZDTaichu5.1-RUA-SFT"><img src="https://img.shields.io/badge/MS%20Dataset-RUA--SFT-624AFF?style=flat-square" alt="MS SFT Data"></a>
  <a href="https://huggingface.co/datasets/TaichuAI/ZDTaichu5.1-RUA-RL"><img src="https://img.shields.io/badge/HF%20Dataset-RUA--RL-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="HF RL Data"></a>
  <a href="https://modelscope.cn/datasets/TaichuAI/ZDTaichu5.1-RUA-RL"><img src="https://img.shields.io/badge/MS%20Dataset-RUA--RL-624AFF?style=flat-square" alt="MS RL Data"></a>
</p>

<p>
  <b>English</b> &ensp;|&ensp; <a href="README_CN.md">简体中文</a>
</p>

<p>
  <a href="#overview">Overview</a> &bull;
  <a href="#architecture--core-technologies">Architecture &amp; Tech</a> &bull;
  <a href="#benchmark-results">Benchmarks</a> &bull;
  <a href="#real-world-deployment">Real-World Demos</a> &bull;
  <a href="#open-source-ecosystem">Ecosystem</a> &bull;
  <a href="#quick-start">Quick Start</a> &bull;
  <a href="#citation">Citation</a>
</p>

</div>

---

## News

- **[2026-12]** We open-source **ZDTaichu5.1-4B** along with its complete end-to-end embodied AI stack: 4B model weights ([Hugging Face](https://huggingface.co/TaichuAI/ZDTaichu5.1-4B) / [ModelScope](https://modelscope.cn/models/TaichuAI/ZDTaichu5.1-4B)), full-parameter SFT & asynchronous online RL training pipelines, 4-suite simulation evaluation harnesses, selected **24,607** turn-reviewed RUA SFT trajectories, **11,891** online RL dataset entries, and benchmark results & real-robot demos on the [Project Blog](https://taichu-ai.github.io/ZDTaichu5.1-4B).

---

## Overview

**ZDTaichu5.1-4B** is an open-source 4-billion-parameter multimodal foundation model engineered for **physical world understanding** and **long-horizon embodied action**. Pairing a **Qwen3.5-4B** language decoder with a dynamic-resolution **C-RADIOv4-H** vision encoder, a single compact 4B model accepts text, single/multi-view images, and video to generate natural-language reasoning, structured action plans, and executable Python robot-control programs.

Through the unified **PyRUA** execution harness, one 4B weight set seamlessly invokes vision-language-action (VLA) tools or performs **Direct EEF Control**—bridging four major simulation suites (**LIBERO-PRO**, **RoboTwin 2.0**, **RoboCasa365**, **RoboDojo**) and real-world robots.

### Core Capabilities

- **Multi-View Spatial Reasoning**: Estimates 3D object poses across viewpoints and tracks geometric state transitions over video.
- **Long-Horizon Planning & Closed-Loop Recovery**: Decomposes complex instructions into subgoals, tracks progress, verifies outcomes after each step, and replans upon execution errors.
- **Sim-to-Real Dual-Arm Control**: One 4B model spans four distinct simulation suites and physical dual-arm robots with parallel grippers or dexterous hands.
- **Preserved General Multimodal & OCR Intelligence**: Maintains strong visual math, diagram comprehension, real-world VQA, and OCR capabilities alongside embodied control.

### Headline Results at 4B Scale

| Dimension | Headline Score | Key Takeaway |
| :--- | :--- | :--- |
| **LIBERO-PRO Manipulation** | **85.00%** (With VLA) / **83.10%** (Direct EEF Control) | 4B approaches `GPT-6 Astra` (88.00%); under Direct EEF Control surpasses `GPT-6 Astra` (82.00%) and 27B `Fast RUA-27B*` across all 4 suites |
| **General & Spatial Vision (14 Benchmarks)** | **71.06** overall mean (**+15.63** spatial lead) | Outscores `Qwen3.5-4B` on **13/14** tasks; surpasses `Gemma-4-31B` (66.13), `ZDTaichu5.0-9B` (69.36), `GPT-6-Luna` (69.27), and `Gemini-4-Hydrogen` (70.02) |
| **Embodied Model Comparison (5 Benchmarks)** | **64.57** mean (**Rank #1**) | Leads `Cosmos3 Nano` (+3.05) and 7B–8B embodied foundation models (`ACE-Brain-0.5`, `Embodied-R1.5`, `RoboBrain 2.5`, `MiMo Embodied`) |
| **RoboDojo Specialist** | **38.77** score (**34
