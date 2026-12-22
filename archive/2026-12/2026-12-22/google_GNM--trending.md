# google/GNM

来源: https://github.com/google/GNM

---

An open ecosystem of parametric human models and perception stacks, starting with GNM Head.

## README 摘录

<h1 align="center">GNM: Generative aNthropometric Model and Ecosystem</h1>

<h3 align="center">
  [ <a href="https://google.github.io/GNM/">🌐 Project Webpage</a> ]
</h3>

![GNM Teaser Image](assets/readme/gnm_logo.png)

Welcome to the **GNM Ecosystem** repository. GNM - pronounced as genome
(/ˈdʒiː.noʊm/) in reference to the human genome - strives to be the most
accurate and complete 3D parametric human model.

3D Morphable Models (3DMMs) are widely used across computer vision, computer
graphics, and generative AI for representing human geometry and appearance. GNM
introduces a state-of-the-art family of parametric statistical human models and
its associated perception stack.

Our roadmap includes releasing a comprehensive suite of statistical models
complemented by perception and analysis technology. Our open-source release
currently includes **GNM Shape** (**GNM Head**, our high-fidelity statistical 3D
model of the human head, and a preview of **GNM Body**, our unified 3D model of
the full human body, head, and hands) and **GNM Head Prediction**, our monocular
inference and fitting suite.

The ecosystem is released under the Apache 2.0 permissive license suitable for
both non-commercial and commercial applications.

## News

  - [2026-12-21]: 🧍🏃🧘 We are proud to release a preview of the human body model! Check it out on our [webpage](https://google.github.io/GNM/body/index.html) and start building now with the [GNM Body guide](gnm/shape/README_BODY.md)!
  - [2026-12-17]: ❄️🎄 The GNM Ecosystem keeps growing just in time for the holidays! Say hello to [GNM Prediction](gnm/prediction/README.md), the very first release in our perception stack — explore it and more on our [webpage](https://google.github.io/GNM/)!
  - [2026-07-28]: Official [technical report](https://arxiv.org/abs/2607.23687) for the GNM Head released! 🚀🚀🚀

## GNM Ecosystem Packages

Here we list all the available GNM packages:

| Package | Description | Status | Teaser |
| :---: | :--- | :---: | :---: |
| **[GNM Shape](gnm/shape/README.md)** | Parametric 3D statistical human shape models covering **[GNM Head](gnm/shape/README_HEAD.md)** (head and face geometry with controllable skin, eyeballs, teeth, and tongue, plus semantic parameter sampling) and **[GNM Body (Preview)](gnm/shape/README_BODY.md)** (unified full body, head, and hands geometry with decoupled skeletal and soft-tissue identity, facial expressions, and articulated pose). Includes multi-framework backend support for **NumPy**, **JAX**, **PyTorch**, and **TensorFlow**. <br><br>*Technical report (GNM Head)*: [GNM Head: A Generative aNthropometric Model of the human head](https://arxiv.org/abs/2607.23687) | [![CI Linux](https://github.com/google/gnm/actions/workflows/ci-shape-linux.yml/badge.svg)](https://github.com/google/gnm/actions/workflows/ci-shape-linux.yml)<br>[![CI macOS](https://github.com/google/gnm/actions/workflows/ci-shape-macos.yml/badge.svg)](https://github.com/google/gnm/actions/workflows/ci-shape-macos.yml)<br>[![CI Windows](https://github.com/google/gnm/actions/workflows/ci-shape-windows.yml/badge.svg)](https://github.com/google/gnm/actions/workflows/ci-shape-windows.yml)<br>[![Lint](https://github.com/google/gnm/actions/workflows/lint.yml/badge.svg)](https://github.com/google/gnm/actions/workflows/lint.yml) | ![GNM Head teaser](gnm/shape/assets/readme/gnm_head_teaser.gif)<br>![GNM Body teaser](gnm/shape/assets/readme/gnm_body_demo.gif) |
| **[GNM Head Prediction](gnm/prediction/README.md)** | Inference and optimization suite for the GNM Ecosystem, which converts unconstrained RGB images and monocular video into expressive 3D GNM Head meshes. | [![CI Linux](https://github.com/google/gnm/actions/workflows/ci-prediction-linux.yml/badge.svg)](https://github.com/google/gnm/actions/workflows/ci-prediction-linux.yml)<br>[![CI macOS](https://github.com/google/gnm/actions/workflows/ci-prediction-macos.yml/badge.svg)](https://github.com/google/gnm/actions/workflows/ci-prediction-macos.yml)<br>[![CI Windows](https://github.com/google/gnm/actions/workflows/ci-prediction-windows.yml/badge.svg)](https://github.com/google/gnm/actions/workflows/ci-prediction-windows.yml)<br>[![Lint](https://github.com/google/gnm/actions/workflows/lint.yml/badge.svg)](https://github.com/google/gnm/actions/workflows/lint.yml) | ![GNM Prediction teaser: Input Video to 2D Landmarks, Fitted 3D GNM Head, and OpenXR Character](gnm/prediction/assets/teaser.png) |

## Repository Structure

```text
gnm/
├── gnm/
│   ├── prediction/         # GNM Head Prediction inference and optimization suite
│   └── shape/              # GNM Shape parametric 3D human model library
├── assets/readme/          # Ecosystem documentation assets
├── docs/                   # Project website (GitHub Pages)
├── conftest.py             # Pytest configuration for parsing absl flags
├── CONTRIBUTING.md         # Contribution guidelines
├── LICENSE                 # Apache 2.0 license
├── pyproject.toml          # Root package build
