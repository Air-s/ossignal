# PurpleDoubleD/locally-uncensored

来源: https://github.com/PurpleDoubleD/locally-uncensored

---

The all-in-one local AI studio for your desktop: chat, image and video generation and a coding agent in one free, open source app. Windows and Linux. No Docker, no terminal, no cloud required.

## README 摘录

<div align="center">

<img src="logos/LU-monogram-bw.png" alt="Locally Uncensored" width="80">

# Locally Uncensored

**The all-in-one local AI studio for your desktop. Chat, images, video and a coding agent in one app. Install it, pick a model, go.**

Free and open source. In local mode everything runs on your own machine. No Docker, no terminal, no config files. The platforms are listed under [Download](#download).

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![GitHub stars](https://img.shields.io/github/stars/PurpleDoubleD/locally-uncensored?style=social)](https://github.com/PurpleDoubleD/locally-uncensored/stargazers)
[![GitHub last commit](https://img.shields.io/github/last-commit/PurpleDoubleD/locally-uncensored)](https://github.com/PurpleDoubleD/locally-uncensored/commits)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/PurpleDoubleD/locally-uncensored/badge)](https://scorecard.dev/viewer/?uri=github.com/PurpleDoubleD/locally-uncensored)
[![CodeQL](https://github.com/PurpleDoubleD/locally-uncensored/actions/workflows/codeql.yml/badge.svg)](https://github.com/PurpleDoubleD/locally-uncensored/actions/workflows/codeql.yml)
[![GitHub Discussions](https://img.shields.io/github/discussions/PurpleDoubleD/locally-uncensored)](https://github.com/PurpleDoubleD/locally-uncensored/discussions)
[![Discord](https://img.shields.io/discord/1496087522042843146?style=flat-square&logo=discord&label=Discord&color=5865F2)](https://locallyuncensored.com/discord)
[![Website](https://img.shields.io/badge/Website-locallyuncensored.com-8b5cf6)](https://locallyuncensored.com)

<img src="docs/demo.gif" alt="Locally Uncensored in use" width="700">

[Download](#download) · [Three steps](#three-steps) · [What is in the box](#what-is-in-the-box) · [How it compares](#how-it-compares) · [Models](#models-that-run-well) · [FAQ](#faq)

| Chat that draws your images | Images and video in the same window |
|:---:|:---:|
| ![Chat](docs/screenshots/chat_generate_dark.webp) | ![Create](docs/screenshots/create_gallery_dark.webp) |
| **The coding agent shows the diff first** | **Agent mode does the legwork** |
| ![Coding agent](docs/screenshots/coding_review_dark.webp) | ![Agent mode](docs/screenshots/agent_mode_dark.webp) |

</div>

---

## In short

- **What it is:** one desktop app for AI on your own machine: chat, a coding agent, images and video. Free and open source (AGPL-3.0), no account needed for local use.
- **Who it is for:** anyone who wants local AI without a terminal, Docker or config files, from first try to daily use.
- **Download:** Windows 10 and 11 (`setup.exe`), macOS 14 or newer on Apple Silicon (`.dmg`), Linux (`.AppImage`, `.deb`, `.rpm`) and Android (`.apk`). The files are in the [Download](#download) table.
- **Your hardware:** chat runs on most PCs with 8 GB of RAM. Images want a graphics card with 6 to 8 GB of VRAM, the bigger video models 12 GB or more.
- **Not enough GPU?** Optional LU Cloud runs the big models on hosted GPUs from the same app, with the Cloud switch: a credit pack for €15 with no subscription, or Hosted for €19 a month. [Plans and packs](https://lu-labs.ai/pricing?src=github&utm_source=github&utm_medium=readme). Local mode stays free.

## Download

Take the latest build from [Releases](https://github.com/PurpleDoubleD/locally-uncensored/releases/latest).

| Platform | File | Status |
|----------|------|--------|
| Windows 10 and 11 | [`Locally.Uncensored_3.1.6_x64-setup.exe`](https://github.com/PurpleDoubleD/locally-uncensored/releases/download/v3.1.6/Locally.Uncensored_3.1.6_x64-setup.exe) (NSIS, recommended) or [`Locally.Uncensored_3.1.6_x64_en-US.msi`](https://github.com/PurpleDoubleD/locally-uncensored/releases/download/v3.1.6/Locally.Uncensored_3.1.6_x64_en-US.msi) | Tested every release, signed auto update channel |
| Linux | [`Locally.Uncensored_3.1.6_amd64.AppImage`](https://github.com/PurpleDoubleD/locally-uncensored/releases/download/v3.1.6/Locally.Uncensored_3.1.6_amd64.AppImage), [`Locally.Uncensored_3.1.6_amd64.deb`](https://github.com/PurpleDoubleD/locally-uncensored/releases/download/v3.1.6/Locally.Uncensored_3.1.6_amd64.deb) or [`Locally.Uncensored-3.1.6-1.x86_64.rpm`](https://github.com/PurpleDoubleD/locally-uncensored/releases/download/v3.1.6/Locally.Uncensored-3.1.6-1.x86_64.rpm) | Built on every release |
| macOS 14 or newer, Apple Silicon (Beta) | [`LU_3.1.6_aarch64.dmg`](https://github.com/PurpleDoubleD/locally-uncensored/releases/download/v3.1.6/LU_3.1.6_aarch64.dmg) | Signed with an Apple Developer ID and notarized by Apple. Intel Macs are not supported. The app has run on one Mac so far. Voice has been tried by hand in the app on a Mac and works. Computer control is in the Mac app but not fully tested yet on macOS. Remote Access and the automatic update are not confirmed on macOS |
| Android 7.0 or newer (arm64) | [`LU-3.1.6-Android.apk`](https://github.com/PurpleDoubleD/locally-u
