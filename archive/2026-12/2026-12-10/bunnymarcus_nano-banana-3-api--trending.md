# bunnymarcus/nano-banana-3-api

来源: https://github.com/bunnymarcus/nano-banana-3-api

---

🍌👉 Nano Banana 3 API — Python, Node.js & cURL client for Gemini Nano Banana 3, Nano Banana Pro and Nano Banana 2.1. Transparent PNG, layers, SVG, 8K.

## README 摘录

# Nano Banana 3 API — Python, Node.js and cURL examples (Gemini Nano Banana 3)

[![Get API key](https://img.shields.io/badge/Get%20API%20key-runblob.io-111827?style=flat-square)](https://runblob.io/?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=badge&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api)
[![Nano Banana 3](https://img.shields.io/badge/Nano%20Banana%203-coming%20to%20Runblob-f5c518?style=flat-square)](#nano-banana-3-on-runblob)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg?style=flat-square)](https://www.python.org/)

**Nano Banana 3 API** client and examples: generate and edit images with Google's **Nano Banana 3** (`gemini-nano-banana-3`), **Nano Banana Pro** and **Nano Banana 2 / 2.1** through one REST API and one API key — [Runblob](https://runblob.io/?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=intro&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api).

- Python client in one file (`nano_banana.py`), Node.js and cURL examples
- Text-to-image, image editing, multi-image composition (up to 10 reference images)
- 1K / 2K / 4K output, 11 aspect ratios, webhooks, idempotent retries
- Pay as you go, no subscription; cards, crypto and Russian cards / SBP accepted

<p align="center"><img src="assets/compare/nano-banana-3-info.jpg" width="49%" alt="Nano Banana 3 example: infographic with clean text"> <img src="assets/compare/nano-banana-3-city.jpg" width="49%" alt="Nano Banana 3 example: aerial photo of a coastal city"><br><sub>Made with Nano Banana 3 — <a href="#nano-banana-3-vs-nano-banana-pro-vs-21-vs-2--same-prompt-comparison">see the full same-prompt comparison with Nano Banana Pro, 2.1, 2 and Lite</a></sub></p>

> **Status — December 8, 2026:** Google released Nano Banana 3 today. It is coming to Runblob next, and Runblob will launch it **cheaper than Google's own API price** ($0.0336 per 1K image). Until the switch, every example here runs on **Nano Banana Pro** — change one line (`model=`) when Nano Banana 3 goes live. [Launch status / get notified →](https://runblob.io/en/models/nano-banana-3?utm_source=github&utm_medium=readme&utm_campaign=nano-banana-3-api&utm_content=status&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api)

---

## Contents

- [Nano Banana 3 on Runblob](#nano-banana-3-on-runblob)
- [What's new in Nano Banana 3](#whats-new-in-nano-banana-3)
- [Nano Banana 3 API price](#nano-banana-3-api-price)
- [Quick start (Python)](#quick-start-python)
- [Image editing](#image-editing)
- [Node.js](#nodejs) · [cURL](#curl)
- [API reference](#api-reference)
- [Nano Banana 3 vs Nano Banana Pro vs Nano Banana 2.1](#nano-banana-3-vs-nano-banana-pro-vs-nano-banana-21)
- [Same prompt comparison: Nano Banana 3 vs Pro vs 2.1 vs 2 vs Lite (with images)](#nano-banana-3-vs-nano-banana-pro-vs-21-vs-2--same-prompt-comparison)
- [FAQ](#faq)
- [На русском](#nano-banana-3-api-на-русском)

---

## Nano Banana 3 on Runblob

| | |
| --- | --- |
| Google model id | `gemini-nano-banana-3` |
| Google release | December 8, 2026 (Gemini API, paid tier only — no free tier) |
| On Runblob | coming next — this repository is updated the day it goes live |
| Runblob launch price | below Google's list price of $0.0336 / 1K image |
| Live on Runblob today | Nano Banana Pro, Nano Banana 2.1, Nano Banana 2, Nano Banana 2 Lite, Nano Banana |

Star or watch this repository to see the switch: the client, examples and tables below get the Nano Banana 3 model name and its new modes (transparency, layers, SVG, masks, 8K) the same day.

## What's new in Nano Banana 3

From Google's announcement and the Gemini API model card:

| Feature | What it does |
| --- | --- |
| **Up to 8K** | Native `1K` (default) and `2K`; upscaling to `4K` and **`8K`** |
| **Transparent PNG** | Native alpha channel: product shots, icons, stickers and cutouts with a transparent background |
| **Layer decomposition** | Split one image into 3–6 full-canvas layers (background, objects, text) in a single call |
| **Layered SVG** | Editable `image/svg+xml` with live `<text>` and grouped layers, plus a flat PNG preview |
| **Object segmentation** | Extract one or several objects onto transparent PNGs |
| **Mask editing** | Edit only the white area of a binary mask; every other pixel stays unchanged |
| **Upscaling** | Upscale an existing image to 2K, 4K or 8K without changing the composition |
| **Depth, normals, segmentation maps** | Pixel-aligned perception maps for 3D and compositing workflows |
| **Brand control** | Recolor with HEX codes, restyle text by font name |
| **Thinking levels** | `minimal`, `medium` (default), `high` |
| **Search grounding** | Generation grounded in Google Web and Image Search |
| **Consistency** | Characters and products stay consistent across many edit turns |

Input: text, images and video. Output: images and text. Every image carries a SynthID watermark.

##
