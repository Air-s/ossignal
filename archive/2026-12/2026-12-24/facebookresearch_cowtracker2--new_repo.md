# facebookresearch/cowtracker2

来源: https://github.com/facebookresearch/cowtracker2

---

CoWTracker2 Motion-Aware Sparse Point Tracking by Warping

## README 摘录

<div align="center">

<h1>CoWTracker2: Motion-Aware Sparse Point Tracking by Warping</h1>

**Zihang Lai**<sup>1,2</sup> &nbsp; **Tom Monnier**<sup>2</sup> &nbsp; **Andrea Vedaldi**<sup>1,2</sup>

<sup>1</sup>Visual Geometry Group, University of Oxford &nbsp;&nbsp; <sup>2</sup>Meta

[![arXiv](https://img.shields.io/badge/arXiv-2612.37752-b31b1b.svg)](https://arxiv.org/abs/2612.37752)
[![Project Page](https://img.shields.io/badge/Project-Page-green)](https://facebookresearch.github.io/cowtracker2/)
[![Hugging Face Model](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Model-yellow)](https://huggingface.co/facebook/cowtracker2)
[![Hugging Face Space](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Demo-blue)](https://huggingface.co/spaces/facebook/cowtracker2)

*Track any point at its exact position — and know whether it moves in 3D.*

<img src="assets/banner.jpg" width="100%" alt="CoWTracker2">

</div>

CoWTracker2 builds on [CoWTracker](https://github.com/facebookresearch/cowtracker) ([paper](https://arxiv.org/abs/2602.04877), [project page](https://cowtracker.github.io/)), extending dense warping-based tracking to sparse arbitrary-point tracking and 3D motion-state prediction. It tracks any set of query points through a video, forward and backward from any frame, at their exact sub-pixel positions. For every point and frame it predicts the 2D position, visibility, confidence, and the **motion state**: whether the point has moved in the 3D world since the query frame.

## Overview

Feature warping has recently emerged as an alternative to correlation volumes for dense point tracking. CoWTracker2 ports warping to *sparse* tracking:

- **Sparse warping.** For each query point, the features of every frame are sampled at the current estimate of the point and compared with the feature at the query location by a point-time transformer, which refines the estimate iteratively. There is no correlation volume and no dense grid, so nothing quantizes the prediction.
- **Support points.** The transformer attends across the points of a frame. Query points are tracked together with support points on a grid around them, which restores the local context that sparse tracking loses.
- **Motion state.** Because warping preserves the raw features, the same network separates the apparent motion of a point (caused by the camera) from its physical motion with a single additional linear layer.

## Benchmarks

The table below shows how CoWTracker2 compares with CoWTracker and other leading methods across 2D tracking, 3D tracking, and dynamic camera pose estimation:

<p align="center"><img src="assets/summary_table.png" width="100%" alt="CoWTracker2, CoWTracker and other methods on 2D tracking, 3D tracking and dynamic camera pose"></p>

<p align="center"><sub>Per-dataset breakdowns are in <a href="#detailed-results">Detailed Results</a>.</sub></p>

## Tracking with CoWTracker2

For every query point and every frame, CoWTracker2 predicts a sub-pixel position, a visibility, a confidence and a 3D motion state. This makes it useful well beyond 2D tracking:

- **Point tracking.** Track a grid or any points you pick, forward and backward from any frame, at their exact sub-pixel positions.
- **3D motion flag.** Predicts a per-point motion flag that tells points moving in the 3D world apart from points that only appear to move because the camera does.
- **3D tracking and camera pose (applications).** Lift the 2D tracks with the depth of a reconstruction model for 3D point tracking, or pass the static points to bundle adjustment to recover camera poses in dynamic scenes.

<div align="center">

<table>
  <tr>
    <td align="center"><img src="assets/teaser_rgb_1.gif" width="400" alt="Point tracks on a snowboarder"><br><sub>Point tracks: snowboarder</sub></td>
    <td align="center"><img src="assets/teaser_rgb_2.gif" width="400" alt="Point tracks on a racing car"><br><sub>Point tracks: racing car (Lightspeed)</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="assets/teaser_motion_1.gif" width="400" alt="Motion state on a girl and her dog"><br><sub>3D motion state: girl and dog (Spring)</sub></td>
    <td align="center"><img src="assets/teaser_motion_2.gif" width="400" alt="Motion state on racing cars at night"><br><sub>3D motion state: night race</sub></td>
  </tr>
</table>

<sub>Top: rainbow = points on the objects, white = background points. Bottom: white = static, orange = moving in 3D.</sub>

</div>

## Installation

```bash
git clone https://github.com/facebookresearch/cowtracker2.git
cd cowtracker2
pip install -e .            # the model and the Python API
pip install -e ".[demo]"    # plus the Gradio demo
```

Requirements: Python 3.10+, PyTorch 2.3+ with a CUDA GPU (tested with PyTorch 2.15 and timm 1.0.31), and `ffmpeg` on the `PATH` to write videos. Tracking a 100-frame video uses about 20 GB of GPU memory.

### Model weights

The weights are a single file, `cowtracker2.safetensors` (3.9 GB, float32), hoste
