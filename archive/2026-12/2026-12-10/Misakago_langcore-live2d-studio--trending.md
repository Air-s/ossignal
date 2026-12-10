# Misakago/langcore-live2d-studio

来源: https://github.com/Misakago/langcore-live2d-studio

---

Zero-SDK WebGL2 Live2D Studio for LangCore (47-part Nano Banana 3 rig, Physics3, local ARKit 52 privacy face tracking, 5-language desktop & mobile UI + Agent Skill)

## README 摘录

<div align="center">

<p>
  <strong>English</strong> ·
  <a href="./README.zh-CN.md">简体中文</a> ·
  <a href="./README.ja.md">日本語</a> ·
  <a href="./README.ko.md">한국어</a>
</p>

# LangCore Live2D Studio

**1 Character Sheet → 47-Part Live2D Rig with Nano Banana 3 · Zero-SDK WebGL2 · Local ARKit 52 Face Tracking**

<p>
  <a href="https://langcore-live2d-studio.togetherconsider.workers.dev"><img src="https://img.shields.io/badge/Live%20Demo-Try%20Now-2557D6?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Live Demo" /></a>
  <a href="https://github.com/Misakago/langcore-live2d-studio/stargazers"><img src="https://img.shields.io/github/stars/Misakago/langcore-live2d-studio?style=for-the-badge&color=f59e0b" alt="GitHub Stars" /></a>
  <a href="https://github.com/Misakago/langcore-live2d-studio/discussions"><img src="https://img.shields.io/badge/Discussions-Join-6366f1?style=for-the-badge&logo=github&logoColor=white" alt="Discussions" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/Code-AGPL--3.0-10b981?style=for-the-badge" alt="AGPL-3.0 License" /></a>
  <a href="./ASSETS_LICENSE.md"><img src="https://img.shields.io/badge/Assets-CC%20BY--NC--ND%204.0-f59e0b?style=for-the-badge" alt="Assets CC BY-NC-ND 4.0" /></a>
  <a href="./.agents/skills/nb3-live2d-studio/SKILL.md"><img src="https://img.shields.io/badge/Agent%20Skill-Included-7c3aed?style=for-the-badge" alt="Agent Skill" /></a>
  <a href="https://www.bilibili.com/video/BV1vgCez2Ekv/"><img src="https://img.shields.io/badge/Bilibili-Demo-00A1D6?style=for-the-badge&logo=bilibili&logoColor=white" alt="Bilibili Demo" /></a>
  <a href="https://x.com/misakagogogo/status/2130546112713179347"><img src="https://img.shields.io/badge/X-Showcase-111827?style=for-the-badge&logo=x&logoColor=white" alt="X Showcase" /></a>
</p>

<p>
  <a href="https://langcore-live2d-studio.togetherconsider.workers.dev">
    <img src="./docs/hero-banner.jpg" alt="LangCore Live2D Studio — 1 Sheet to 47-Part Live2D" width="100%" />
  </a>
</p>

</div>

A zero-SDK, browser-native WebGL2 Live2D Studio featuring **LangCore (语核酱)** — decomposed from a single character sheet into **47 pixel-aligned RGBA layers** with **Nano Banana 3**, driven by custom 4×4 Cubic Bézier FFD, WebGL2 Hardware Stencil masking, Physics3 coupled pendulums, and 100% local MediaPipe ARKit 52 face tracking.

- **Live Demo (Desktop & Mobile)**: https://langcore-live2d-studio.togetherconsider.workers.dev
- **Demo on Bilibili**: https://www.bilibili.com/video/BV1vgCez2Ekv/
- **Showcase on X (Twitter)**: https://x.com/misakagogogo/status/2130546112713179347
- **About LangCore / Noumi**: Inspired by the mascot of **LangCore Tech (语核科技)** — visit [langcore.cn](https://langcore.cn/?s=misaka) (China) or [noumi.ai](https://noumi.ai/?s=misaka) (Global) to explore the AI ecosystem behind her.

---

## Demo

<p align="center">
  <a href="https://langcore-live2d-studio.togetherconsider.workers.dev">
    <img src="./docs/demo-preview.gif" alt="LangCore Live2D Studio demo — Physics3 and ARKit 52 tracking" width="100%" />
  </a>
</p>

---

## Studio Preview (Desktop & Mobile)

<table>
  <tr>
    <td width="72%" align="center">
      <img src="./docs/studio-desktop.png" alt="Desktop Live2D Studio" width="100%" /><br/>
      <sub><strong>Desktop Studio</strong> — 47-part inspector, zoom lightbox, Physics3 & local ARKit 52</sub>
    </td>
    <td width="28%" align="center">
      <img src="./docs/studio-mobile.png" alt="Mobile Live2D Studio" width="100%" /><br/>
      <sub><strong>Mobile Studio</strong> — Multi-touch gestures & non-blocking sheets</sub>
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center">
      <img src="./docs/desktop-pet-preview.png" alt="Transparent Desktop Pet Mode" width="100%" /><br/>
      <sub><strong>Desktop Pet Mode</strong> — Frameless transparent overlay with pixel click-through, Ctrl+Click lock, proportional resize & background-safe face tracking</sub>
    </td>
  </tr>
</table>

---

## Highlights

- **47-Part Nano Banana 3 Rig**: 7-layer jelly eyes per eye (stencil-clipped sclera, iris, dual highlights, starry overlay, upper/lower lashes, crease, happy closed lid), 6-layer AIUEO + VBridger mouth, earless face base + negative-parallax ears + high-parallax nose, layered hair, jacket, pleated skirt, straps, ribbons, and glowing cybernetic cat ears.
- **Zero-SDK WebGL2 2.5D Engine** (`src/engine/`): No closed-source Cubism SDK dependency. Features 4×4 Cubic Bézier surface FFD, 1D Bézier path deformation, unified `Body → Neck → Head` forward kinematics (zero head-neck detachment), and authentic anime rendering passes (**translucent brows & lashes over bangs** + dynamic bangs forehead cast shadow).
- **Physics3 Coupled Multi-Pendulums** (`src/engine/physics.ts`): 10 coupled spring-pendulum chains for bangs, 3-step side/back hair, bouncy ahoge, cat ears, 2D eye-jelly highlights, outer eyelash micro-wiggle, pleated skirt, and dangling ribbons.
- **100% Local Privacy Face Tracking** (`sr
