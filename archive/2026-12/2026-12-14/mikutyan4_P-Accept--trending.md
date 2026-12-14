# mikutyan4/P-Accept

来源: https://github.com/mikutyan4/P-Accept

---

Calibrated paper acceptance probability & positioning for top AI conferences (ICLR, NeurIPS, ICML) with zero-shot transfer to architecture venues — blind peer-anchored ranking, local Web GUI, and Codex/Claude/Gemini Agent Skill.

## README 摘录

<div align="center">

# P-Accept v3.0

### Know where your AI paper really stands — *before* you wait 6 months for reviews.

**Blind, peer-anchored acceptance probability & positioning for top AI conferences (`ICLR`, `NeurIPS`, `ICML`, `CVPR`, `ACL`) — and technically works for *any* peer-reviewed conference or journal (`ISCA`, `ASPLOS`, `MICRO`, `HPCA`, `OSDI`, `SOSP`, `CHI`, `CCS`, or any custom venue).**

[English](README.md) · [简体中文](README_CN.md) · [**Technical Report (PDF)**](docs/P_Accept_Technical_Report.pdf) · [**Example Review Report (PDF)**](examples/example_report_ICLR2025_Oral.pdf)

[![Version](https://img.shields.io/badge/version-v3.0-0f172a.svg)](pyproject.toml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-1d4ed8.svg)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-0d9488.svg)](LICENSE)
[![Technical Report](https://img.shields.io/badge/Technical%20Report-v3.0%20PDF-dc2626.svg)](docs/P_Accept_Technical_Report.pdf)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-Codex%20%C2%B7%20Claude%20%C2%B7%20Gemini%20%C2%B7%20Cursor-15803d.svg)](#1-use-directly-with-your-ai-agent-recommended)

</div>

---

![P-Accept At-a-Glance Benchmark Results](figures/hero_summary.png)

> *Full methodology, three-verifier Oracle analysis, v3.0 Stage-2 Best-Paper plateau standing, calibration theory, ablations, and multi-model benchmarks (`GPT-6.2-Sol`, `GPT-6.2-Astra`, `GPT-6.3-Astra`, `Gemini 4 Neon`) are in the **[P-Accept v3.0 Technical Report (PDF)](docs/P_Accept_Technical_Report.pdf)**.*

---

## How It Works & Why It Transfers to Any Venue

Asking an LLM to *"rate my paper 1–10"* in isolation fails because different models have wildly different harshness scales (**2+ point gaps** on identical papers), *"this is my draft"* cues trigger sycophancy or over-correction, and raw scores ignore real conference acceptance bars.

**P-Accept solves this by reframing review as a blind, peer-anchored comparison:** because your draft is ranked directly against ~10 real accepted papers from your target venue's previous year, model harshness cancels out and the relative standing naturally transfers across disciplines—even to closed-review venues with no public rejected papers, using only the venue's historical acceptance rate $\pi_v$.

![How P-Accept Works](figures/workflow_overview.png)

- **Built-In Preset Conference Catalog (Preset-First Same-Field Fetching):** Ships a compact, metadata-only catalog of **36 top conferences / 55,787 verified accepted main-track papers** (`data/presets/`: `ICLR`, `NeurIPS`, `ICML`, `COLM`, `AAAI`, `CVPR`, `ICCV`, `ECCV`, `ACL`, `EMNLP`, `KDD`, `ISCA`, `ASPLOS`, `MICRO`, `HPCA`, `DAC`, `OSDI`, `SOSP`, `SIGMOD`, `CHI`, `CCS`, `MICCAI`). Just pass your target venue and year—P-Accept **searches the preset catalog locally first** via TF-IDF (excluding self-matches and balancing Poster/Spotlight/Oral tiers), downloads the top-10 verified open-access PDFs directly (with exact-title arXiv resolution for ACM/IEEE & OpenReview papers, falling back to OpenAlex only for custom venues), and *then* locks into strict offline mode. If fewer than 10 public PDFs exist for a paywalled venue, P-Accept prints the exact closest preset paper titles & DOIs for `--refs-dir` rather than substituting off-topic papers.
- **Zero-Leak Blinding & Cohort Equalization:** Cryptographically shuffles candidate and peers into identical opaque slots (`Paper_01..Paper_N`, `doc_01..doc_N/page_m*.jpg`) and automatically equalizes text length & visual page-montage counts to match the target venue's format (so a 13-page draft never gets 2× more text than 6-page DAC/ASP-DAC peers).
- **Independent Aspects, Bidirectional Duels & Fast Caching:** Ranks all 6 aspects (`novelty`, `methodology`, `experiments`, `clarity`, `veto_resistance`, `overall`) via **KV-cached Read-Then-Fork independent calls** (preventing LLM cross-aspect "balancing" without 6× prefill cost), runs parallel **bidirectional `A/B + B/A` swapped Advocate vs. Skeptic duels** (exact zero position bias), and caches unchanged peer dossiers by SHA-256 content hash (`~/.cache/p-accept/eval_cache.jsonl`) for ~60–90s re-runs after draft edits.
- **Automatic Stage-2 Top-Tier (Best Paper + Oral / Nominees) Standing:** Whenever Stage 1 yields **Accept** or **Strong Accept**, P-Accept informs you that your draft has a strong chance of acceptance and automatically runs the same parallel blind cohort protocol against **10 disjoint top-tier peers** (**3 verified official Best / Outstanding / Honorable Mention papers + 7 same-field Oral/Spotlight peers** on AI venues, or **official Best Papers & Best Paper Nominees topped up from nearest sister venues** on architecture/systems venues like `ISCA`, `MICRO`, `ASPLOS`, `HPCA`, `OSDI`, `SOSP`) with a stronger prior-year bar-inflation penalty—measuring your **Accepted Score** *within* accepted papers without recalibrating or altering Stage 1's headline $P(\text{Accept})$ (pass `--oral-awards`
