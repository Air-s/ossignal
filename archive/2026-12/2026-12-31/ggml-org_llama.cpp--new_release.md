# ggml-org/llama.cpp 发布 v1.3.0

来源: https://github.com/ggml-org/llama.cpp/releases/tag/v1.3.0

---

## Overview

llama.cpp v1.3.0 adds Aion Instruct, Quark, Mistral NemoChonk Nano/Flash, GLM-5.4, MiniCPM-o 5.5, Granite Docling V2, Glimmer 1.5 and HY4 Flash DFly2 support, expands MoE caching with a disk-backed host tier, warmup and automatic fitting, and adds BF16 activations, sparse-KV offload and persistent server prompt caching. It also introduces service-backed `llama serve`, shared-prefix/preemption scheduling, new multimodal and server APIs, a dedicated pre-tokenizer regex engine, broader Jinja/chat parser updates and Llama Chat voice/MCP/settings improvements, with ggml updated to v1.4.0.

### Highlights

- Replace `std::regex` with a dedicated BPE pre-tokenizer engine for Unicode support and fewer HF mismatches ([#35021](https://github.com/ggml-org/llama.cpp/pull/35021))

### API changes

- `llama.h`: add BF16 activation, host MoE-cache and sparse-KV offload context parameters ([#33975](https://github.com/ggml-org/llama.cpp/pull/33975), [#33248](https://github.com/ggml-org/llama.cpp/pull/33248), [#34174](https://github.com/ggml-org/llama.cpp/pull/34174))
- `llama.h`: add `llama_model_n_embd_nextn()` and delta-KL quantization probe metadata ([#34462](https://github.com/ggml-org/llama.cpp/pull/34462), [#33794](https://github.com/ggml-org/llama.cpp/pull/33794))
- `mtmd.h`: add Muse Glimmer video template, `mtmd_batch_clear()` and `mtmd_batch_transfer_output()` ([#35153](https://github.com/ggml-org/llama.cpp/pull/35153), [#35055](https://github.com/ggml-org/llama.cpp/pull/35055))
- server: add disk-cache, unified-KV preemption and tool-choice prompt-hint options ([#32303](https://github.com/ggml-org/llama.cpp/pull/32303), [#33562](https://github.com/ggml-org/llama.cpp/pull/33562), [#33394](https://github.com/ggml-org/llama.cpp/pull/33394))
- server: add pool-span embeddings by token/byte position and typed d1 request options ([#34451](https://github.com/ggml-org/llama.cpp/pull/34451), [#33987](https://github.com/ggml-org/llama.cpp/pull/33987))
- server: service mode backs `llama serve`, with log-stream leases and `check_router_options` ([#34350](https://github.com/ggml-org/llama.cpp/pull/34350), [#35585](https://github.com/ggml-org/llama.cpp/pull/35585))

### New models

- Add Microsoft Aion Instruct and Relic-Y2K-20B-Chat via the Aion architecture ([#34205](https://github.com/ggml-org/llama.cpp/pull/34205), [#35159](https://github.com/ggml-org/llama.cpp/pull/35159))
- Add Quark hybrid models with local SWA/short-conv and global attention layers ([#34041](https://github.com/ggml-org/llama.cpp/pull/34041))
- Add Mistral NemoChonk Nano/Flash with vision, DSA, built-in MTP and recurrent rollback ([#35028](https://github.com/ggml-org/llama.cpp/pull/35028), [#35052](https://github.com/ggml-org/llama.cpp/pull/35052), [#35206](https://github.com/ggml-org/llama.cpp/pull/35206))
- Add native DFly2 drafting for HY4 Flash, sharing target embeddings/head/MLA rows ([#35929](https://github.com/ggml-org/llama.cpp/pull/35929))
- Add G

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

[v1.0.0](https://huggingface.co/blog/ggml-org/llama-cpp-v1) / [ggml](https://github.com/ggml-org/ggml) / [ops](https://github.com/ggml-org/llama.cpp/blob/master/docs/ops.md) / [maintainer PRs](https://github.com/ggml-org/llama.cpp/pulls?q=is%3Apr%20is%3Aopen%20draft%3AFalse%20(author%3Asanmai%20OR%20author%3Argerganov%20OR%20author%3AKitaitiMakoto%20OR%20author%3Adanbev%20OR%20author%3Aaldehir%20OR%20author%3Amax-krasnyansky%20OR%20author%3ACISC%20OR%20author%3Aggerganov%20OR%20author%3Aam17an%20OR%20author%3Ajhen0409%20OR%20author%3Abartowski1182%20OR%20author%3Anikwen%20OR%20author%3Ahipudding%20OR%20author%3Aravi9%20OR%20author%3AServeurpersoCom%20OR%20author%3Athelittlefireman%20OR%20author%3Apwilkin%20OR%20author%3Areeselevine%20OR%20author%3Angxson%20OR%20author%3Ajeffbolznv%20OR%20author%3Amarty1885%20OR%20author%3A0cc4m%20OR%20author%3ATitaniumtown%20OR%20author%3Aangt%20OR%20author%3AIMbackK%20OR%20author%3Aarthw%20OR%20author%3AJohannesGaessler%20OR%20author%3AORippler%20OR%20author%3Aruixiang63%20OR%20author%3Axctan%20OR%20author%3AmasterFoad%20OR%20author%3Aallozaur%20OR%20author%3AAndreas-Krebbel%20OR%20author%3Ayomaytk%20OR%20author%3Aaendk%20OR%20author%3Awine99%20OR%20author%3Agaugarg-nv%20OR%20author%3Ataronaeo%20OR%20author%3Aforforever73%20OR%20author%3Achaxu01%20OR%20author%3Alhez%20OR%20author%3AAlekseiNikiforovIBM%20OR%20author%3Anetrunnereve%20OR%20author%3Afairydreaming%20OR%20author%3Aynankani%20OR%20author%3Aanujj%20OR%20author%3AAaronStGeorge%20OR%20author%3Aanavp-nvidia%20OR%20author%3AGeramy%20OR%20author%3Atboinovski1%20OR%20author%3Awanghqc)%20sort%3Aupdated-desc) / [dev stats](https://github.com/ggml-org/llama.cpp-dev) / [lib llama API](https://github.com/ggml-org/llama.cpp/issues/9289) / [llama-server REST API](https://github.com/ggml-org/llama.cpp/issues/9291)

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
- [Build on Android](docs
