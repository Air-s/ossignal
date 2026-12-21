# HuskerMinion/techo5

来源: https://github.com/HuskerMinion/techo5

---

Open firmware for the Echo Show 5, 1st and 2nd gen: Alpine Linux instead of Android, no Alexa. A local Home Assistant voice satellite with its own touch screen, on-device wake word, SSH and A/B over-the-air updates.

## README 摘录

<p align="center">
  <img src="logo/TECHO5_logo.png" alt="TECHO5" width="220">
</p>

<h3 align="center">Your Echo, rebuilt. Linux inside, Home Assistant in charge, no Amazon cloud.</h3>

<p align="center">
  <a href="https://github.com/HuskerMinion/techo5/releases/latest"><img src="https://img.shields.io/github/v/release/HuskerMinion/techo5?label=release&color=e9a23b" alt="Latest release"></a>
  <img src="https://img.shields.io/badge/Linux-Alpine-0D597F?logo=alpinelinux&logoColor=white" alt="Alpine Linux">
  <img src="https://img.shields.io/badge/Android-none-3a2c22" alt="No Android">
  <img src="https://img.shields.io/badge/Alexa-none-3a2c22" alt="No Alexa">
  <img src="https://img.shields.io/badge/Home%20Assistant-ESPHome%20API-41BDF5?logo=homeassistant&logoColor=white" alt="Home Assistant">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license"></a>
  <a href="https://buymeacoffee.com/huskerminion"><img src="https://img.shields.io/badge/Buy%20Me%20a%20Coffee-ffdd00?logo=buymeacoffee&logoColor=black" alt="Buy Me a Coffee"></a>
</p>

<p align="center">
  <a href="#whats-new">What's new</a> ·
  <a href="#built-on-echolocal">Built on EchoLocal</a> ·
  <a href="#why-techo5">Why</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="#stock-vs-techo5">Stock vs TECHO5</a> ·
  <a href="#install">Install</a> ·
  <a href="#under-the-hood">Under the hood</a> ·
  <a href="#community-projects">Community</a> ·
  <a href="#made-possible-by">Credits</a> ·
  <a href="https://github.com/HuskerMinion/techo5-athena">TECHO5 ATHENA</a> ·
  <a href="https://github.com/HuskerMinion/techo5-dot">TECHO5 Dot</a> ·
  <a href="https://github.com/HuskerMinion/techo5-spot">TECHO5 Spot</a> ·
  <a href="https://github.com/HuskerMinion/techo5-panel">TECHO5 Panel</a>
</p>

---

> **New in v1.6.85: the Echo Show 5 2nd gen on TECHO5's own Linux 6.18 kernel.**
> One command moves a 2nd gen Show 5 to 6.18, with the GPU drawing the screen and hardware video, and one
> command takes it back to 4.9. Add-ons can read the weather, the clock asks your router's time servers first, and
> Dot 4 and Dot 5 updates download only the files that changed.
> [What's new](#whats-new).

**TECHO5** (Tech Echo 5) is open firmware that turns smart displays and speakers into fast, private Home
Assistant devices, voice satellites where they have microphones: **Amazon's Echo Show 5 and Show 8**
(both generations of each), the **Echo Spot**, the **Echo Dot** 2nd, 3rd, 4th and 5th gen, the **Echo
2nd gen**, the **Echo Input** and the **Echo Pop**, Lenovo's **ThinkSmart View** desk display and the **Skylight Calendar
15** wall calendar. It replaces Fire OS and Alexa (or the device's own Android) with a small Alpine
Linux image and one Go daemon: a touch screen of its own on the Shows, the Spot, the ThinkSmart View and
the Skylight, and its light ring on the Dots. It started on the Show 5, which is where the name comes
from.

**No unlock needed: [TECHO5 Panel](https://github.com/HuskerMinion/techo5-panel)** is an Android app
with the same daemon inside, for the **Meta Portal** and **Android tablets** (Android 7.1 or later: a
Fire HD, a Galaxy Tab, a wall panel). It becomes the same Home Assistant voice satellite and screen,
and keeps itself up to date from its releases. Install the APK and add it in Home Assistant:
[docs/panel.md](docs/panel.md).

**Almost every Echo with a public unlock runs it.** [amonet](https://github.com/R0rt1z2/amonet) and
kamakiri open the 2016–2021 MediaTek Echos, saiyaku-athena opens the Show 8 2nd gen, and
[firebreak](https://github.com/Gamer92000/firebreak) opens the 2022 Echo Dot 5th gen and, through its
Echo 4th gen route, the 2020 Echo 4th gen and, with that route adapted, the 2020 Echo Dot 4th gen. All
of them run the same daemon:

| Device | Model | Repository | Status |
|---|---|---|---|
| <img src="docs/images/badges/cronos.png" alt="" width="36" align="absmiddle"> **Echo Show 5, 2nd gen** (2021, `cronos`) | C76N8S | this one; an optional move to TECHO5's own Linux 6.18 kernel ([docs/install.md](docs/install.md#the-2nd-gen-show-5-on-linux-618)) | In daily use |
| <img src="docs/images/badges/checkers.png" alt="" width="36" align="absmiddle"> **Echo Show 5, 1st gen** (2019, `checkers`) | H23K37 | this one, same binary; hardware notes in [techo5-checkers](https://github.com/HuskerMinion/techo5-checkers) | In daily use |
| <img src="docs/images/badges/crown.png" alt="" width="36" align="absmiddle"> **Echo Show 8, 1st gen** (2019, `crown`) | C7H6N3 | this one, same binary | In daily use |
| <img src="docs/images/badges/athena.png" alt="" width="36" align="absmiddle"> **Echo Show 8, 2nd gen** (2021, `athena`) | A8H3N2 | this one, same daemon on its own 64-bit mainline kernel; the story in [TECHO5 ATHENA](https://github.com/HuskerMinion/techo5-athena) | In daily use on two units |
| <img src="docs/images/badges/rook.png" alt="" width="36" align="absmiddle"> **Echo Spot, 1st gen** (2017, `rook`) | VN
