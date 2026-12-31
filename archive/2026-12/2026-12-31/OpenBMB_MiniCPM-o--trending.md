# OpenBMB/MiniCPM-o

来源: https://github.com/OpenBMB/MiniCPM-o

---

See, listen, and speak while thinking and acting.

## README 摘录

<div align="center">

<a href="#minicpm-o-55"><img src="./assets/minicpmo5dot5/minicpm-o-5_5.png" alt="MiniCPM-o 5.5 · Native full-duplex omni-modal agent model, 35B-A3B MoE" width="100%"></a>

<p align="center">
  <a href="./docs/minicpm_o5dot5_en.md"><strong>MiniCPM-o 5.5</strong></a>&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-o-5_5" title="MiniCPM-o 5.5 on Hugging Face"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/huggingface_logo-noborder.svg" width="19" height="18" alt="Hugging Face"></sub></a>&ensp;<a href="https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5" title="MiniCPM-o 5.5 on ModelScope"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/modelscope_logo_padded.svg" width="25" height="18" alt="ModelScope"></sub></a>
  &emsp;
  <a href="./docs/minicpm_v4dot7_en.md"><strong>MiniCPM-V 4.7</strong></a>&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B" title="MiniCPM-V 4.7 35B-A3B on Hugging Face"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/huggingface_logo-noborder.svg" width="19" height="18" alt="Hugging Face"></sub></a>&ensp;<a href="https://modelscope.cn/models/OpenBMB/MiniCPM-V-4.7-35B-A3B" title="MiniCPM-V 4.7 35B-A3B on ModelScope"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/modelscope_logo_padded.svg" width="25" height="18" alt="ModelScope"></sub></a>
</p>
<p align="center">
  <a href="https://openbmb.cn/en/model/minicpm-o-5-5" title="MiniCPM-o 5.5 blog">Blog</a> &ensp;·&ensp;
  <a href="https://platform.modelbest.ai/playground/duplex">Try It Live</a> &ensp;·&ensp;
  <a href="https://platform.modelbest.ai/console/docs/api/o5_5">API</a> &ensp;·&ensp;
  <a href="https://github.com/openbmb/llama.cpp-omni/blob/main/docs/SKILL.md" title="Deploy MiniCPM-o 5.5 with llama.cpp-omni on Apple Silicon">SKILL</a> &ensp;·&ensp;
  <a href="https://openbmb.cn/en/application/cpm-o-desktop" title="CPM-o Desktop">Desktop APP</a> &ensp;|&ensp; <a href="./README_zh.md">中文</a>
</p>

</div>

## News
- **2026-12-29** 🔥🔥🔥 We open source **MiniCPM-o 5.5**. The blog, model weights, and deployment guides are now available! [See released resources](#quick-start).
- **2026-12-23** 📢📢📢 We release **MiniCPM-o 5.5 API**, the world's first native full-duplex omni-modal agent model that can listen, watch and speak while thinking and acting. Try MiniCPM-o 5.5 on the **[Official Platform](https://platform.modelbest.ai/playground/duplex)** or follow the **[API Guide](https://platform.modelbest.ai/console/docs/api/o5_5)** to integrate it into your application.

## MiniCPM-o 5.5

MiniCPM-o 5.5 is the world's first **native full-duplex omni-modal agent model**. Built on a **35B-A3B MoE** architecture, it extends full-duplex interaction from conversation to autonomous action. It continuously processes live video and audio while speaking, reasoning, and calling tools.

### Highlights

- **🛠️ Native full-duplex omni-modal tool calling:** With **OmniAgent-Flow**, MiniCPM-o 5.5 uses time-division multiplexing (TDM) to interleave live video, audio, speech, reasoning, and tool calls on one timeline. It **keeps watching and conversing while tools run**, adapting immediately to user barge-in or intent changes.

- **🏆 Open-source full-duplex omni-modal SOTA:** MiniCPM-o 5.5 achieves **SOTA among sub-100B omni-modal models**. It scores **76.6** on **Omni-StreamingEval**, **86.4** on **FDB v1.5**, and **60.0** on **FDB v3**, surpassing Doubao-Seed-Realtime-1.0 (61.5), GPT-Live-1 (80.1), and Gemini 4 Live (59.0). It also delivers the strongest sub-100B audio and omni-modal understanding while keeping general vision-language and reasoning capabilities intact.

- **🧩 Customizable full-duplex interaction:** MiniCPM-o 5.5 natively supports **[DuFlex](./docs/DuFlex_en.md)**, enabling flexible customization of full-duplex interactions through **lightweight harness adjustments**. With simple configurations to multimodal context, prompts, and tools, the model adapts what it monitors, when it speaks or acts silently, and whether it outputs **speech or structured UI**.

- **🖥️ Parallel foreground and background execution:** MiniCPM-o 5.5 acts as a real-time full-duplex front-end while **delegating computer use (CUA)** and long-horizon tasks to **background models and agents**. Through **[CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)** and **AgentBus**, it coordinates background models and external agents (e.g., Codex, Claude Code) over shared memory to dispatch, update, or cancel tasks during live conversation.

- **⚡ Low-latency on-device inference:** MiniCPM-o 5.5 runs in real time locally on **M4 iPad**, accelerated by **Lookahead Expert Scheduling 2.0 (LES 2.0)** across both prefill and decoding. Combined with o
