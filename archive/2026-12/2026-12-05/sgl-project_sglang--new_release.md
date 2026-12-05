# sgl-project/sglang 发布 v1.0.0

来源: https://github.com/sgl-project/sglang/releases/tag/v1.0.0

---

# SGLang v1.0.0

SGLang 1.0 consolidates the capabilities developed through the 0.5 series and begins the 1.x line with clearer rules for compatibility and upgrades.

**What changes when you upgrade**

* **Unsupported settings are rejected.** Settings that SGLang adjusted or ignored with a warning in 0.5 now fail at startup or with a 4xx, for the cases fixed in this release.
* **A cleaner interface.** The options deprecated in 0.5 are removed, and admin routes need their own key.
* **Invalid requests get a 4xx.** In the cases fixed in this release, they are rejected at the entry point instead of failing later or crashing.

**What's new**

* **One router, and a Rust serving stack.** sgl-router 0.1.0 replaces sgl-model-gateway; the experimental Rust frontend server covers nearly all of the HTTP API.
* **Faster serving.** Up to 59% more throughput per GPU for DeepSeek-V4.1-Flash PD on GB300, and up to 49% faster first tokens with long shared prefixes.
* **More models and platforms.** 12 new models including Kimi-K3.1-Pro and ERNIE-5.5-Flash, Cambricon MLU support, broader T-Head SAIL PPU support, and DeepSeek-V4-Flash on one 16 GB consumer GPU (with 62 GB of RAM) through Paged Experts.

Upgrading from 0.5 may require changes to launch commands; see Upgrading from 0.5 below.

# What's in 1.0

1835 PRs from 418 contributors.

## What changes when you upgrade

* **Unsupported settings are rejected.** In the cases fixed in this release, a setting SGLang cannot honor now stops the server, or fails the request, with an error that names the setting, where 0.5 adjusted or ignored it (#50546, #50299, #49756).
* **A cleaner interface.** Flags, choice values and environment variables deprecated during 0.5 are removed, and using one stops startup with an error that names its replacement, or says that the option had no effect and can be dropped (#51074).
* **Locked-down admin routes.** Administrative routes require `--admin-api-key`, and `--api-key` alone no longer unlocks them. Credentials stay out of logs and server info (#49896, #48518, #49761).
* **Invalid requests get a 4xx.** In the cases fixed in this release, they are rejected at the entry point instead of failing later or crashing (#50709, #49758, #49759, #49475, #50753).

## New in the serving stack

* **One router.** sgl-router 0.1.0 is the first versioned release of the Rust router that distributes requests across SGLang workers, including PD-disaggregated deployments. It is on PyPI as `sgl-router` and on Docker Hub as `lmsysorg/sgl-router:v0.1.0`, and the SGLang Docker images ship it. It replaces the legacy sgl-model-gateway, which is removed from the repository (#50076, #49727, #50643, #50671, #50732).
* **Leaner kernel packages.** FA3 and FlashMLA now ship as their own wheels (`sgl-fa3`, `sgl-flash-mla`), `sglang-kernel` no longer bundles `triton_kernels`, and `flash-attn-4` is no longer installed by default (#50260, #49662, #48789, #48829).
* **Extension points fo
