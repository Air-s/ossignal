# pytorch/pytorch 发布 v2.16.0

来源: https://github.com/pytorch/pytorch/releases/tag/v2.16.0

---

# PyTorch 2.16.0 Release Notes

- [Highlights](#highlights)
- [Backwards Incompatible Changes](#backwards-incompatible-changes)
- [Deprecations](#deprecations)
- [New Features](#new-features)
- [Improvements](#improvements)
- [Bug fixes](#bug-fixes)
- [Performance](#performance)
- [Security](#security)
- [Developers](#developers)

# Highlights

- **Deprecated TorchScript frontend APIs are removed:** `torch.jit.script`, `trace`, `load`, `save`, `freeze` and related APIs, and `torch.load` of TorchScript archives, now raise errors; migrate to `torch.export`, `torch.compile` or ExecuTorch, as appropriate (#203621)
- **`torch.compiler.precompile` captures whole programs:** `DynamoTracer` is the default, so a capture can span graph breaks, shape-dependent branches and multiple calls, and serving can run with no compilation at all (#198138, #198217, #198953)
- **C++ FakeTensor (opt-in)** speeds up the FakeTensor work behind `torch.compile` and `torch.export` by about 22x per operator and reduces compile time by up to 30%; set `torch._dynamo.config.use_cpp_fake_tensor = True` or `CPP_FAKETENSOR=1`, with no code changes (#203092, #203853, #204979, #205160)
- **Public functional collectives** in `torch.distributed.functional_collectives`, with autograd support and per-collective NCCL configuration; `torch.distributed.nn.functional` is deprecated (#200479, #194826, #200480)
- **Encrypted distributed traffic:** TCPStore rendezvous can use TLS with certificates or TLS 1.3 pre-shared keys, and NCCL TCP sockets can be encrypted with a pre-shared key (#204159, #204294, #204291)
- **Process group backends written in Python** through the new public `dist.BackendBase`, and one-sided transports gain a Mooncake backend and multi-peer endpoints (#200689, #202780, #202536)
- **CUDA graphs for AOTInductor models**, checked at compile time and run through `run_with_lazy_cuda_graphs`, plus AOTInductor, CUDA graph tree and FlexAttention support for out-of-tree accelerators (#202229, #202231, #204396, #194598)
- **Faster Apple Silicon** as attention, LSTM, FFT and normalization move to native Metal kernels (#201745, #201411)
- **Broader platform support:** CUDA 13.5 wheels alongside the default CUDA 13.2, ROCm 10.1 and 10.2 wheels, Windows CUDA wheels that use NVIDIA's PyPI runtime packages, and faster FSDP2 sharding on non-zero dimensions (#204391, #196753, #194056, #197204)

For more details about these highlighted features, you can look at the release blogpost. Below are the full release notes for this release. Backwards incompatible changes, deprecations and new features link up to three of their pull requests; every pull request in the release is listed by area in the [release notes worksheets](https://github.com/meta-pytorch/torch-release-notes/tree/main/2.16.0).

# Backwards Incompatible Changes

## JIT

### Remove the deprecated `torch.jit` frontend APIs `script`, `script_method`, `interface`, `trace`, `trace_module`, `load`, `save`, `f

## README 摘录

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github.com/pytorch/pytorch/raw/main/docs/source/_static/img/pytorch-logo-light.png" />
  <source media="(prefers-color-scheme: light)" srcset="https://github.com/pytorch/pytorch/raw/main/docs/source/_static/img/pytorch-logo-dark.png" />
  <img src="https://github.com/pytorch/pytorch/raw/main/docs/source/_static/img/pytorch-logo-dark.png" alt="PyTorch logo" />
</picture>

--------------------------------------------------------------------------------

PyTorch is a Python package that provides two high-level features:
- Tensor computation (like NumPy) with strong GPU acceleration
- Deep neural networks built on a tape-based autograd system

You can reuse your favorite Python packages such as NumPy, SciPy, and Cython to extend PyTorch when needed.

Our trunk health (Continuous Integration signals) can be found at [hud.pytorch.org](https://hud.pytorch.org/ci/pytorch/pytorch/main).

<!-- toc -->

- [More About PyTorch](#more-about-pytorch)
  - [A GPU-Ready Tensor Library](#a-gpu-ready-tensor-library)
  - [Dynamic Neural Networks: Tape-Based Autograd](#dynamic-neural-networks-tape-based-autograd)
  - [Python First](#python-first)
  - [Imperative Experiences](#imperative-experiences)
  - [Fast and Lean](#fast-and-lean)
  - [Extensions Without Pain](#extensions-without-pain)
- [Installation](#installation)
  - [Binaries](#binaries)
    - [NVIDIA Jetson Platforms](#nvidia-jetson-platforms)
  - [From Source](#from-source)
    - [Prerequisites](#prerequisites)
      - [NVIDIA CUDA Support](#nvidia-cuda-support)
      - [AMD ROCm Support](#amd-rocm-support)
      - [Intel GPU Support](#intel-gpu-support)
    - [Get the PyTorch Source](#get-the-pytorch-source)
    - [Install Dependencies](#install-dependencies)
    - [Install PyTorch](#install-pytorch)
      - [Adjust Build Options (Optional)](#adjust-build-options-optional)
  - [Docker Image](#docker-image)
    - [Using pre-built images](#using-pre-built-images)
    - [Building the image yourself](#building-the-image-yourself)
  - [Previous Versions](#previous-versions)
- [Getting Started](#getting-started)
- [Resources](#resources)
- [Communication](#communication)
- [Releases and Contributing](#releases-and-contributing)
- [The Team](#the-team)
- [License](#license)

<!-- tocstop -->

## More About PyTorch

[Learn the basics of PyTorch](https://pytorch.org/tutorials/beginner/basics/intro.html)

At a granular level, PyTorch is a library that consists of the following components:

| Component | Description |
| ---- | --- |
| [**torch**](https://pytorch.org/docs/stable/torch.html) | A Tensor library like NumPy, with strong GPU support |
| [**torch.autograd**](https://pytorch.org/docs/stable/autograd.html) | A tape-based automatic differentiation library that supports all differentiable Tensor operations in torch |
| [**torch.nn**](https://pytorch.org/docs/stable/nn.html) | A neural networks library deeply integrated with autograd designed for maximum flexibility |
| [**torch.multiprocessing**](https://pytorch.org/docs/stable/multiprocessing.html) | Python multiprocessing, but with magical memory sharing of torch Tensors across processes. Useful for data loading and Hogwild training |
| [**torch.utils**](https://pytorch.org/docs/stable/data.html) | DataLoader and other utility functions for convenience |

Usually, PyTorch is used either as:

- A replacement for NumPy to use the power of GPUs.
- A deep learning research platform that provides maximum flexibility and speed.

Elaborating Further:

### A GPU-Ready Tensor Library

If you use NumPy, then you have used Tensors (a.k.a. ndarray).

![Tensor illustration](https://github.com/pytorch/pytorch/raw/main/docs/source/_static/img/tensor_illustration.png)

PyTorch provides Tensors that can live either on the CPU or the GPU and accelerates the
computation by a huge amount.

We provide a wide variety of tensor routines to accelerate and fit your scientific computation needs
such as slicing, indexing, mathematical operations, linear algebra, reductions.
And they are fast!

### Dynamic Neural Networks: Tape-Based Autograd

PyTorch has a unique way of building neural networks: using and replaying a tape recorder.

Most frameworks such as TensorFlow, Theano, Caffe, and CNTK have a static view of the world.
One has to build a neural network and reuse the same structure again and again.
Changing the way the network behaves means that one has to start from scratch.

With PyTorch, we use a technique called reverse-mode auto-differentiation, which allows you to
change the way your network behaves arbitrarily with zero lag or overhead. Our inspiration comes
from several research papers on this topic, as well as current and past work such as
[torch-autograd](https://github.com/twitter/torch-autograd),
[autograd](https://github.com/HIPS/autograd),
[Chainer](https://chainer.org), etc.

While this technique is not unique to PyTorch, it's one of the fastest implementa
