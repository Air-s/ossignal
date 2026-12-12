# ACE-Music/ACE-Music-V1-Flash

来源: https://github.com/ACE-Music/ACE-Music-V1-Flash

---

ACE Music V1 Flash: text to whole songs on your own computer, streamed faster than they play. A looped 2B language model, a DiT and an audio decoder for MLX, PyTorch/vLLM and C++.

## README 摘录

<p align="center"><img src="docs/images/flash-logo.jpg" alt="ACE Music v1 Flash" width="160"></p>
<h1 align="center">ACE Music V1 Flash</h1>
<h3 align="center">Loop Is All You Need for SOTA Music Generation</h3>
<p align="center">
    <a href="https://acemusic.ai"><img src="https://img.shields.io/badge/ACE%20Music-acemusic.ai-111111" alt="ACE Music"></a>
    <a href="https://huggingface.co/ACE-Music/ACE-Music-V1-Flash"><img src="https://img.shields.io/badge/Hugging%20Face-model-FFD21E?logo=huggingface&logoColor=black" alt="Hugging Face"></a>
    <a href="https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash"><img src="https://img.shields.io/badge/Hugging%20Face-Space-FFD21E?logo=huggingface&logoColor=black" alt="Hugging Face Space"></a>
    <a href="https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash"><img src="https://img.shields.io/badge/ModelScope-model-624AFF?logo=modelscope&logoColor=white" alt="ModelScope"></a>
    <a href="https://acemusic.ai/acemusic-v1-flash/"><img src="https://img.shields.io/badge/Project-page-2EA44F" alt="Project page"></a>
    <a href="https://discord.gg/PeWDxrkdj7"><img src="https://img.shields.io/badge/Discord-join-5865F2?logo=discord&logoColor=white" alt="Discord"></a>
</p>

English · [简体中文](docs/i18n/zh/README.md) · [日本語](docs/i18n/ja/README.md) · [한국어](docs/i18n/ko/README.md)

**ACE Music v1 Flash** is the edition of ACE Music v1 trained specifically for local inference; ACE Music v1 is ranked first on [AA](https://artificialanalysis.ai/music/leaderboard/vocals). Flash combines fast inference with the highest scores for song quality and prompt adherence among the open-weight models we compared on [WSB](https://huggingface.co/datasets/m-a-p/WildSongBench) and [ASB](docs/RESULTS.md#ace-song-bench-asb). It is built on [Qwen3.5 2B](https://huggingface.co/Qwen/Qwen3.5-2B-Base) modified into a [**looped transformer**](https://arxiv.org/abs/2610.23036), and it streams whole songs on your own machine faster than they play. Open source, free, local first. If you would rather not install anything, try it online at [acemusic.ai](https://acemusic.ai/acemusic-v1-flash/).

<p align="center">
  <a href="#install"><b>Install</b></a> ·
  <a href="#evaluation"><b>Evaluation</b></a> ·
  <a href="#architecture"><b>Architecture</b></a> ·
  <a href="#docs"><b>Docs</b></a>
</p>

<p align="center">
  <img src="docs/images/overview.png" alt="WildSongBench overall index against time to first audio for eleven systems: Flash is the fastest, and every system except Mureka 9 is both slower and lower" width="56%">
  <a href="https://artificialanalysis.ai/music/leaderboard/vocals"><img src="docs/images/aa-vocal-leaderboard.png" alt="Artificial Analysis vocal leaderboard, 3 December 2026: the hosted ACE Music v1 is first with Elo 1158" width="41%"></a>
</p>

<p align="center">
  <img src="docs/images/app-page.gif" alt="The acemusic page running locally: Compose on the left, the song library in the middle, the current song on the right, and a song playing in the player along the bottom" width="100%">
</p>

- 🎤 **A whole song from one prompt.** Up to 10 minutes of 48 kHz stereo, sung in 30 languages or instrumental, from a description and optional lyrics.
- ⚡ **You hear it while it is written.** First audio after 4.4 s on an RTX 5090 and 10.7 s on an M5 Max; a 3 min 40 s song is finished in 55 s.
- 💻 **Your hardware is enough.** Apple silicon, NVIDIA, AMD, Vulkan or CPU, down to an 8 GB laptop GPU.
- 🎼 **The score is yours to edit.** Flash can write melody and chords in ABC notation first, follow your changes, and cover a song you give it.
- 🧰 **One program for every use.** `acemusic` is a desktop app, a web page, a command line, a background service with an HTTP API, and an agent skill.

## Install

**Download the app.** The [latest release](https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest) has installers: `.dmg` for macOS, setup `.exe` or `.msi` for Windows, `.deb`, `.rpm` or `.AppImage` for Linux. The first launch picks the configuration for your GPU and downloads the models. Direct downloads of the newest version: [macOS (Apple silicon)](https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest/download/ACE-Music-macOS-arm64.dmg) · [Windows](https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest/download/ACE-Music-Windows-x64-setup.exe) · [Linux AppImage](https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest/download/ACE-Music-Linux-x86_64.AppImage). The app then updates itself.

**macOS says "ACE Music" is damaged and can't be opened?** The app is not signed by Apple yet. Move it to Applications, run this in Terminal, then open it again:

```sh
xattr -cr "/Applications/ACE Music.app"
```

**Or install from a terminal.** One line installs the program, its Python environment and the models for your GPU:

```sh
curl -fsSL https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest/download/install.sh | sh    # macOS (Apple silicon), Linux (x86-64)
```


