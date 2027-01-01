# Dafenxz0/blooddesk

来源: https://github.com/Dafenxz0/blooddesk

---

Ultra-fast, memory-safe AnyDesk/RustDesk reimagined in Blood: 1.2 MB single binary, 5.4 MiB RAM, 64x64 dirty-tile codec, unified hbbs+hbbr server, formal pkg/verify proofs, and zero-install 60 FPS browser viewer.

## README 摘录

<p align="center">
  <img src="assets/blood-header.gif" alt="BloodDesk — Fast, lightweight remote desktop" width="100%" />
</p>

<p align="center">
  <strong>Control your PC from any browser, desktop, or phone — fast, private, and ridiculously light.</strong><br/>
  Pure-Blood <strong>BloodRTC</strong> (<strong>H.265/HEVC · 10-bit HDR10 · H.264</strong> + <strong>TWCC</strong> + <strong>2D FlexFEC-03</strong>), <strong>zero-copy VRAM GPU encode</strong> (<code>2.9 ms</code> at <code>3440×1440</code>), <strong>native TLS 1.3 LAN HTTPS/WSS</strong>, <strong>120 FPS native GPU PC viewer</strong> (<code>blooddesk view</code>), <strong>1,455 MiB/s BloodHTTP</strong>, and encrypted <strong>UDP input</strong> in a <code>1.36 MiB</code> desktop binary (or <code>1.28 MiB</code> standalone <strong>CLI edition</strong> with branded darkroom terminal UI), plus <strong>1-click auto-updates</strong>, native <strong>Windows &amp; Linux GUIs</strong>, and a <code>185 KB</code> Android app — in <strong>8 languages</strong>.
</p>

<p align="center">
  <a href="https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/blooddesk-windows-x86_64.exe"><img src="https://img.shields.io/badge/Windows-1.53_MiB-d9143a?style=for-the-badge" alt="Download Windows" /></a>
  <a href="https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/blooddesk-cli-windows-x86_64.exe"><img src="https://img.shields.io/badge/Windows_CLI-1.41_MiB-181a22?style=for-the-badge" alt="Download Windows CLI" /></a>
  <a href="https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/blooddesk-linux-amd64.deb"><img src="https://img.shields.io/badge/Linux_GUI_+.deb_+.pkg-x86__64_+_arm64-111319?style=for-the-badge" alt="Download Linux" /></a>
  <a href="https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/BloodDesk-macos-universal.dmg"><img src="https://img.shields.io/badge/macOS_App-Experimental-111319?style=for-the-badge" alt="Download macOS Universal App (Experimental)" /></a>
  <a href="https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/blooddesk-android.apk"><img src="https://img.shields.io/badge/Android_APK-197_KB-111319?style=for-the-badge" alt="Download Android APK" /></a>
  <a href="https://github.com/Dafenxz0/blooddesk/releases/tag/v3.5.1"><img src="https://img.shields.io/badge/Release-v3.5.1-111319?style=for-the-badge" alt="Release v3.5.1" /></a>
</p>

<p align="center">
  <img src="assets/blood-divider.gif" alt="" width="100%" />
</p>

## Ready in 10 Seconds

### 1-Line CLI Install (Ultra-Light `1.28 MiB` Windows / `1.17 MiB` Linux · Branded Terminal UI)

```powershell
# Windows (PowerShell) — installs `blooddesk` & `blooddesk-cli` onto PATH
irm https://raw.githubusercontent.com/Dafenxz0/blooddesk/main/install.ps1 | iex
```

```bash
# Linux (x86_64 or aarch64) — installs `blooddesk` & `blooddesk-cli` into ~/.local/bin
curl -fsSL https://raw.githubusercontent.com/Dafenxz0/blooddesk/main/install.sh | sh
```

<sub>Want the full Desktop GUI + `<1 ms` GPU Viewer via command line too? Pass `$env:BLOODDESK_EDITION="full"` (Windows) or `sh -s -- --full` (Linux). Uninstall anytime with `-Uninstall` / `--uninstall`.</sub>

| 1. Open on your PC | 2. Scan QR or Open Link | 3. Control Anything |
| :--- | :--- | :--- |
| Run [`blooddesk-windows-x86_64.exe`](https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/blooddesk-windows-x86_64.exe) (`1.53 MiB`), the standalone [`blooddesk-c…[已脱敏]`](https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/blooddesk-cli-windows-x86_64.exe) (`1.41 MiB`), Linux [`.deb`](https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/blooddesk-linux-amd64.deb) / [Arch `.pkg.tar.zst`](https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/blooddesk-linux-x86_64.pkg.tar.zst), or macOS [`BloodDesk-macos-universal.dmg`](https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/BloodDesk-macos-universal.dmg) (**Experimental**, `arm64 + x86_64`, host + viewer — run `xattr -dr com.apple.quarantine /Applications/BloodDesk.app` after dragging to `/Applications`). | Connect via **native GPU PC/Mac viewer** (`blooddesk view`, `120 FPS` · `<1 ms` decode on Windows / VideoToolbox universal viewer on macOS, also available standalone as [`blooddesk-v…[已脱敏]`](https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/blooddesk-view-macos-universal)), **any browser** (auto **TLS 1.3 HTTPS/WSS** + **BloodRTC WebRTC** on port `21118` + two-way PC file downloads &amp; folder upload + `Ctrl+V`/`Cmd+V` clipboard paste), or the `197 KB` [`blooddesk-android.apk`](https://github.com/Dafenxz0/blooddesk/releases/download/v3.5.1/blooddesk-android.apk). | **60/120 FPS** `3440×1440` (`H.265` &amp; `HDR10`), **1,455 MiB/s** file transfer (`BloodHTTP`), encrypted **UDP mouse/keyboard**, authenticated **session takeover**, host access limits (`--view-only`, `--no-keyboard`, `--no-clipboard`, `--no-files`, `--no-shell`, `--ask` approval), **headless `blooddesk shell`**
