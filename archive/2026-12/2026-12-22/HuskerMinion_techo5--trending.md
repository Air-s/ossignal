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
  <a href="#what-it-does">What it does</a> ·
  <a href="#supported-devices">Devices</a> ·
  <a href="#install">Install</a> ·
  <a href="#whats-new">What's new</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="#stock-vs-techo5">Stock vs TECHO5</a> ·
  <a href="#made-possible-by">Credits</a>
</p>

---

**TECHO5** turns Amazon Echos and a few other smart displays into fast, private Home Assistant devices.
It replaces Fire OS and Alexa with a small Alpine Linux system and one program that runs the whole
device. Your voice goes to your own Home Assistant, not to Amazon.

It started on the Echo Show 5, which is where the name comes from (Tech Echo 5). It now runs on Echo
Shows, Dots, the Spot and more. See [Supported devices](#supported-devices).

**No unlock needed:** [TECHO5 Panel](https://github.com/HuskerMinion/techo5-panel) is an Android app
with the same software inside, for the Meta Portal and Android tablets.

It's a hobby project, not a product. Keep your backups and expect a few rough edges. :-)

<p align="center">
  <img src="docs/screenshots/sunrise-show.gif" alt="The screen turning into a sunrise over the twenty minutes before an alarm: a dark red sky warming through orange to a pale gold, a sun climbing into it, the time readable throughout" width="560">
</p>

## What it does

- **A Home Assistant voice satellite.** Two wake words at once, each with its own assistant. Eleven
  words come with it, including Alexa, Okay Nabu and Hey Jarvis, or train your own. Say "stop" with no
  wake word to stop an alarm or the music. ([Voice](docs/setup.md#two-wake-words-two-assistants))
- **No Amazon.** No Alexa, no Amazon account, no Amazon cloud. Voice and control keep working with the
  internet down, as long as your Home Assistant pipeline is local.
- **A useful screen.** Clock and weather, now playing with cover art and lyrics, your Home Assistant
  dashboards, cameras, a calendar, timers and alarms, rain radar and weather alerts. 13 themes, 16 clock
  styles and 15 languages.
- **Music.** Music Assistant (Sendspin), AirPlay 2, Spotify Connect, DLNA, Bluetooth and internet
  radio. Plus sleep sounds made on the device. ([Music](docs/setup.md#5-music))
- **Your photos** behind the clock or as a screensaver, from Home Assistant, Immich or the device
  itself. ([Photos](docs/setup.md#2-photos))
- **Alarms that ring on their own**, even with Home Assistant down, with an optional sunrise on the
  screen before the sound.
- **The whole house.** Announcements, calls between devices, Drop In if you want it, and only the
  nearest device answering a wake word. Works device to device, even with Home Assistant down.
  ([Calls](docs/phone.md#calling-another-device-in-the-house))
- **Phone calls** through your own SIP provider. ([Phone](docs/phone.md))
- **A camera you control**, as a Home Assistant camera that's off unless something is watching.
- **Add-ons** from a signed catalog on the setup page, or your own.
  ([Add-ons](docs/setup.md#add-ons))
- **Safe updates.** Signed releases install from Home Assistant's update card into a spare slot. If
  the new one doesn't come up right, the device goes back to the old one by itself.
- **Secure by default.** SSH is off and keys only, web pages start closed, and a firewall lets in only
  what the device serves.
- **Easy on the flash.** About 35 MB written a day on a Show 8 2nd gen, so an old Echo's storage lasts.

There's a lot more: a stream deck, a baby monitor, videos, casting from a phone, voice without Home
Assistant. [Setting it up](docs/setup.md) covers all of it.

## Supported devices

| Device | Model | Start here | Status |
|---|---|---|---|
| <img src="docs/images/badges/cronos.png" alt="" width="36" align="absmiddle"> **Echo Show 5, 2nd gen** (2021, `cronos`) | C76N8S | [Quick start](docs/show-quick-start.md) | In daily use; optional Linux 6.18 ([guide](docs/install.
