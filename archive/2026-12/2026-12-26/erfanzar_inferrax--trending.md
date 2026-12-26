# erfanzar/inferrax

来源: https://github.com/erfanzar/inferrax

---

Independent Rust + Metal 4.1 LLM inference and serving engine for Apple Silicon — runs 95B MoE models in ~23 GiB RAM

## README 摘录

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo-dark.png">
    <img src="docs/logo-light.png" alt="Inferrax" width="360">
  </picture>
</p>

# Inferrax

Native Rust and Metal inference engine and OpenAI/Anthropic server for Apple Silicon. Reads MLX SafeTensors, pre-packed `.rax` checkpoints, and Hugging Face repos directly with no Python, MLX runtime, or `llama.cpp` dependency, and runs 95B-A7B MoE checkpoints in ~23 GiB of unified memory with zero macOS swap.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/speedup-dark.gif">
    <img src="docs/speedup-light.gif" alt="Benchmark comparison on Apple M5 Max comparing Inferrax against Apple MLX across Qwen4-35B-A3B, Mistral 5 95B-A7B throughput, peak memory footprint, and on-load quantization." width="740">
  </picture>
  <br><sub>Apple M5 Max (40-core GPU, 64 GiB, macOS 27.3, Metal 4.1). Short-prompt greedy decoding (128 output tokens), Mach <code>phys_footprint</code> peak memory. Full methodology, long-context sweeps (4K to 120K), and reproduction scripts are in <a href="BENCHMARKS.md">BENCHMARKS.md</a>.</sub>
</p>

> [!NOTE]
> Apple Silicon macOS only, inference-only. Developed and benchmarked on Apple M5 Max/Pro (Metal 4.1 NAX `tensor_ops::matmul2d`). Metal 4.0 and Metal 3.2 fallback paths (`simdgroup_matrix` batched prefill and resident GPU MoE) are tested locally via `EMLX_METAL_VERSION` and community M2 Pro reports (Issue #5); M1-M4 hardware coverage is still being hardened.

## Quick start

```bash
cargo build --release --locked

# Direct Hugging Face pull + unified serve + Ollama-style agent launcher
./target/release/inferrax --model erfanzar/Qwen4-rax --harness xerxes --cc 4 --max-model-len 131k --quant mxfp4
./target/release/inferrax launch claude   --model lmstudio-community/Qwen4-35B-A3B-MLX-4bit --max-model-len 131k --kv-cache int8
./target/release/inferrax launch codex    --model lmstudio-community/Qwen4-35B-A3B-MLX-4bit --max-model-len 131k --kv-cache int8
./target/release/inferrax launch hermes   --model lmstudio-community/Inkling-2-Mini-MLX-4bit --max-model-len 131k
./target/release/inferrax launch opencode --model ./local-model -- --continue

# Pack any local dir or HF repo into a zero-requant .rax checkpoint (single file or sharded) and push to HF Hub
./target/release/inferrax pack  /path/to/model --out ./model-mxfp4.rax --quant mxfp4
./target/release/inferrax inspect ./model-mxfp4.rax --verify
./target/release/inferrax push  ./model-mxfp4.rax your-org/model-rax --private

# Run a 95B-A7B MoE (46.55 GiB on disk) in ~23 GiB RAM on a 32-36 GiB Mac
./target/release/inferrax serve --model /path/to/Mistral-Large-5-95B-A7B \
  --quant mxfp4 --expert-cap 19g --max-model-len 131k --cc 4 --port 8085

# Serve Qwen4-35B-A3B with MXFP4 DFlash2 speculative decoding + INT8 KV cache (up to 321 tok/s)
./target/release/inferrax serve --model /path/to/lmstudio-community/Qwen4-35B-A3B-MLX-4bit \
  --draft /path/to/RadixArk/Qwen4-35B-A3B-Dflash2 --draft-format mxfp4 --kv-cache int8 --cc 4 --port 8080

# Serve Inkling-2-Mini with branching-tree DFlash2 (up to 207 tok/s, 100% bit-exact parity)
# or native 8-token DSpark/MTP (0.43 s cold boot, up to 148 tok/s via --draft /path/to/mtp.safetensors)
./target/release/inferrax serve --model /path/to/lmstudio-community/Inkling-2-Mini-MLX-4bit \
  --draft /path/to/incoai/Inkling-2-Mini-DFlash2 --draft-format mxfp8 --expert-cap 16g --port 8080

# Serve a dense BF16 checkpoint quantized on load to int8-row or nvfp4
./target/release/inferrax serve --model mlx-community/Qwen3.5-9B-MLX-bf16 --quant nvfp4 --port 8080
```

Or connect any client manually to a running server (`--config-only` writes the harness config without spawning the CLI):

```bash
ANTHROPIC_BASE_URL=http://127.0.0.1:8085 ANTHROPIC_AUTH_TOKEN=inferrax ANTHROPIC_API_KEY="" claude --model Qwen4-35B-A3B
```

### `.rax` checkpoints, Hugging Face Hub & agent harnesses

- **`.rax` pre-packed format (`pack` / `convert` / `inspect --verify`)**: stores 256-byte-aligned pre-quantized tensors (`mxfp4`, `mxfp8`, `nvfp4`, `int4`, `int8`, `bf16`, `fp16`) alongside embedded `config.json`, `tokenizer.json`, `preprocessor_config.json`, and `hadamard.json` with SHA-256 header/payload/tensor checksums. Vision towers (`visual.*`), routers, norms, and `lm_head` (under 4-bit) automatically stay native precision unless `--quant-lm-head` is passed.
- **Native Hugging Face Hub read/write (`--model org/repo[@rev][:subpath]`, `push`)**: pure-Rust TLS client (no Python `huggingface_hub` dependency) with HF-standard `~/.cache/huggingface/hub` reuse, HTTP `Range` resume, `--offline` mode, cross-origin auth-header stripping, and LFS/multipart `push` (`HF_TOKEN` or `~/.cache/huggingface/token`).
- **Ollama-style agent launchers (`launch <harness>` or `--harness <name>`)**: supports **`xerxes`**, **`hermes`**, **`claude`**, **`codex`**, and **`opencode`**. Fast-fails if the CLI binary isn't insta
