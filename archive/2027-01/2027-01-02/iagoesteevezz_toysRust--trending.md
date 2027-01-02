# iagoesteevezz/toysRust

来源: https://github.com/iagoesteevezz/toysRust

---

A lightweight, drop-in replacement for Microsoft PowerToys, written in Rust: 42 Windows utilities in one tiny process.

## README 摘录

<p align="center">
  <b>English</b> ·
  <a href="docs/readme/README.es.md">Español</a> ·
  <a href="docs/readme/README.fr.md">Français</a> ·
  <a href="docs/readme/README.de.md">Deutsch</a> ·
  <a href="docs/readme/README.it.md">Italiano</a> ·
  <a href="docs/readme/README.pt-BR.md">Português (Brasil)</a> ·
  <a href="docs/readme/README.ja.md">日本語</a> ·
  <a href="docs/readme/README.zh-CN.md">简体中文</a>
</p>

<img alt="ToysRust: The PowerToys utilities, rewritten in Rust to use a fraction of the memory." src="docs/readme/cover.webp" width="100%">

<p align="center">
  <b>The PowerToys utilities, rewritten in Rust to use a fraction of the memory.</b><br>
  42 utilities, the same settings files and the same shortcuts, in one small process.<br>
  Close PowerToys, open ToysRust, and carry on where you were.
</p>

<table align="center">
  <tr>
    <td align="center" width="25%"><h3>3.6 MB</h3>of memory with 15 utilities on<br><sub>PowerToys: 255 MB</sub></td>
    <td align="center" width="25%"><h3>1</h3>process in the background<br><sub>PowerToys: 4 when measured</sub></td>
    <td align="center" width="25%"><h3>9 MB</h3>on disk<br><sub>PowerToys: 1,062 MB</sub></td>
    <td align="center" width="25%"><h3>42</h3>utilities<br><sub>in 17 languages</sub></td>
  </tr>
</table>

<p align="center">
  <a href="https://github.com/iagoesteevezz/toysRust/releases/latest"><img alt="Latest version" src="https://img.shields.io/github/v/release/iagoesteevezz/toysRust?label=version&labelColor=232326&color=f2742e"></a>
  <a href="https://github.com/iagoesteevezz/toysRust/releases"><img alt="Downloads" src="https://img.shields.io/github/downloads/iagoesteevezz/toysRust/total?labelColor=232326&color=3d3d44"></a>
  <img alt="Windows 11 x64 and ARM64" src="https://img.shields.io/badge/Windows_11-x64_|_ARM64-3d3d44?labelColor=232326">
  <img alt="Written in Rust" src="https://img.shields.io/badge/written_in-Rust-3d3d44?labelColor=232326&logo=rust">
  <a href="https://github.com/iagoesteevezz/toysRust/releases/latest"><img alt="Every release is scanned on VirusTotal: the reports are at the end of its notes" src="https://img.shields.io/badge/VirusTotal-every_release_scanned-3d3d44?labelColor=232326"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-3d3d44?labelColor=232326"></a>
  <a href="https://rustyard.store/apps/toysrust/"><img alt="Listed on Rustyard" src="https://rustyard.store/badge.svg"></a>
</p>

<p align="center">
  <a href="https://github.com/iagoesteevezz/toysRust/releases/latest"><img alt="Download for Windows" src="https://img.shields.io/badge/Download_for_Windows-F2742E?style=for-the-badge&logoColor=white"></a>
  <br>
  <a href="https://toysrust.iagoestevez.com/"><img alt="Website" src="https://img.shields.io/badge/Website-F2742E?style=flat-square"></a>
  <a href="https://github.com/sponsors/iagoesteevezz"><img alt="Sponsor on GitHub" src="https://img.shields.io/badge/Sponsor-EA4AAA?style=flat-square&logo=githubsponsors&logoColor=white"></a>
  <a href="https://buymeacoffee.com/iagoestevez"><img alt="Buy me a coffee" src="https://img.shields.io/badge/Buy_me_a_coffee-FFDD00?style=flat-square&logo=buymeacoffee&logoColor=black"></a>
  <br>
  <sub>ToysRust is free. If it is useful to you, you can support its development.</sub>
</p>

<table align="center">
  <tr>
    <td align="center" width="33%"><a href="docs/readme/tour.webp"><img alt="A tour of Settings" src="docs/readme/tour.webp" width="100%"></a><br><sub>A tour of Settings</sub></td>
    <td align="center" width="33%"><a href="docs/readme/launcher.webp"><img alt="Command Palette, as you type" src="docs/readme/launcher.webp" width="100%"></a><br><sub>Command Palette, as you type</sub></td>
    <td align="center" width="33%"><a href="docs/readme/welcome.webp"><img alt="The welcome guide" src="docs/readme/welcome.webp" width="100%"></a><br><sub>The welcome guide</sub></td>
  </tr>
</table>

> [!WARNING]
> **Windows may warn you when you open it.** SmartScreen can show "Windows protected your PC" for new programs. Choose **More info › Run anyway** if you downloaded it from this page.

> [!IMPORTANT]
> **Download ToysRust only from this repository's [Releases](https://github.com/iagoesteevezz/toysRust/releases).** GitHub shows the SHA-256 of each file next to it. Every release is scanned on VirusTotal: the reports are at the end of its notes. The installed copy updates from there too.

<table>
  <tr>
    <td width="33%" valign="top"><b>Light</b><br>A utility that is off does not exist: no memory, no hooks, no windows. Each window gives back everything it used when you close it.</td>
    <td width="33%" valign="top"><b>A drop-in replacement</b><br>It reads and writes the same settings as PowerToys. Your zones, shortcuts and remapped keys are there from the first minute, and still there if you go back.</td>
    <td width="33%" valign="top"><b>Free and private</b><br>No account, no ads, no telemetry. The installed copy asks GitHub once a day 
