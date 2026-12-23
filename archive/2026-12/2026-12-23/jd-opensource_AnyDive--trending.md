# jd-opensource/AnyDive

来源: https://github.com/jd-opensource/AnyDive

---

A unified Anything-Use Agent (AUA) framework by Joy Future Academy for real-time, interruptible voice control of computers, phones, and robots.

## README 摘录

<p align="center">
  <strong>English</strong>&nbsp;·
  <a href="README_zh.md">简体中文</a>&nbsp;·
  <a href="README_ja.md">日本語</a>&nbsp;·
  <a href="README_ko.md">한국어</a>&nbsp;·
  <a href="README_de.md">Deutsch</a>&nbsp;·
  <a href="README_es.md">Español</a>&nbsp;·
  <a href="README_fr.md">Français</a>&nbsp;·
  <a href="README_ru.md">Русский</a>
</p>

<h1 align="center">
  <img src="docs/media/anydive-light.svg#gh-light-mode-only" alt="AnyDive" width="320">
  <img src="docs/media/anydive-dark.svg#gh-dark-mode-only" alt="AnyDive" width="320">
</h1>

<p align="center">
  <sub>A project by <strong>Joy Future Academy</strong></sub>
</p>

<p align="center">
  <a href="https://github.com/jd-opensource/AnyDive/releases" title="Downloads of all GitHub release assets, including installers and checksum files"><img src="https://img.shields.io/github/downloads/jd-opensource/AnyDive/total?label=Release%20downloads&amp;logo=github&amp;logoColor=white&amp;labelColor=151C2C&amp;color=3454F5" alt="Release downloads"></a>
</p>

<p align="center">
  <strong>Any OS. Any device. CUA and RUA. One unified framework.</strong><br>
  Control computers and robots by voice in real time. Interrupt, correct or continue at any point.
</p>

<p align="center">
  <a href="https://github.com/jd-opensource/AnyDive/releases/download/macos-v0.1.0-preview.5/AnyDive-mac-arm64.dmg"><img src="https://img.shields.io/badge/Download%20for%20macOS-151C2C?style=for-the-badge&amp;logo=apple&amp;logoColor=white" alt="Download AnyDive for macOS"></a>
  <a href="https://github.com/jd-opensource/AnyDive/releases/download/windows-v0.1.0-preview.4/AnyDive-0.1.0-preview.4-win-x64-Setup.exe"><img src="https://img.shields.io/badge/Windows%20x64%20Preview-2458B5?style=for-the-badge&amp;logoColor=white" alt="Download Windows x64 preview"></a>
  <a href="https://github.com/jd-opensource/AnyDive/releases/download/android-v0.1.16-preview.1/AnyDive-0.1.16-android.apk"><img src="https://img.shields.io/badge/Android%20APK%20Preview-14764A?style=for-the-badge&amp;logo=android&amp;logoColor=white" alt="Download AnyDive Android preview APK"></a>
  <a href="#rua-setup"><img src="https://img.shields.io/badge/Robot%20demos-3454F5?style=for-the-badge" alt="Explore the robot demos"></a>
  <a href="#community"><img src="https://img.shields.io/badge/WeChat%20group-1F7853?style=for-the-badge&amp;logo=wechat&amp;logoColor=white" alt="Join the AnyDive WeChat group"></a>
</p>

https://github.com/user-attachments/assets/124c2957-7669-4ac8-a769-6c9ccf7e65ea

[AnyDive project demo](docs/media/AnyDive-Full.mp4) · [Robot at the keyboard](https://drive.google.com/file/d/1ss8_llo8nzX8eKXD6pDH1stv-4O5nuXp/view) · [macOS Preview 5 release](https://github.com/jd-opensource/AnyDive/releases/tag/macos-v0.1.0-preview.5) · [Verify the Mac installer](artifacts/anydive-macos-arm64/README.md#en)

## Feature comparison

| Feature | OpenSky | Freefall | **AnyDive** |
| :--- | :---: | :---: | :---: |
| Real-time voice control | ✅ | ✅ | **✅** |
| Streaming action execution | ✅ | ✅ | **✅** |
| Hold the next input as soon as speech is detected locally | ❌ | ❌ | **✅** |
| Track characters sent when typing is interrupted | ❌ | ❌ | **✅** |
| Ask a read-only question and resume the original task | ❌ | ❌ | **✅** |
| Remote Android control via AndroidWorld | ❌ | ❌ | **✅** |
| Single-arm and dual-arm simulation · LIBERO & RoboDojo | ❌ | ❌ | **✅** |
| Replan robot actions mid-motion | ❌ | ❌ | **✅** |
| Operate a computer through a simulated robot · ROSWorld | ❌ | ❌ | **✅** |
| Robot trajectory evaluation and scoring | ❌ | ❌ | **✅** |

<sub>✅ Supported　·　❌ No equivalent confirmed in the versions compared</sub>

## Get started

AnyDive brings **Computer-Use Agents (CUA)** and **Robot-Use Agents (RUA)** into one framework. Use voice or text to steer a task as it runs, whether the agent works directly across apps or guides a robot at the keyboard.

| What you want to do | Start here | What you need |
| --- | --- | --- |
| **Control your computer by voice in real time**, from quick commands to tasks that span multiple apps | [macOS setup](#anydive-macos) · [Windows preview](https://github.com/jd-opensource/AnyDive/releases/tag/windows-v0.1.0-preview.4) | Apple silicon Mac or Windows 11 x64 |
| **Control an Android phone by voice or text** | [Android preview](https://github.com/jd-opensource/AnyDive/releases/tag/android-v0.1.16-preview.1) · [Mac setup and pairing](mobile_anydive/PHONE_EN.md) | Android 13+ phone and a Mac |
| **Guide simulated robots by voice** as they reach, grasp and move objects with one or two arms | [RUA ① · LIBERO and RoboDojo](#rua-manipulation) | Linux simulation host and a browser |
| **Let a robot operate a computer** using a simulated mouse and keyboard, and change its instructions mid-task | [RUA ② · ROSWorld](#rua-computer) | NVIDIA GPU server and a browser |

Desktop builds are available for Apple silicon Macs and, as a preview, Windows 11 x64. The RUA demos run on simulation hosts and are contr
