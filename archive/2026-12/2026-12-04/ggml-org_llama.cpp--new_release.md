# ggml-org/llama.cpp 发布 v1.1.1

来源: https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1

---

## Overview

llama.cpp v1.1.1 adds Qwen4-35B-A3B, Amazon-FMR/Ergo (1.1T MoE), clef-omni, Apertus v1.5 text support and MiniCPM5 MoE, reworks the decision-model batch API into pool spans and attention scopes, and brings background tasks for the built-in shell tool in `llama-server` together with the matching task list in Llama Chat. It also fixes a long list of core and server issues (shared SWA cell reuse, the KV cache rotation node budget, checkpoint replay at temp 0, CORS with multiple origins), extends chat/Jinja parsing and the conversion pipeline, adds Hugging Face dataset sharing and a shared image slideshow to the UI, and updates `ggml` to v1.2.0.

### API changes

- llama-ext.h: rename `llama_batch_ext_set_decision_order()` to `llama_batch_ext_set_pool_span_type()` ([#33305](https://github.com/ggml-org/llama.cpp/pull/33305))
- llama-ext.h: add `llama_batch_ext_set_pool_span()` and `llama_get_embeddings_pool_span()` ([#33305](https://github.com/ggml-org/llama.cpp/pull/33305))
- llama-ext.h: add `llama_batch_ext_set_attn_scope()` ([#33305](https://github.com/ggml-org/llama.cpp/pull/33305))
- server: background tasks for the shell tool, with the `X-Conversation-Id` header and the `/tools/tasks` routes ([#33391](https://github.com/ggml-org/llama.cpp/pull/33391), [#33367](https://github.com/ggml-org/llama.cpp/pull/33367))
- server: accept `repetition_penalty` as an alias of `repeat_penalty` and `audio` as an alias of `files` ([#33439](https://github.com/ggml-org/llama.cpp/pull/33439), [#33354](https://github.com/ggml-org/llama.cpp/pull/33354))
- server: add `mcp_server` to `GET /tools` and timings to Anthropic `/v1/messages` responses ([#33598](https://github.com/ggml-org/llama.cpp/pull/33598), [#30244](https://github.com/ggml-org/llama.cpp/pull/30244))

### New models

- Qwen4-35B-A3B: chat template, vocabulary and parser on the Qwen4-Exp graph ([#33626](https://github.com/ggml-org/llama.cpp/pull/33626))
- Amazon-FMR/Ergo: 1.1T MoE with MXFP4 conversion ([#33485](https://github.com/ggml-org/llama.cpp/pull/33485))
- clef-omni: Cloudflare decision model on the Qwen3-Omni-MoE backbone ([#33354](https://github.com/ggml-org/llama.cpp/pull/33354))
- Apertus v1.5 8B/70B text support, including the reduced output vocabulary ([#32880](https://github.com/ggml-org/llama.cpp/pull/32880))
- MiniCPM5 MoE: gated GQA, leading dense FFN layer and routed/shared experts ([#32644](https://github.com/ggml-org/llama.cpp/pull/32644))
- DFlash2 draft head for Inkling-2-Mini ([#33073](https://github.com/ggml-org/llama.cpp/pull/33073))

### Core changes

- decision models: pool spans and attention scopes replace the decision order/group batch fields ([#33305](https://github.com/ggml-org/llama.cpp/pull/33305))
- reuse SWA cells shared by several sequences once masked for all of them, and read recurrent states in place ([#32309](https://github.com/ggml-org/llama.cpp/pull/32309), [#30139](https://github.com/ggml-org/llama.cpp/pull/30139))
- budg
