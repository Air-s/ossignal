# huggingface/transformers 发布 v5.26.0

来源: https://github.com/huggingface/transformers/releases/tag/v5.26.0

---

## New Model additions

### Qwen4

<img width="4096" height="2731" alt="image" src="https://github.com/user-attachments/assets/a8d39373-304f-42be-aa6e-bf883798e5e3" />

Qwen4 is a model that combines Gated DeltaNet and Qwen Sparse Attention with GatedResidual connections and a dense SwiGLU feed-forward network. In Hugging Face Transformers, `Qwen4ForCausalLM` handles text generation, and `Qwen4ForConditionalGeneration` handles image and video inputs. The documentation shows usage with the `Qwen/Qwen4-27B` checkpoint.

**Links:** [Documentation](https://huggingface.co/docs/transformers/main/en/model_doc/qwen4)
* Add qwen4 (#51678) by @vasqu in [#51678](https://github.com/huggingface/transformers/pull/51678)

### Qwen4 MoE

Qwen4 MoE uses the mixture-of-experts and per-layer embedding architecture described in Qwen4-Exp. `Qwen4MoeForCausalLM` handles text generation, and `Qwen4MoeForConditionalGeneration` handles image and video inputs. The documentation gives no further detail on the model's capabilities, training, or sizes.

**Links:** [Documentation](https://huggingface.co/docs/transformers/main/en/model_doc/qwen4_moe)
* Add qwen4 (#51678) by @vasqu in [#51678](https://github.com/huggingface/transformers/pull/51678)

### Molmo3

<img width="774" height="308" alt="image" src="https://github.com/user-attachments/assets/91d60404-86f9-4428-a8af-eb191dba64ff" />

Molmo3 is a family of open vision-language models from the Allen Institute for AI (Ai2), focused on spatial and 3D understanding and grounding. It accepts single images, multiple images and videos. It uses the Molmo2 architecture: a SigLIP 2-initialized vision transformer, an adapter that pools patch features into image tokens, and a Qwen3-initialized text decoder. A grounding head, introduced by MolmoPoint, generates grounding tokens instead of text coordinates. With it, the model can point to objects in images and videos, track objects in videos, segment objects, estimate depth or surface normals at a point, and predict 3D boxes.

**Links:** [Documentation](https://huggingface.co/docs/transformers/main/en/model_doc/molmo3) | [Paper](https://allenai.org/papers/molmo3)
* Add molmo3 (#51689) by @guarin in [#51689](https://github.com/huggingface/transformers/pull/51689)

### WeatherNext 2

<img width="2096" height="1182" alt="image" src="https://github.com/user-attachments/assets/3fb864d8-5ad4-458b-ab88-503467bf201b" />

**Links:** [Documentation](https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2)
* Add WeatherNext 2 weather forecasting model (#47874) by @kashif in [#47874](https://github.com/huggingface/transformers/pull/47874)

### Liquid Codec

<img width="640" height="480" alt="image" src="https://github.com/user-attachments/assets/1a7354cb-0412-47e4-898f-8a996c1a16fe" />

Liquid Codec is the speech codec of LFM3-Audio by Liquid AI. It converts 24 kHz audio into 12 codebooks of 2016 codes at 12.5 Hz and decodes the codes back to a
