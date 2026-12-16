# flectar/mail

来源: https://github.com/flectar/mail

---

Built from the ground up for speed. Flectar Mail delivers native performance, instant startup, and about 20 MB of private memory at idle.

## README 摘录

<div align="center">
  <img src="resources/app-icon/flectar-mail-masked.png" width="88" alt="Flectar Mail logo">
  <h1 align="center">
    Flectar Mail
  </h1>
  <p>
    <strong>English</strong> · <a href="docs/readme/README.es.md">Español</a> · <a href="docs/readme/README.de.md">Deutsch</a> ·
    <a href="docs/readme/README.fr.md">Français</a> · <a href="docs/readme/README.pt_BR.md">Português (Brasil)</a> · <a href="docs/readme/README.ru.md">Русский</a> ·
    <a href="docs/readme/README.hi.md">हिन्दी</a> · <a href="docs/readme/README.ar.md">العربية</a> · <a href="docs/readme/README.zh_Hans.md">简体中文</a>
  </p>
  <div align="center">
    <h3>Email, made fast again</h3>
    <p>Built from the ground up for speed. Flectar Mail delivers native performance, instant startup, and about 20 MB of private memory at idle.</p>
  </div>
  <p>
    <a href="https://flectar.com">Website</a> ·
    <a href="#-get-flectar-mail">Download</a> ·
    <a href="https://github.com/flectar/mail/issues">Report an issue</a> ·
    <a href="CONTRIBUTING.md">Contribute</a>
  </p>
  <p>
    <a href="LICENSE"><img src="https://img.shields.io/github/license/flectar/mail?style=flat&label=license&color=2563eb" alt="License: AGPL-3.0"></a>
    <a href="https://github.com/flectar/mail/releases"><img src="https://img.shields.io/github/downloads/flectar/mail/total?style=flat&label=downloads&color=16a34a" alt="Downloads across all releases"></a>
    <a href="https://github.com/flectar/mail/releases"><img src="https://img.shields.io/github/v/release/flectar/mail?display_name=tag&include_prereleases&sort=semver&style=flat&label=release&color=0ea5e9" alt="Latest release"></a>
    <a href="https://translate.flectar.com/engage/flectar-mail/"><img src="https://translate.flectar.com/widget/flectar-mail/svg-badge.svg" alt="Translation status"></a>
    <a href="https://discord.gg/Jk5TUhwdUx"><img src="https://img.shields.io/badge/chat-Discord-5865f2?style=flat&logo=discord&labelColor=white" alt="Chat on Discord"></a>
  </p>
  <p>
    <a href="https://www.rust-lang.org/"><img src="https://img.shields.io/badge/language-Rust%201.95%2B-dea584?style=flat" alt="Language: Rust 1.95+"></a>
    <img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux%20%7C%20Android%20%7C%20iOS-475569?style=flat" alt="Platforms: Windows, macOS, Linux, Android, iOS">
  </p>
</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="resources/screenshots/desktop-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="resources/screenshots/desktop-light.png">
  <img src="resources/screenshots/desktop-light.png" alt="Flectar Mail on macOS showing the unified inbox and message view">
</picture>

Flectar Mail is a lightweight, native home for your email, calendars, and
contacts. It is engineered to open instantly, stay responsive, and use a
fraction of the memory of a typical web-based mail client.

## ❓ Why Flectar Mail?

| Benefit | Details |
| --- | --- |
| **Fast from the first click** | A native interface and local-first data path get you to your inbox without waiting on a browser runtime. |
| **About 20 MB of private memory at idle** | About 110 MB counting its code and libraries, and a twelfth of Thunderbird's private memory with the same mailbox. See [Performance](#-performance). |
| **Everything in one place** | Move between mail, calendars, and contacts without stitching together separate apps. |
| **Offline by design** | Your mailbox and calendar are stored locally, so your synced data stays useful without a connection. |
| **Works with your accounts** | Gmail, Outlook and Microsoft 365, or standards-based IMAP, POP3, SMTP, JMAP, CalDAV, and CardDAV services. |
| **Privacy-conscious defaults** | Remote images are blocked until you allow them, so tracking pixels can't report when you read a message. |
| **Security by architecture** | Email is never opened in a WebView. A Rust-native pipeline renders its HTML and CSS without running email scripts, avoiding the embedded-browser attack surface. |
| **An experimental Rust renderer** | Rendering email without a browser engine is new territory. Complex messages may not render correctly yet while compatibility improves. |
| **Made for every screen** | Spacious and minimal desktop layouts share the same experience as the touch-friendly compact interface. |
| **Native and open source** | Built from the ground up with Rust, not a browser wrapped in a window, and released under the AGPLv3. |

## ⚡ Performance

| Idle, same mailbox | Private memory | Including code and libraries (PSS) | Renders email with |
| --- | ---: | ---: | --- |
| **Flectar Mail** | **18.2 – 18.3 MiB** | **102.9 – 102.9 MiB** | Blitz |
| Geary 46 | 126.1 – 126.2 MiB (+592%) | 309.6 – 311.4 MiB (+202%) | WebKitGTK |
| Evolution 3.56 | 191.0 – 192.2 MiB (+952%) | 395.0 – 395.9 MiB (+284%) | WebKitGTK |
| Thunderbird 159 | 244.1 – 248.1 MiB (+1,251%) | 424.4 – 427.1 MiB (+314%) | Gecko |
| Betterbird 153 | 243.9 – 247.8 
