# ggml-org/llama.cpp 发布 v1.2.0

来源: https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0

---

## Overview

llama.cpp v1.2.0 adds clef-2, Cohere Transcribe 2.0, NVIDIA Nemotron 3.5 Decision 8B BF16 and DSpark drafts for Spark 2.5, renames Kolibri to Bienenelfe, and extends the MoE cache with in-graph expert lookup, pipelined direct I/O and reuse of the prefill scratch space during decode. It shares a draft context's compute buffers with its target, adds `llama-server` service mode with a `.sock` control endpoint and `llama service`, adds `--no-chat-input-special` and `/models/unload?wait=1`, moves multi-modal image decoding to Wuffs with new Reverb, Phonon and Fish Audio TTS models, reworks Llama Chat (MCP as a built-in extension, sidebar and settings redesign, tool permission modes, auto-compaction, Hugging Face sign-in), and updates `ggml` to v1.3.0.

### API changes

- llama.h: add `llama_model_n_layer_swa()` ([#33578](https://github.com/ggml-org/llama.cpp/pull/33578))
- llama.h: `llama_detokenize()` returns `INT32_MIN` when the result overflows `int32_t` ([#33802](https://github.com/ggml-org/llama.cpp/pull/33802))
- mtmd.h: add `MTMD_GEN_AUDIO_TYPE_REVERB` ([#34638](https://github.com/ggml-org/llama.cpp/pull/34638))
- server: add service mode with `--service-sock`, `llama service` commands and `/service/*` routes ([#31489](https://github.com/ggml-org/llama.cpp/pull/31489))
- server: add `--chat-input-special`/`--no-chat-input-special` ([#32033](https://github.com/ggml-org/llama.cpp/pull/32033))
- server: add `/models/unload?wait=1`, and make service mode respect `--models-max`/`--models-memory-margin` ([#34351](https://github.com/ggml-org/llama.cpp/pull/34351), [#34328](https://github.com/ggml-org/llama.cpp/pull/34328))
- server: reject RANK pooling on `/embeddings` and `/v1/embeddings` ([#30068](https://github.com/ggml-org/llama.cpp/pull/30068))
- server: `/v1/responses` reports limit stops as `incomplete` and emits `function_call_arguments.done` ([#31638](https://github.com/ggml-org/llama.cpp/pull/31638))
- server: named tools for the Anthropic API and single text block normalization for prompt caching ([#33931](https://github.com/ggml-org/llama.cpp/pull/33931), [#33948](https://github.com/ggml-org/llama.cpp/pull/33948))
- server: `--ui-agent` is deprecated and ignored; browser tools and MCP work on any llama-server ([#34107](https://github.com/ggml-org/llama.cpp/pull/34107), [#34112](https://github.com/ggml-org/llama.cpp/pull/34112))

### New models

- clef-2: Cloudflare decision model on the clef graph, with a new `build_qsa_sel_no_mem` ([#34533](https://github.com/ggml-org/llama.cpp/pull/34533))
- Cohere Transcribe 2.0: encoder-decoder ASR model ([#34034](https://github.com/ggml-org/llama.cpp/pull/34034))
- NVIDIA Nemotron 3.5 Decision 8B BF16: choice, boolean and ordinal questions via `/v1/systemone` ([#33620](https://github.com/ggml-org/llama.cpp/pull/33620))
- DSpark draft support for Spark 2.5 ([#34316](https://github.com/ggml-org/llama.cpp/pull/34316))
- rename Kolibri to Bienenelfe, still accepting `LL

## README 摘录

# llama.cpp

![llama.cpp](https://raw.githubusercontent.com/ggml-org/llama-brand/refs/heads/master/logo/svg/cover/llama-cpp/cover-llama-cpp-dark.svg)

<div align="center">

<b>LLM inference in C/C++</b>

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Release](https://img.shields.io/github/v/release/ggml-org/llama.cpp?color=brightgreen)](https://github.com/ggml-org/llama.cpp/releases?q=tag:v1)
[![Nightly](https://img.shields.io/github/v/release/ggml-org/llama.cpp?label=nightly&filter=b*&color=orange)](https://github.com/ggml-org/llama.cpp/releases?q=b)
[![Server](https://img.shields.io/github/actions/workflow/status/ggml-org/llama.cpp/server.yml?label=Server)](https://github.com/ggml-org/llama.cpp/actions/workflows/server.yml)
[![Docker](https://img.shields.io/github/actions/workflow/status/ggml-org/llama.cpp/docker.yml?label=Docker)](https://github.com/ggml-org/llama.cpp/actions/workflows/docker.yml)
[![Winget](https://img.shields.io/github/actions/workflow/status/ggml-org/llama.cpp/winget.yml?label=Winget)](https://github.com/ggml-org/llama.cpp/actions/workflows/winget.yml)

[v1.0.0](https://huggingface.co/blog/ggml-org/llama-cpp-v1) / [ggml](https://github.com/ggml-org/ggml) / [ops](https://github.com/ggml-org/llama.cpp/blob/master/docs/ops.md) / [maintainer PRs](https://github.com/ggml-org/llama.cpp/pulls?q=is%3Apr%20is%3Aopen%20draft%3AFalse%20(author%3Asanmai%20OR%20author%3Argerganov%20OR%20author%3AKitaitiMakoto%20OR%20author%3Adanbev%20OR%20author%3Aaldehir%20OR%20author%3Amax-krasnyansky%20OR%20author%3ACISC%20OR%20author%3Aggerganov%20OR%20author%3Aam17an%20OR%20author%3Ajhen0409%20OR%20author%3Abartowski1182%20OR%20author%3Anikwen%20OR%20author%3Ahipudding%20OR%20author%3Aravi9%20OR%20author%3AServeurpersoCom%20OR%20author%3Athelittlefireman%20OR%20author%3Apwilkin%20OR%20author%3Areeselevine%20OR%20author%3Angxson%20OR%20author%3Ajeffbolznv%20OR%20author%3Amarty1885%20OR%20author%3A0cc4m%20OR%20author%3ATitaniumtown%20OR%20author%3Aangt%20OR%20author%3AIMbackK%20OR%20author%3Aarthw%20OR%20author%3AJohannesGaessler%20OR%20author%3AORippler%20OR%20author%3Aruixiang63%20OR%20author%3Axctan%20OR%20author%3AmasterFoad%20OR%20author%3Aallozaur%20OR%20author%3AAndreas-Krebbel%20OR%20author%3Ayomaytk%20OR%20author%3Aaendk%20OR%20author%3Awine99%20OR%20author%3Agaugarg-nv%20OR%20author%3Ataronaeo%20OR%20author%3Aforforever73%20OR%20author%3Achaxu01%20OR%20author%3Alhez%20OR%20author%3AAlekseiNikiforovIBM%20OR%20author%3Anetrunnereve%20OR%20author%3Afairydreaming%20OR%20author%3Aynankani%20OR%20author%3Aanujj)%20sort%3Aupdated-desc) / [dev stats](https://github.com/ggml-org/llama.cpp-dev) / [lib llama API](https://github.com/ggml-org/llama.cpp/issues/9289) / [llama-server REST API](https://github.com/ggml-org/llama.cpp/issues/9291)

</div>

## Description

The main goal of `llama.cpp` is to enable LLM (and MLLM) inference with minimal setup and state-of-the-art performance on a wide range of hardware - locally and in the cloud.

The `llama.cpp` project is built on top of the [ggml](https://github.com/ggml-org/ggml) library.

## Quick start

A few options to get `llama.cpp` installed on your machine:

```bash
# curl
curl -LsSf https://llama.app/install.sh | sh

# powershell
irm https://llama.app/install.ps1 | iex
```

- Visit https://llama.app and follow the instructions
- Run with Docker - see our [Docker documentation](docs/docker.md)
- Download pre-built binaries from the [releases page](https://github.com/ggml-org/llama.cpp/releases)
- Build from source by cloning this repository - check out [our build guide](docs/build.md)

Once installed:

```sh
# Download and run a model directly from Hugging Face
llama cli -hf ggml-org/Qwen3.5-0.8B-GGUF

# Launch OpenAI-compatible API server
llama serve -hf ggml-org/Qwen3.5-0.8B-GGUF
```

<table align="center">
    <tr>
        <td align="center" width=50%>
            <img width="1310" height="888" alt="VLM session with `llama cli`" src="https://github.com/user-attachments/assets/88726b48-1713-48aa-a525-95a02e78afc4" />
            <i>VLM session with <b>llama cli</b></i>
        </td>
        <td align="center">
            <img width="1392" height="958" alt="Llama Chat, the built-in chat app, against `llama serve` running Qwen 3.6" src="https://github.com/user-attachments/assets/b402f972-2e32-4def-8771-8d849f08cf2e" />
            <i>Llama Chat, the built-in chat app, against <b>llama serve</b></i>
        </td>
    </tr>
<table>

## Documentation

#### Tools

- [cli](tools/cli/README.md)
- [completion](tools/completion/README.md)
- [server](tools/server/README.md)
- [Text-to-speech (TTS) models](docs/multimodal/tts.md)
- [GBNF grammars](grammars/README.md)

#### Development

- [How to build](docs/build.md)
- [Running on Docker](docs/docker.md)
- [Build on Android](docs/android.md)
- [Multi-GPU usage](docs/multi-gpu.md)
- [Performance troubleshooting](docs/development/token_generation_performance_tips
