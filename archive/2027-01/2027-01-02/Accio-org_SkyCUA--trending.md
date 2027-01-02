# Accio-org/SkyCUA

来源: https://github.com/Accio-org/SkyCUA

---

⚡ SkyCUA | Real-time computer use — act fast, think when needed.

## README 摘录

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/skycua_logo_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/skycua_logo_light.svg">
  <img alt="SkyCUA: Towards Real-Time Computer-Use Agents" src="assets/skycua_logo_light.svg" width="660">
</picture>

<p>
  <a href="https://arxiv.org/pdf/2612.48821"><img src="https://img.shields.io/badge/arXiv-2612.48821-B31B1B?style=for-the-badge&logo=arxiv&logoColor=white" alt="arXiv Paper"></a>
  <a href="https://accio-org.github.io/SkyCUA"><img src="https://img.shields.io/badge/SkyCUA-Project_Page-0284C7?style=for-the-badge&logo=googlechrome&logoColor=white" alt="SkyCUA Project Page"></a>
  <a href="https://huggingface.co/collections/Accio-Lab/skycua"><img src="https://img.shields.io/badge/Hugging_Face-SkyCUA-FF9D00?style=for-the-badge&logo=huggingface&logoColor=white" alt="Hugging Face"></a>
</p>

</div>

---

## Real-Time Demos

All clips play at **1&times; real-time speed**. Watch all **35 HD demos** on the [Project Page](https://accio-org.github.io/SkyCUA).

### Reflexes &amp; Games

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/demos/click_grid_9b.webp" alt="SkyCUA vs. Skydive on Click Grid" width="100%"><br>
      <b>Click Grid</b> &middot; 3.65&times; the click rate of Skydive
    </td>
    <td align="center" width="50%">
      <img src="assets/demos/marsh_shot_9b.webp" alt="SkyCUA vs. Skydive on Marsh Shot" width="100%"><br>
      <b>Marsh Shot</b> &middot; 8.7&times; faster than Skydive
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/demos/fruit_blitz_9b.webp" alt="SkyCUA vs. the base model on Fruit Blitz" width="100%"><br>
      <b>Fruit Blitz</b> &middot; 68 vs. 0 points
    </td>
    <td align="center" width="50%">
      <img src="assets/demos/whac_a_mole_9b.webp" alt="SkyCUA vs. the base model on Whac-A-Mole" width="100%"><br>
      <b>Whac-A-Mole</b> &middot; 99 vs. 3 points
    </td>
  </tr>
</table>

### SkyCUA on Desktop &amp; Web &amp; Mobile &amp; Games

<table>
  <tr>
    <td align="center" width="50%">
      <b>Desktop</b> &middot; Writer Spacing<br>
      <img src="assets/demos/desktop_writer.webp" alt="SkyCUA applies double spacing to two paragraphs in LibreOffice Writer" width="100%">
    </td>
    <td align="center" width="50%">
      <b>Web</b> &middot; Handshake<br>
      <img src="assets/demos/web_handshake.webp" alt="SkyCUA adds Boston and Denver to location preferences on Handshake" width="100%">
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>Mobile</b> &middot; Uber &amp; Best Buy<br>
      <img src="assets/demos/mobile_apps.webp" alt="Two SkyCUA sessions in Uber and Best Buy" width="100%">
    </td>
    <td align="center" width="50%">
      <b>Games</b> &middot; Neon Breakout<br>
      <img src="assets/demos/games_breakout.webp" alt="SkyCUA plays Neon Breakout and catches the ball with the paddle" width="100%">
    </td>
  </tr>
</table>

<details>
<summary><b>More 1&times; HD Demos: SkyCUA vs. Skydive, Mobile &amp; Games</b></summary>
<br>
<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/demos/marsh_shot_27b.webp" alt="SkyCUA clears five waves in Marsh Shot" width="100%"><br>
      <b>Marsh Shot</b> &middot; Clear 5 waves in 1.84s
    </td>
    <td align="center" width="50%">
      <img src="assets/demos/reef_keeper_9b.webp" alt="SkyCUA vs. Skydive on Reef Keeper" width="100%"><br>
      <b>Reef Keeper</b> &middot; 1.00 vs. 0.533
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/demos/neon_breakout_9b.webp" alt="SkyCUA vs. the base model on Neon Breakout" width="100%"><br>
      <b>Neon Breakout</b> &middot; 95 vs. 12 points
    </td>
    <td align="center" width="50%">
      <img src="assets/demos/mobile_bilibili_27b.webp" alt="SkyCUA completes checkout in Bilibili on ScaleWoB" width="100%"><br>
      <b>Bilibili</b> &middot; Complete checkout in 7.1s
    </td>
  </tr>
</table>
</details>

---

## News

- **[2026-12-31]** **[SkyCUA-27B](https://huggingface.co/Accio-Lab/SkyCUA)** and **[SkyCUA-Data](https://huggingface.co/datasets/Accio-Lab/SkyCUA-Data)** are now available on Hugging Face!
- **[2026-12-31]** Our **[GitHub repository](https://github.com/Accio-org/SkyCUA)** is now live with training, inference, and evaluation code!
- **[2026-12-30]** Our paper **[SkyCUA: Towards Real-Time Computer-Use Agents](https://arxiv.org/pdf/2612.48821)** is now released on arXiv (`arXiv:2612.48821`)!

---

## Key Numbers

#### SkyCUA-27B (`Qwen3.8-27B`)

| Benchmark | Native / Reference | **SkyCUA-27B** | Speedup / Model Time |
| :--- | :---: | :---: | :---: |
| **OSWorld-50** | `57.62%` | **`65.62%`** (`+8.00 pp`) | **`4.04×`** (`307.1s → 75.9s`) |
| **WebArena-282** | `54.26%` | **`62.77%`** (`+8.51 pp`) | **`4.09×`** (`134.0s → 32.8s`) |
| **ScaleWoB-162** | `77.78%` | **`84.57%`** (`+6.79 pp`) | **`4.34×`** (`35.74s → 8.23s`) |
| **
