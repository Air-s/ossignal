# anshpay/simbox

来源: https://github.com/anshpay/simbox

---

Run Apple's ecosystem at near-native speed on Linux, zero-VM iOS/iPadOS/watchOS/tvOS 27.2 simulators, Mac-free SwiftUI/XCTest dev, and 316ms instant-wake macOS KVM.

## README 摘录

<div align="center">

# simbox

**The all-in-one Linux orchestrator & performance layer for Apple’s ecosystem.**
Built on top of [`x86sim`](https://github.com/x86sim/x86sim), [`reims-vgpu`](https://github.com/steelbrain/reims-vgpu), and [`xtool`](https://github.com/xtool-org/xtool) — unifying unmodified ARM64 **iOS, iPadOS, watchOS, tvOS & visionOS 27.2** simulators (zero macOS VM), full **Mac-free SwiftUI / XCTest / React Native / Flutter** builds, and **instant-wake macOS 26 & 27 KVM** behind one open-source CLI.

[![CI](https://github.com/anshpay/simbox/actions/workflows/ci.yml/badge.svg)](https://github.com/anshpay/simbox/actions/workflows/ci.yml)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-18181b?style=flat)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-2952ff?style=flat)](LICENSE)
[![Linux](https://img.shields.io/badge/platform-Linux%20x86__64%20%7C%20ARM64-2c2c2e?style=flat)](#hardware-portability)

<p>
  <a href="#live-demos">Live Demos</a> ·
  <a href="#benchmarks">Benchmarks</a> ·
  <a href="#quickstart">Quickstart</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#mac-free-apple-dev-loop">Mac-Free Dev Loop</a> ·
  <a href="#hardware-portability">Hardware Support</a> ·
  <a href="docs/MULTI_PLATFORM_NATIVE_SPEED.md">Full Matrix</a>
</p>

<br />

<table>
  <tr>
    <td align="center" width="33%"><img src="docs/assets/boot-collapse.png" alt="simbox Boot Time Collapse" width="100%" /></td>
    <td align="center" width="33%"><img src="docs/assets/benchmark-matrix.png" alt="simbox Multi-Platform Benchmarks" width="100%" /></td>
    <td align="center" width="33%"><img src="docs/assets/memory-footprint.png" alt="simbox Zero-VM Memory Footprint" width="100%" /></td>
  </tr>
</table>

</div>

---

## Live Demos

Every clip below was captured live at 1080p60 on a single `x86_64` Linux laptop (AMD Ryzen 7 5800H · Radeon Vega `RADV` · `/dev/udmabuf`):

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/assets/demos/iphone-duo.gif" alt="Foldable iPhone Duo on Linux" width="100%" /><br />
      <b>Foldable iPhone Duo (iOS 27.2 · 3D Hinge, Zero VM)</b>
    </td>
    <td align="center" width="50%">
      <img src="docs/assets/demos/ios-iphone18max.gif" alt="iPhone 18 Pro Max iOS 27.2 on Linux" width="100%" /><br />
      <b>iPhone 18 Pro Max (iOS 27.2 · Face ID, 60fps Metal)</b>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="docs/assets/demos/ipados-ipad-pro-m5.gif" alt="iPad Pro M5 iPadOS 27.2 on Linux" width="100%" /><br />
      <b>iPad Pro 13-inch M5 (iPadOS 27.2 · Landscape &amp; Trackpad)</b>
    </td>
    <td align="center" width="50%">
      <img src="docs/assets/demos/watchos-watch-ultra-4.gif" alt="Apple Watch Ultra 4 watchOS 27.2 on Linux" width="100%" /><br />
      <b>Apple Watch Ultra 4 (watchOS 27.2 · Crown, Double Tap, Action)</b>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="docs/assets/demos/tvos-apple-tv-4k.gif" alt="Apple TV 4K tvOS 27.2 on Linux" width="100%" /><br />
      <b>Apple TV 4K (tvOS 27.2 · 4K 3840×2160 &amp; Siri Remote)</b>
    </td>
    <td align="center" width="50%">
      <img src="docs/assets/demos/macos-26-kvm.gif" alt="macOS 26 Tahoe KVM on Linux" width="100%" /><br />
      <b>macOS 26.7.3 Tahoe KVM (Live Desktop · 0% CPU Standby &amp; Wake)</b>
    </td>
  </tr>
</table>

---

## Why `simbox`?

Developing and testing Apple apps on Linux usually meant slow nested VMs, 40+ GiB Xcode installations, and 3-minute cold boots. `simbox` combines two complementary backends behind a single zero-dependency Python CLI:

1. **Linux-Native Apple 27.2 Simulators (`simbox native` + `simbox dev` + `simbox turbo`, powered by [`x86sim`](https://github.com/x86sim/x86sim))**
   - Runs Apple’s unmodified ARM64 **iOS 27.2, iPadOS 27.2, watchOS 27.2, tvOS 27.2, and visionOS 27.2** simulators directly on `x86_64` Linux with **zero macOS VM** and **hardware Metal-over-Vulkan**.
   - Supports **iPhone 18 Pro**, **iPhone 18 Pro Max**, dual-display foldable **iPhone Duo** (`V68.usdz` 3D hinge + cover/inner displays + `0°`/`90°`/`180°` fold), **iPad Pro 13-inch (M5)**, **Apple Watch Ultra 4 (49mm)** (pairing, Digital Crown, `doubletap`/`wristflick`), **Apple TV 4K (4th gen)** (Siri Remote), and **Apple Vision Pro**.
   - **Full Mac-free Apple dev loop on Linux:** slim `3.1 GiB` 9-platform Xcode 27.2 Swift SDK, **`1.16s` incremental SwiftUI rebuilds**, **`8.30s` real ARM64 iOS 27.2 `XCTest`**, Swift LLDB (`po`/`expression`), CocoaPods, React Native/Expo, Flutter, and App Store shipping.
   - **66 ms warm macOS CLI userland** (`plutil`, `otool`, `codesign`, `clang`, `sw_vers`) via rootless Darling (zero `sudo`).

2. **Instant-On Full macOS VM Engine (`simbox vm` + `simbox iphone`, powered by [`reims-vgpu`](https://github.com/steelbrain/reims-vgpu) + QEMU/KVM + Ambrosia)**
   - **`macos26-x64` (Tahoe KVM):** **16.2s** cold boot to SSH, **46.9 ms** 
