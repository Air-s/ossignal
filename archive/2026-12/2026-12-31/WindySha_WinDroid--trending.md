# WindySha/WinDroid

来源: https://github.com/WindySha/WinDroid

---

Run unmodified Windows 10 Mobile (ARM64) natively on Android, inside an ordinary app. No root, no virtual machine.

## README 摘录

<p align="center">
  <img src="assets/icon.svg" alt="The WinDroid icon: four white tiles on blue" width="96" height="96">
</p>

<h1 align="center">WinDroid</h1>

<p align="center">
  Run unmodified Windows 10 Mobile natively on Android, inside an ordinary app.<br>
  No root. No virtual machine. ARM64 code runs natively.
</p>

<p align="center">
  <b>English</b> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="docs/building.md">Build</a> ·
  <a href="KNOWN-ISSUES.md">Known issues</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

---

WinDroid starts the ARM64 edition of Windows 10 Mobile (build 10.0.15254) on an Android phone: from the first service to
Start, Settings and apps. Microsoft's programs run unchanged and directly on the phone's processor. What is replaced is the
part below them: a user-mode NT kernel, derived from [PocketNT](https://github.com/everettjf/PocketNT), answers their system
calls from inside the app's sandbox.

> **Work in progress, for study.** Expect rough edges. On first launch, WinDroid downloads the Windows 10 Mobile image
> (`windows.w10p`) automatically. You can also build and import your own: see [The Windows image](docs/windows-image.md).
>
> **Thanks to [PocketNT](https://github.com/everettjf/PocketNT) by Everett.** WinDroid's kernel is a modified version of it.
> Without PocketNT there would be no WinDroid.

## Demo

<p align="center">
  <a href="https://www.youtube.com/watch?v=oISihAvO2KA">
    <img src="assets/demo.jpg" alt="Video: Windows 10 Mobile starts inside an Android app, then Start, Settings and apps" width="600">
  </a>
</p>

<p align="center">
  <a href="https://www.youtube.com/watch?v=oISihAvO2KA">Watch the video on YouTube</a> · recorded on an Android 16 virtual machine
</p>

| Start | All apps | Settings |
| --- | --- | --- |
| <img src="assets/start.jpg" alt="Start with its tiles" width="240"> | <img src="assets/apps.jpg" alt="The list of all apps" width="240"> | <img src="assets/settings.jpg" alt="Windows' Settings" width="240"> |

| File Explorer | Photos+ | Calculator+ |
| --- | --- | --- |
| <img src="assets/explorer.jpg" alt="File Explorer" width="240"> | <img src="assets/photos.jpg" alt="The photo app of this project" width="240"> | <img src="assets/calculator.jpg" alt="The calculator of this project" width="240"> |

## What works

| Area | State |
| --- | --- |
| **System** | Services, accounts, `lsass`, COM and RPC, the setup wizard, Microsoft's own shell with Start, the app list, the task switcher and the touch keyboard, in English and Simplified Chinese |
| **Built-in & Store apps** | Native **Microsoft Edge** plus most preinstalled Windows and Microsoft Store apps open and run natively: Settings, File Explorer, Storage, Cortana, Alarms & Clock, Calculator, Photos, Word, Excel, PowerPoint, OneNote, Outlook Mail & Calendar, Groove Music, Movies & TV, Maps, Messaging, People, Phone (virtual no-SIM line), Voice Recorder, Wallet, Xbox, View 3D Preview, Tips, Skype, Weather, News, Money, Store and more. Preinstalled stub apps are automatically upgraded to their full offline bundles on first setup |
| **Apps of this project** | Calculator+, Photos+, Notes+, Clock+, Camera+ and Browser+: lightweight native ARM64 companion apps in [`apps/`](apps) |
| **Your own apps** | Install `.appx`, `.appxbundle`, `.msix`, `.msixbundle`, `.xap`, `.cer`, and `.zip` packages for ARM64, ARM32, or Neutral — including **unsigned** and **debug-signed** builds — by tapping the file in Android, via **Settings → Files & Windows Apps → Install Windows App**, via the built-in **Web Device Portal**, or in Windows File Explorer |
| **ARM32 programs** | Run with instruction translation ([dynarmic](kernel/third_party/dynarmic)), the only case where code is translated |
| **Graphics** | Microsoft's compositor and Direct3D on its software renderer (WARP); Start can be drawn by the phone's GPU through Vulkan, off by default |
| **Phone & files** | Touch, keys, network, sound, vibration, camera, battery, time zone; easy two-way Android ↔ Windows file transfer via **Settings → Files & Windows Apps → File Transfer**, Android's Share menu, Android's Files app, or the built-in **Web Device Portal** (`http://<ip>:8080`) |
| **Image & updates** | The image is downloaded automatically, or imported from a local `.w10p` file; updates keep files and settings |
| **Life cycle** | Runs on in the background, shuts down cleanly from its notification |

**What does not work:** retired Microsoft online services for Windows 10 Mobile (Microsoft account sign-in, downloading new apps from
Microsoft Store, OneDrive sync and other features that depend on shut-down servers). Telephony, SMS, Bluetooth and NFC are not
goals. [KNOWN-ISSUES.md](KNOWN-ISSUES.md) has the whole list.

## How it works

Windows 10 Mobile and Android phones share the arm64 architecture, so only the kernel has to be replaced.

```
 Windows' own files, unchanged     services · lsass · svchost · dwm with the shell · Start · apps
 ─────
