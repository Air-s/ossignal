# huggingface/transformers 发布 v5.25.1

来源: https://github.com/huggingface/transformers/releases/tag/v5.25.1

---

# Patch release v5.25.1

A mix of very different issues, some tokenizers, modeling, and kernels. See the full list below:

- Honor tokenizer-configured control-token sanitization in chat templates (#51599) by @younggyoseo
- Fix Gemma 4 per-layer inputs under tensor parallelism (#51566) by @dacorvo
- Fix activate_past_recording default value (#51640) by @Cyrilvallez 
- [kernels] Use mamba-ssm v6 and flash-attn4 v2 (#51587) by @kashif 
- [Kernels] Adjust kernels compat (#51621) by @vasqu

**Full Changelog**: https://github.com/huggingface/transformers/compare/v5.25.0...v5.25.1
