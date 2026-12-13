# facebookresearch/surround

来源: https://github.com/facebookresearch/surround

---

Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning

## README 摘录

<div align="center">

<img src="docs/assets/surround_title.png#gh-light-mode-only" width="320" alt="Surround">
<img src="docs/assets/surround_title_dark.png#gh-dark-mode-only" width="320" alt="Surround">

<h3>Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning</h3>

<a href="https://facebookresearch.github.io/surround/assets/surround.pdf"><img src="https://img.shields.io/badge/Paper-PDF-b31b1b" alt="Paper (PDF)"></a>
<a href="https://facebookresearch.github.io/surround/"><img src="https://img.shields.io/badge/Project_Page-Surround-007ec6" alt="Project Page"></a>
<a href="https://huggingface.co/facebook/surround"><img src="https://img.shields.io/badge/Hugging_Face-Weights-orange?logo=huggingface" alt="Hugging Face Weights"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/License-FAIR_Noncommercial-80b918" alt="License: FAIR Noncommercial Research"></a>

<p>
  <a href="https://kvuong2711.github.io/">Khiem Vuong</a><sup><img src="docs/assets/affiliations/cmu.png" alt="Carnegie Mellon University" height="10"><img src="docs/assets/affiliations/meta.svg" alt="Meta" height="10"></sup> &nbsp;&nbsp;&nbsp; <a href="https://nik-v9.github.io/">Nikhil Keetha</a><sup><img src="docs/assets/affiliations/cmu.png" alt="Carnegie Mellon University" height="10"><img src="docs/assets/affiliations/meta.svg" alt="Meta" height="10"></sup> &nbsp;&nbsp;&nbsp; <a href="https://demuc.de/">Johannes Schönberger</a><sup><img src="docs/assets/affiliations/meta.svg" alt="Meta" height="10"></sup> &nbsp;&nbsp;&nbsp; <a href="https://scholar.google.com/citations?user=f-4YHeMAAAAJ">Lorenzo Bertoni</a><sup><img src="docs/assets/affiliations/meta.svg" alt="Meta" height="10"></sup> &nbsp;&nbsp;&nbsp; <a href="https://richardt.name/">Christian Richardt</a><sup><img src="docs/assets/affiliations/meta.svg" alt="Meta" height="10"></sup> <br>
  <a href="https://scholar.google.com/citations?user=484sccEAAAAJ">Samuel Rota Bulò</a><sup><img src="docs/assets/affiliations/meta.svg" alt="Meta" height="10"></sup> &nbsp;&nbsp;&nbsp; <a href="https://www.cs.cmu.edu/~deva/">Deva Ramanan</a><sup><img src="docs/assets/affiliations/cmu.png" alt="Carnegie Mellon University" height="10"></sup> &nbsp;&nbsp;&nbsp; <a href="https://www.cs.cmu.edu/~srinivas/">Srinivasa Narasimhan</a><sup><img src="docs/assets/affiliations/cmu.png" alt="Carnegie Mellon University" height="10"></sup> &nbsp;&nbsp;&nbsp; <a href="https://scholar.google.com/citations?user=CxbDDRMAAAAJ">Peter Kontschieder</a><sup><img src="docs/assets/affiliations/meta.svg" alt="Meta" height="10"></sup> &nbsp;&nbsp;&nbsp; <a href="https://phogzone.com/">Peter Hedman</a><sup><img src="docs/assets/affiliations/meta.svg" alt="Meta" height="10"></sup>
</p>

<p><img src="docs/assets/affiliations/cmu.png" alt="Carnegie Mellon University" height="14"> Carnegie Mellon University &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <img src="docs/assets/affiliations/meta.svg" alt="Meta" height="14"> Meta Reality Labs</p>


</div>

---

## Overview

From one or more perspective images, **Surround** generates camera-controllable
360° video of the scene, by fine-tuning a video diffusion model conditioned on
panoramic point-cloud renders for geometry/camera and on the input images for
appearance.

- **Sparse input images in, 360° video out.** Give a few input images of a scene and a camera path; Surround generates the
  full equirectangular video along the path.
- **Persistent 3D conditioning.** We render a point cloud of the input images into panoramas along the camera path,
  which serve as camera control and convey the rough geometry of the scene. The renders lack appearance detail, so we
  individually encode each input image into the “prefix” context of the model, to provide the details and correct the
  point-cloud errors from 3D reconstruction.
- **Bidirectional and autoregressive.** 40-step bidirectional models at 960p and 1440p, and 4-step distilled
  autoregressive models that generate the video block by block.

---

## Installation

```bash
git clone https://github.com/facebookresearch/surround.git
cd surround
micromamba create -n surround -c conda-forge python=3.13 ffmpeg -y
micromamba activate surround
python -m pip install -r requirements/cu130.txt    # PyTorch 2.10 for CUDA 13.0; requirements/cu128.txt for CUDA 12.8
python -m pip install -e third_party/cosmos-framework -e ".[tools]"
```

The `tools` extra adds [MapAnything](https://github.com/facebookresearch/map-anything) and the point-cloud renderer,
which turn input images into the 3D conditioning. See [docs/installation.md](docs/installation.md) for CUDA versions,
attention kernels and Hugging Face access.

<a id="checkpoint"></a>
## Checkpoint

The four checkpoints are on [Hugging Face (`facebook/surround`)](https://huggingface.co/facebook/surround)
(after accepting the FAIR Noncommercial Research License and logging in with `hf auth login`). Each folder holds the
weights (`model.safetensors`) and their configuration 
