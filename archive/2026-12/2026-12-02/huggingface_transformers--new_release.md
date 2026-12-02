# huggingface/transformers 发布 v5.25.0

来源: https://github.com/huggingface/transformers/releases/tag/v5.25.0

---

# Release v5.25.0


## New Model additions

### Ergo

<img width="1436" height="772" alt="image" src="https://github.com/user-attachments/assets/54729412-44ef-48f6-8ea1-4b8d3d5c88bc" />

Amazon Ergo is a frontier open-weights model for software engineering and agentic workflows. Ergo is designed to tackle complex, long-running tasks while being fast and cost efficient. Ergo is a 1.1 trillion parameter mixture-of-experts model with 55 billion active parameters and a 1M-token context window.

**Links:** [Documentation](https://huggingface.co/docs/transformers/main/en/model_doc/ergo) | [Model weights](https://huggingface.co/Amazon-FMR/Ergo) | [Official Post](https://www.aboutamazon.com/amazon-ergo)
* Add new model Ergo (#51575) by @jfc4050 in [#51575](https://github.com/huggingface/transformers/pull/51575)

### Kolibri1_1

<img width="894" height="907" alt="image" src="https://github.com/user-attachments/assets/31bf5fc0-4c89-4af3-84a4-e38508fcbd78" />

Kolibri 1.1 is Aleph Alpha's successor to Kolibri 1. It is a causal language model that keeps the mixture-of-experts layers and sliding-window attention layers of Kolibri 1, and uses dense MLPs in its first two layers. Every fifth layer is an "indexed_attention" layer that sparsely attends to the whole context. Each query sees the first 8 tokens, the 128 most recent tokens, and the 2048 highest-scoring other keys. Keys and values are rounded to NVFP4. The Transformers version is a reference implementation that supports only the eager and SDPA attention implementations.

**Links:** [Documentation](https://huggingface.co/docs/transformers/main/en/model_doc/kolibri1_1)
* Add kolibri 1.1 (#51176) by @Cyrilvallez in [#51176](https://github.com/huggingface/transformers/pull/51176)

### MiniCPM5-15B-A2.5B

MiniCPM5-15B-A2.5B is a decoder-only mixture-of-experts language model with 15 billion total parameters and 2.5 billion active parameters per token. It uses gated grouped-query attention. The first decoder layer has a dense feed-forward network, and each later layer combines a shared expert with 16 routed experts selected from 160 per token.

**Links:** [Documentation](https://huggingface.co/docs/transformers/main/en/model_doc/minicpm5_moe)
* Add MiniCPM5-15B-A2.5B support (#51218) by @cyxu0401 in [#51218](https://github.com/huggingface/transformers/pull/51218)

### PI0.5

PI0.5 is a vision-language-action model for robot manipulation from Physical Intelligence. It keeps the PI0 layout: a PaliGemma backbone reads the camera images and the prompt, and a smaller Gemma action expert predicts a chunk of actions with flow matching. Compared to PI0, the robot state is discretized into 256 bins and written into the text prompt rather than projected into the action expert, and the action expert receives the denoising timestep through adaptive RMS norms.

**Links:** [Documentation](https://huggingface.co/docs/transformers/main/en/model_doc/pi05) | [Paper](https://arxiv.org/abs/2504
