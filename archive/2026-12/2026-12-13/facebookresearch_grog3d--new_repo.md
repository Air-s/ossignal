# facebookresearch/grog3d

来源: https://github.com/facebookresearch/grog3d

---

Official pytorch implementation of "Grog3D: 3D Grounded Generation of Complete Scenes from Sparse Views"

## README 摘录

# Grog3D: 3D Grounded Generation of Complete Scenes from Sparse Views

[Chinmay Talegaonkar](https://chinmay0301.github.io)<sup>1,2*</sup> · [Roman Shapovalov](https://shapovalov.ro/)<sup>1</sup> · [Andrea Vedaldi](https://www.robots.ox.ac.uk/~vedaldi/)<sup>1</sup> · [Tom Monnier](https://tmonnier.com/)<sup>1</sup>

<sup>1</sup>Reality Labs, Meta · <sup>2</sup>UC San Diego<br>
<sup>*</sup>Work done during an internship at Meta

<p align="center">
  <a href="https://arxiv.org/abs/2612.16782"><img src="https://img.shields.io/badge/arXiv-Paper-b31b1b?logo=arxiv&logoColor=white" alt="Paper"></a>
  <a href="https://chinmay0301.github.io/grog3d/"><img src="https://img.shields.io/badge/Project-Page-6b8e23?logo=googlechrome&logoColor=white" alt="Project page"></a>
  <a href="https://huggingface.co/facebook/grog3d"><img src="https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Model-ffc107" alt="Model weights on Hugging Face"></a>
  <a href="https://huggingface.co/spaces/facebook/grog3d"><img src="https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Demo-ff9d00" alt="Demo on Hugging Face Spaces"></a>
</p>

<p align="center">
  <img src="assets/teaser_fern.gif" width="640" alt="Fern: four input views, the Grog3D mesh next to VGGT-Ω's points">
  <br>
  <em>Four unposed views of the fern scene (left). VGGT-Ω's points (right) leave holes; Grog3D
  turns them into a complete scene mesh (shaded by normals).</em>
</p>

Grog3D grounds a 3D generator in the points of a feed-forward reconstructor, turning one or
more unposed images into a complete scene mesh. This repository contains the inference code
and the released model.

## Abstract

Reconstructing a complete 3D scene from images requires recovering what is visible and
inferring what is not. Feed-forward reconstructors recover visible parts but leave holes,
whereas image-to-3D generators can infer missing geometry but mostly target single objects in
single images. We bridge the two with Grog3D, which grounds a 3D generator in the points
predicted by a feed-forward reconstructor, turning one or more unposed images into a complete,
textured scene mesh. We build on voxel-based generation, introducing a point-to-voxel encoder
that aggregates fine geometric details from the points in a voxel, at a cost linear in the
number of voxels. We correct the generator's object-centric bias through reconstructor-aligned
data preparation while training, eliminating the need for inference-time heuristics, and also
improving generalizability. Trained only on synthetic data, Grog3D generalizes to real indoor
and outdoor captures, achieving the best F1 on SCRREAM, ScanNet++, and Tanks & Temples in
sparse multi-view reconstruction.

## Method

<p align="center">
  <img src="assets/method.jpg" width="900" alt="Grog3D pipeline">
</p>

VGGT-Ω turns the input images into points and cameras. The points condition a voxel-based 3D
generator (TRELLIS.2) through a **point-to-voxel encoder**: L<sub>E</sub> blocks of local
cross-attention (Local-XAttn) and FFN, whose output passes through an FFN and is added to the
generator's noisy voxel tokens. DINOv3 image features and camera embeddings enter through the
cross-attention of the L<sub>G</sub> DiT blocks. The frozen TRELLIS.2 decoder outputs the scene
mesh.

At inference, a sparse-structure (SS) flow model samples which voxels are occupied, a geometry
(Geo) flow model samples their surface latents, and the TRELLIS.2 decoder extracts the mesh,
which is then repaired. Optionally, a texture flow model samples PBR materials on the repaired
mesh, which are baked into a textured GLB.

## Installation

Requirements: Linux x86_64, an NVIDIA GPU with at least 48 GB memory (tested on H100,
A100, and A40 GPUs) for inference, and conda. The environment installs its own CUDA 12.8 toolkit, so no system CUDA is needed.

```bash
git clone https://github.com/facebookresearch/grog3d.git   # TODO: final repository URL
cd grog3d
conda env create -f environment.yml   # Python 3.11, PyTorch 2.8.0 (CUDA 12.8), xformers, nvcc 12.8
conda activate grog3d
bash install.sh                       # builds flash-attn, nvdiffrast, the vendored CUDA extensions, grog3d
```

`install.sh` compiles for the GPUs it can see (set `TORCH_CUDA_ARCH_LIST`, e.g. `"9.0"`, to
override) and ends by printing `grog3d environment OK`. Compiling flash-attn takes several
minutes (about 6 with 96 parallel jobs; set `MAX_JOBS` to limit memory use). See [docs/USAGE.md](docs/USAGE.md#installation-options) for its options.

### Weights

All the weights grog3d needs are in one Hugging Face repository,
[facebook/grog3d](https://huggingface.co/facebook/grog3d). Download it into the default
weights directory, `~/.cache/grog3d` (about 25 GB):

```bash
hf download facebook/grog3d --local-dir ~/.cache/grog3d
```

`example.py` (below) does this download for you on first use. To keep the weights
elsewhere, download them there and point grog3d at that directory, either with an
environment variable or per co
