# vllm-project/vllm 发布 v0.36.0

来源: https://github.com/vllm-project/vllm/releases/tag/v0.36.0

---

# v0.36.0

## Highlights

This release features 1,055 commits from 427 contributors (107 new)!

* **New models & multimodal support**: Qwen4 MoE across NVIDIA, AMD ROCm, and Intel XPU with RedHat NVFP4 and DGX Spark recipes (#71659, #71866, #60650, #74366); Amazon-FMR Ergo on NVIDIA and AMD MI350X/MI355X with Hopper Humming MXFP4xBlockFP8, fused QK-norm/RoPE/KV-insert, and specialized decode (#71117, #71232, #72370, #72928, #72980, #73069); Molmo3 multimodal (#73788); Cohere Transcribe 2.0 and Sirocco-ASR-v1 (#73094, #71707); SigLIP2 NaFlex embeddings (#72034, #74548); Alpamayo 2 Edge (#67585); OmniEVIE-4B (#71616); Kanana-2-v-decide (#68878) and NemotronForDecision (#69723); Inkling 2 Small on ROCm (#67685); and Nemotron 3 Nano Omni on CPU (#74172).
* **Attention, KV cache & speculative decoding**: Native FP8-KV attention on Hopper SM90 via FlashAttention 4 (#63139); NVFP4 KV cache for full attention paired with FP8 for sliding-window layers (#69031); `--attention-backend CAKE` (FlashInfer Cake FMHA) (#71023); Intel XPU `XPU_ATTN` backend and Extensible KV Cache (#69588, #65280); ZAYA1.5-8B-Diffusion self-speculative decoding (#73426), standalone Cohere DSpark drafts (#73757), hierarchical LM heads (#67300), and Nemotron-3.5-Transcribe ReplaySSM (#65520); plus KV cache sizing warmup writing to the null block (#72725, #75342) and bounded-chunk eager vision tower forward for MiniMax-M3 (#77106).
* **Major NVIDIA performance wins**: GLM-5.3-Flash full specialized decode on Hopper (+11.8–12.0% E2E throughput, #70003) and grouped CuTeDSL MoE (+4.2% E2E throughput, #73101); Humming WNA16 linear replacing per-forward dequantization (1.1–3.4x E2E throughput, #69020) and replacing legacy `gptq_gemm`/`ExllamaLinearKernel` (#73517); ~3x faster exact Triton top-k/top-p sampler (#66792); Qwen4Exp skinny GEMM and hyperconnection kernels across SM80–SM121 (#71869, #71876, #72187, #73057); Nemotron Shortcut NVFP4 speedups and nonlocal expert skipping (#72056, #73933); Kimi K3 low-latency TP8×DCP8/DCP16 decode (#69998); and Qwen3 DFlash/DSpark fused QK-norm/RoPE/KV writes (#72349).
* **AMD ROCm**: ROCm 10.1 image upgraded to PyTorch 2.14 (#62530), AITER v0.1.31.post1 (#72322), `amd-kernels v20261201.00` (#70981), and DeepEP intranode combine deadlock fix (#76844); HiSparse enabled on ROCm (#60358); faster DeepSeek-V4.1-Flash mono decode with FP8 KV cache, merged K2+K1, and DSpark draft fusions (#67560, #71677, #72023); Qwen4-35B-A3B persistent FlyDSL `--monokernel` decode/MTP and fused GDN prefill (#71973, #71992, #72099); MiniMax-M3.1-Flash native `nvfp4_per_token` and NVFP4 KV/index mono decode on MI350/MI355 (#70882, #69734); and RDNA3 W4A16 WMMA prefill + RDNA INT8 `lm_head` quantization (#72089, #63402).
* **Rust frontend & API**: Anthropic `/v1/messages` and `/v1/messages/render` with disaggregated P/D forwarding and `tool_addition` (#64998, #71279, #71286, #73833); `/v1/responses/render` and client-executed tool search (#72236, #73782); native g

## README 摘录

<!-- markdownlint-disable MD001 MD041 -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/vllm-project/vllm/main/docs/assets/logos/vllm-logo-text-dark.png">
    <img alt="vLLM" src="https://raw.githubusercontent.com/vllm-project/vllm/main/docs/assets/logos/vllm-logo-text-light.png" width=55%>
  </picture>
</p>

<h3 align="center">
Easy, fast, and cheap LLM serving for everyone
</h3>

<p align="center">
| <a href="https://docs.vllm.ai"><b>Documentation</b></a> | <a href="https://blog.vllm.ai/"><b>Blog</b></a> | <a href="https://arxiv.org/abs/2309.06180"><b>Paper</b></a> | <a href="https://x.com/vllm_project"><b>Twitter/X</b></a> | <a href="https://discuss.vllm.ai"><b>User Forum</b></a> | <a href="https://slack.vllm.ai"><b>Developer Slack</b></a> |
</p>

🔥 We have built a vLLM website to help you get started with vLLM. Please visit [vllm.ai](https://vllm.ai) to learn more.
For events, please visit [vllm.ai/events](https://vllm.ai/events) to join us.

---

## About

vLLM is a fast and easy-to-use library for LLM inference and serving.

Originally developed in the [Sky Computing Lab](https://sky.cs.berkeley.edu) at UC Berkeley, vLLM has grown into one of the most active open-source AI projects built and maintained by a diverse community of many dozens of academic institutions and companies from over 2000 contributors.

vLLM is fast with:

- State-of-the-art serving throughput
- Efficient management of attention key and value memory with [**PagedAttention**](https://blog.vllm.ai/2023/06/20/vllm.html)
- Continuous batching of incoming requests, chunked prefill, prefix caching
- Fast and flexible model execution with piecewise and full CUDA/HIP graphs
- Quantization: FP8, MXFP8/MXFP4, NVFP4, INT8, INT4, GPTQ/AWQ, GGUF, compressed-tensors, ModelOpt, TorchAO, and [more](https://docs.vllm.ai/en/latest/features/quantization/index.html)
- Optimized attention kernels including FlashAttention, FlashInfer, TRTLLM-GEN, FlashMLA, and Triton
- Optimized GEMM/MoE kernels for various precisions using CUTLASS, TRTLLM-GEN, CuTeDSL
- Speculative decoding including n-gram, suffix, EAGLE, DFlash
- Automatic kernel generation and graph-level transformations using torch.compile
- Disaggregated prefill, decode, and encode

vLLM is flexible and easy to use with:

- Seamless integration with popular Hugging Face models
- High-throughput serving with various decoding algorithms, including *parallel sampling*, *beam search*, and more
- Tensor, pipeline, data, expert, and context parallelism for distributed inference
- Streaming outputs
- Generation of structured outputs using xgrammar or guidance
- Tool calling and reasoning parsers
- OpenAI-compatible API server, plus Anthropic Messages API and gRPC support
- Efficient multi-LoRA support for dense and MoE layers
- Support for NVIDIA GPUs, AMD GPUs, Intel GPUs, and x86/ARM/PowerPC CPUs. Additionally, diverse hardware plugins such as Google TPUs, Intel Gaudi, IBM Spyre, Huawei Ascend, Rebellions NPU, Apple Silicon, MetaX GPU, Iluvatar CoreX GPU, and more.

vLLM seamlessly supports 200+ model architectures on Hugging Face, including:

- Decoder-only LLMs (e.g., Llama, Qwen, Gemma)
- Mixture-of-Expert LLMs (e.g., Mixtral, DeepSeek-V3, Qwen-MoE, GPT-OSS)
- Hybrid attention and state-space models (e.g., Mamba, Qwen3.5)
- Multi-modal models (e.g., LLaVA, Qwen-VL, Pixtral)
- Embedding and retrieval models (e.g., E5-Mistral, GTE, ColBERT)
- Reward and classification models (e.g., Qwen-Math)

Find the full list of supported models [here](https://docs.vllm.ai/en/latest/models/supported_models.html).

## Getting Started

Install vLLM with [`uv`](https://docs.astral.sh/uv/) (recommended) or `pip`:

```bash
uv pip install vllm
vllm download-kernels  # precompiled kernels for faster startup
```

Or [build from source](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/index.html#build-wheel-from-source) for development.

Visit our [documentation](https://docs.vllm.ai/en/latest/) to learn more.

- [Installation](https://docs.vllm.ai/en/latest/getting_started/installation.html)
- [Quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart.html)
- [List of Supported Models](https://docs.vllm.ai/en/latest/models/supported_models.html)

## Contributing

We welcome and value any contributions and collaborations.
Please check out [Contributing to vLLM](https://docs.vllm.ai/en/latest/contributing/index.html) for how to get involved.

## Citation

If you use vLLM for your research, please cite our [paper](https://arxiv.org/abs/2309.06180):

```bibtex
@inproceedings{kwon2023efficient,
  title={Efficient Memory Management for Large Language Model Serving with PagedAttention},
  author={Woosuk Kwon and Zhuohan Li and Siyuan Zhuang and Ying Sheng and Lianmin Zheng and Cody Hao Yu and Joseph E. Gonzalez and Hao Zhang and Ion Stoica},
  booktitle={Proceedings of the ACM SIGOPS 29th Symposium on Operating Systems Principl
