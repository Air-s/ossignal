# facebookresearch/actionmeshv2

来源: https://github.com/facebookresearch/actionmeshv2

---

A fast model to generate animated meshes or animated 3D Gaussians from video

## README 摘录

<div align="center">

<p>
<img src="https://github.com/user-attachments/assets/2fe5738a-d34c-4420-9364-17fec987bbad#gh-light-mode-only" alt="ActionMeshV2: Self-Supervised 3D Shape Factorization for Long 4D Generation">
<img src="https://github.com/user-attachments/assets/b18c4309-efbd-43f7-a28c-4ebd32185749#gh-dark-mode-only" alt="ActionMeshV2: Self-Supervised 3D Shape Factorization for Long 4D Generation">
</p>

<a href="https://rsabathier.com/">Remy Sabathier</a><sup>1,3</sup>,&nbsp;
<a href="https://d-novotny.github.io/">David Novotny</a><sup>2</sup>,&nbsp;
<a href="https://geometry.cs.ucl.ac.uk/">Niloy J. Mitra</a><sup>3</sup>,&nbsp;
<a href="https://tmonnier.com/">Tom Monnier</a><sup>1</sup>
<br>
<sup>1</sup>Meta Reality Labs&emsp;<sup>2</sup>SpAItial&emsp;<sup>3</sup>University College London

<a href="https://arxiv.org/abs/2612.29558"><img src="https://github.com/user-attachments/assets/70ec13d8-c054-4f5b-8b00-3df21f5aef7c" alt="arXiv"></a>
<a href="https://actionmeshv2.rsabathier.com/"><img src="https://github.com/user-attachments/assets/89823905-77a6-43aa-982d-3d38e1793d51" alt="Project Page"></a>
<a href="https://huggingface.co/spaces/facebook/ActionMeshV2"><img src="https://github.com/user-attachments/assets/1ba4c794-5120-4062-bb2c-f63617524380" alt="Demo"></a>

</div>

https://github.com/user-attachments/assets/80dd00be-aa39-430b-8687-d7d6345293f9

## Overview

**ActionMeshV2** animates 3D assets, as meshes or 3D Gaussians, from videos of any length:

- **Video → 4D**: generate an animated 3D asset from a video
- **{Video + 3D} → 4D**: animate your own 3D asset to follow a video

## Installation

You need an NVIDIA GPU and [PyTorch](https://pytorch.org/get-started) >= 2.4 with
torchvision, for your CUDA version.

```bash
git clone https://github.com/facebookresearch/ActionMeshV2.git
cd ActionMeshV2
git submodule update --init --recursive
pip install -r requirements.txt
pip install -e .
pip install diso --no-build-isolation
pip install gsplat --no-binary gsplat --no-build-isolation
```

The weights are downloaded from Hugging Face on first use (into its cache, or `--local_dir <folder>`):

| Model | Source |
|-------|--------|
| ActionMeshV2 (motion diffusion model; decoupler and coupler of the chosen representation) | [facebook/ActionMeshV2](https://huggingface.co/facebook/ActionMeshV2) |
| DINOv2 (video encoder) | [facebook/dinov2-large](https://huggingface.co/facebook/dinov2-large) |
| TripoSG (meshes: VAE, image-to-3D) | [VAST-AI/TripoSG](https://huggingface.co/VAST-AI/TripoSG) |
| TripoSplat (3D Gaussians only: VAE, image-to-3D, DINOv3, FLUX.2 VAE encoder) | [VAST-AI/TripoSplat](https://huggingface.co/VAST-AI/TripoSplat) |
| RMBG-1.4 (the mask of frames without alpha) | [briaai/RMBG-1.4](https://huggingface.co/briaai/RMBG-1.4) |

## Quick start

### Video → 4D

```bash
# Mesh
python inference/video_to_4d.py --input assets/alien --output output/alien
# 3D Gaussians
python inference/video_to_4d.py --input assets/robot_dance --representation gaussians --output output/robot_dance
```

### {Video + 3D} → 4D

The asset should be posed as the first frame of the video (see [Input](#input)).

```bash
# Mesh
python inference/video_to_4d.py --input assets/kangaroo --asset assets/kangaroo.glb --output output/kangaroo
# 3D Gaussians
python inference/video_to_4d.py --input assets/camel --asset assets/camel.ply --representation gaussians --output output/camel
```

> **Tip:** on a GPU with less memory, add `--low_vram` (`low_vram=True` in Python): same
> results, slower.

### Python

```python
from actionmeshv2.pipeline import ActionMeshV2
from actionmeshv2.video import BackgroundRemover, load_frames, preprocess_frames, video_fps

amv2 = ActionMeshV2.from_pretrained(representation="mesh")  # representation="gaussians" for 3D Gaussians
frames = preprocess_frames(load_frames("video.mp4"), BackgroundRemover("cuda"))
animation = amv2.animate(frames, asset="mesh.glb")  # or "gaussians.ply" for 3D Gaussians; asset=None: Video → 4D
animation.save("output/", fps=video_fps("video.mp4"))  # 3D Gaussians: animation.save("output/")
```

### Decouple / couple

The factorization on its own: decouple an asset (mesh or 3D Gaussians) into its pose and its
identity, animate the pose in any way, then couple the identity with the new poses to decode
the asset in them:

```python
from actionmeshv2.pipeline import ActionMeshV2

amv2 = ActionMeshV2.from_pretrained(representation="mesh")  # representation="gaussians" for 3D Gaussians

# asset -> pose (its 128 reference nodes) + identity
factorization = amv2.decouple("mesh.glb")  # or "gaussians.ply"
pose, identity = factorization.node_positions, factorization.identity  # (128, 3), (L, 64)

# Animate the pose: node positions (T, 128, 3) and rotations from the reference pose
# (T, 128, 3, 3), in the frame of the asset
new_positions, new_rotations = ...

# new poses + identity -> the asset in each new pose
assets = amv2.couple(factorization, new_positions, new_rotations)  # T meshes o
