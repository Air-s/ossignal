# Sujalx77/Rustyrar

来源: https://github.com/Sujalx77/Rustyrar

---

Fast, memory-safe, multi-threaded desktop archive manager built in Rust and Tauri v2

## README 摘录

<p align="center"><img src=".github/assets/logo.png" width="104" alt="RustyRAR logo"></p>

<h1 align="center">RustyRAR</h1>

<p align="center"><b>A fast, memory-safe archive manager for Windows and Linux.</b><br>
Written in Rust. <a href="#linux">Build the native Linux app</a>.</p>

<p align="center">
  <a href="https://github.com/Sujalx77/Rustyrar/releases/latest"><img src="https://img.shields.io/github/v/release/Sujalx77/Rustyrar?label=version&color=c2410c" alt="Latest release"></a>
  <a href="https://github.com/Sujalx77/Rustyrar/releases"><img src="https://img.shields.io/github/downloads/Sujalx77/Rustyrar/total?label=downloads&color=c2410c" alt="Total downloads"></a>
  <a href="https://github.com/Sujalx77/Rustyrar/stargazers"><img src="https://img.shields.io/github/stars/Sujalx77/Rustyrar?style=flat&label=stars&color=c2410c" alt="GitHub stars"></a>
  <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-c2410c" alt="Windows 10 and 11">
  <img src="https://img.shields.io/badge/Rust-Tauri%20v2-c2410c" alt="Built with Rust and Tauri v2">
  <img src="https://img.shields.io/badge/license-MIT-c2410c" alt="MIT license">
</p>

<p align="center">
  <img src=".github/assets/hero.png" alt="RustyRAR browsing a ZIP archive with compression ratios, archive scope filters, and action toolbar">
</p>

<div align="center">

### Download

| | Windows x64 |
| --- | --- |
| **Installer (Recommended)** | [RustyRAR-v0.3.1-windows-x64-setup.exe](https://github.com/Sujalx77/Rustyrar/releases/latest/download/RustyRAR-v0.3.1-windows-x64-setup.exe) |
| **Portable Bundle** | [RustyRAR-v0.3.1-windows-x64.zip](https://github.com/Sujalx77/Rustyrar/releases/latest/download/RustyRAR-v0.3.1-windows-x64.zip) |
| **GUI Binary Only** | [rustyrar-desktop.exe](https://github.com/Sujalx77/Rustyrar/releases/latest/download/rustyrar-desktop.exe) |
| **CLI Binary Only** | [rustyrar.exe](https://github.com/Sujalx77/Rustyrar/releases/latest/download/rustyrar.exe) |

[All releases](https://github.com/Sujalx77/Rustyrar/releases) · [SHA-256 checksums](https://github.com/Sujalx77/Rustyrar/releases/latest/download/SHA256SUMS.txt)

</div>

> [!IMPORTANT]
> RustyRAR is published only here on [GitHub Releases](https://github.com/Sujalx77/Rustyrar/releases). The installer runs per-user without requiring administrator privileges, adds Start Menu shortcuts, registers **"Open with RustyRAR"** in Windows Explorer, and supports **in-app one-click updates**.

<table align="center">
  <tr>
    <td align="center" width="25%"><h3>8+</h3>archive formats<br><sub>ZIP, RAR, 7Z, TAR, GZ, ZST</sub></td>
    <td align="center" width="25%"><h3>1 MB</h3>buffered ZIP I/O<br><sub>+ Rayon &amp; multi-threaded Zstd</sub></td>
    <td align="center" width="25%"><h3>AES-256</h3>encrypted archives<br><sub>create &amp; extract safely</sub></td>
    <td align="center" width="25%"><h3>0</h3>ads, popups, or telemetry<br><sub>free and open source</sub></td>
  </tr>
</table>

## Standalone Extraction Box

Right-click any archive in Windows Explorer and choose **Extract Here**, **Extract to Folder**, or **Compress with RustyRAR** to launch a compact, WinRAR-style progress box without opening the full window — complete with **Elapsed time**, **Time left (ETA)**, live **Speed**, **Background**, **Pause / Resume**, and **Cancel**.

<p align="center">
  <img src=".github/assets/extract-box.png" width="44%" alt="RustyRAR standalone compact extraction progress window">
  &nbsp;&nbsp;
  <img src=".github/assets/extract-done.png" width="44%" alt="RustyRAR standalone extraction completed window">
</p>

## Why RustyRAR

- **Clean, non-freezing UI.** Compression, extraction, previews, and integrity checks run off the UI thread with instant **Pause / Resume** and cooperative **Cancel**.
- **Built-in one-click updates.** RustyRAR checks GitHub Releases silently on startup, notifies you in the title bar when a new version is available, and updates itself in-place from **Settings -> Updates**.
- **Supported archives only.** The disk browser hides unrelated files (images, videos, etc.) so folders stay focused on archives you can open and extract.
- **Quick Look preview.** Inspect text, source code, images, or binary hex dumps right inside an archive before extracting.
- **Drag and drop both ways.** Drop archives to open them, drop files/folders to compress them, or drag selected archive entries straight out to Windows Explorer.
- **Zip-Slip protection.** Every extracted path is strictly sanitized against `..`, drive letters, UNC paths, NUL bytes, Windows reserved device names, and escaping symlinks.
- **Native Windows shell integration.** Reversible per-user (HKCU) right-click menu entries (**Open with RustyRAR**, **Extract Here**, **Extract to Folder**, **Compress with RustyRAR**) plus registration inside Windows' native **Open with...** dialog.

## Supported Formats

| Format | Browse & Preview | Extract | Create | AES-256 Encryption |
| --- | :---: | :---: | :---: | :---: |
| `.zip` | Yes | Yes |
