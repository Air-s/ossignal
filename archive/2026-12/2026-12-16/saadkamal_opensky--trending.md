# saadkamal/opensky

来源: https://github.com/saadkamal/opensky

---

The best open-source alternative to OpenAI Skydive for macOS, Windows and Linux. Control your desktop by voice or text with ChatGPT or Gemini Live, or run offline with Ollama and Whisper.

## README 摘录

<p align="center">
  <a href="https://saadkamal.github.io/opensky/"><img src="docs/banner.png" width="600" alt="Opensky — Your desktop, by voice or text."></a>
</p>

# The best open-source alternative to OpenAI Skydive

**Opensky is a free AI desktop agent for macOS, Windows and Linux.** Tell it what to do by voice or text. It can open apps, point to buttons, click, scroll and type across windows. Use ChatGPT through Codex, stream your screen with Gemini Live or [run offline with Ollama and Whisper](docs/local.md).

**[Download Opensky](#download)** · [33-second demo](https://saadkamal.github.io/opensky/#demo) · [Quick start](#quick-start) · [Compare with Skydive](#opensky-vs-openai-skydive) · [FAQ](#frequently-asked-questions) · [74 languages](docs/languages/README.md)

<p align="center">
  <a href="https://saadkamal.github.io/opensky/#demo"><img src="docs/demo/opensky.gif" width="640" alt="Asked to pull up reviews for a pink camera, Opensky opens the review and spots that it covers the white version."></a>
</p>

**“Can you pull up the reviews?”** I was shopping for a pink camera. Opensky found the only review and pointed out that it was for the white version. [How I recorded it](#shopping-by-voice).

<p align="center">
  <a href="https://github.com/saadkamal/opensky/actions/workflows/ci.yml"><img alt="Build and test" src="https://github.com/saadkamal/opensky/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://github.com/saadkamal/opensky/releases"><img alt="GitHub release" src="https://img.shields.io/github/v/release/saadkamal/opensky?color=2768ed&amp;label=download"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-1767d6"></a>
  <a href="docs/linux.md"><img alt="Omarchy setup" src="https://img.shields.io/badge/Omarchy-Hyprland-165d74"></a>
</p>

## Download

[Opensky 0.7.0](https://github.com/saadkamal/opensky/releases/tag/v0.7.0) · [SHA-256 checksums](https://github.com/saadkamal/opensky/releases/download/v0.7.0/SHA256SUMS) · [Build from source](#build-from-source)

| Desktop | Download | First launch |
| --- | --- | --- |
| macOS · Apple Silicon | [**Mac installer (.dmg)**](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-mac-arm64.dmg) · [ZIP](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-mac-arm64.zip) | Open the DMG and drag Opensky to Applications. |
| Windows · x64 | [**Windows installer (.exe)**](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-win-x64-Setup.exe) · [ZIP](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-win-x64.zip) | Run Setup. For the ZIP, extract the whole folder and open `Opensky.exe`. |
| Linux · x64 | [**AppImage**](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-linux-x64.AppImage) · [tar.gz](https://github.com/saadkamal/opensky/releases/download/v0.7.0/Opensky-0.7.0-linux-x64.tar.gz) | Install the [desktop tools](docs/linux.md) and make the AppImage executable. For tar.gz, extract it and run `./opensky`. |

**The Mac and Windows downloads are signed.** Apple also notarized the Mac app and disk image.

**Try it without an account or API key.** Choose **Skip for now**, type `label Hello` and press Enter. A label appears on your screen. Next, type `open downloads` to open your Downloads folder. Both commands run on your computer.

**Using voice on Mac?** Use the current Mac download. Open **Settings → Permissions → Microphone** and click **Allow**. If the button says **Settings**, enable Opensky in **Privacy & Security → Microphone**, then quit and reopen the app. Choose a model marked **Voice** or **Live audio + video** in **Connection**.

**Using Omarchy?** Follow the [Hyprland guide](docs/linux.md) to float the bar and bind shortcuts to show and stop it. Use one active display on Hyprland. X11 uses `xdotool`.

**Using GNOME on Wayland?** [Build from source and set up the desktop portal](docs/linux.md#gnome-on-wayland). Approve GNOME’s permission dialog when it opens.

**Using niri or Sway?** The source build has an [experimental mode](docs/linux.md#niri-and-sway) for `scroll`, `screenshot`, `open` and `label` on one active display. Keyboard commands, voice and model requests are disabled.

### Updates

If you’re on Windows 0.6.0, quit Opensky from the tray and run the latest installer once. On Windows, Mac and Linux AppImage, choose **Check for Updates** from the tray or **Settings → Preferences**. Opensky asks before downloading and again before restarting. To hear about new releases automatically, turn on **Check GitHub daily for updates**.

Keep the AppImage in a folder you can write to. The Linux archive and source builds open the release page for manual updates.

## Quick start

For voice control or questions about your screen, open **Settings → Connection → Help me choose**.

| What you want to do | Where to start |
| --- | --- |
| Control your desktop offline | Run a vision mod
