# openhackai/OpenHack

来源: https://github.com/openhackai/OpenHack

---

The #1 Open Source Pentest Harness

## README 摘录

# OpenHack

<p align="center">
 <a href="https://www.star-history.com/openhackai/openhack">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/badge?repo=openhackai/OpenHack&type=rank&theme=dark" /><source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/badge?repo=openhackai/OpenHack&type=rank" /><img alt="Star History Rank" src="https://api.star-history.com/badge?repo=openhackai/OpenHack&type=rank" /></picture> <picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/badge?repo=openhackai/OpenHack&type=trending&theme=dark" /><source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/badge?repo=openhackai/OpenHack&type=trending" /><img alt="GitHub Trending Repository of the Day" src="https://api.star-history.com/badge?repo=openhackai/OpenHack&type=trending" /></picture>
 </a>
</p>

OpenHack is a local AI security scanner. Connect your AI provider, pick a project or a target, and review findings in a browser dashboard or your terminal.

![OpenHack v2 demo showing onboarding, scanning, and reviewing findings](docs/assets/openhack-v2-demo.gif)

- **Source scans** map your codebase, review it in focused passes, challenge each candidate finding, and judge the evidence. Confirmed findings come with a proof of concept to run yourself.
- **[Pentests](#pentests)** test a running web app you are authorized to test from a Docker sandbox, reproduce each finding with a separate agent, and write and run a proof of concept. See the [benchmarks](https://openhack.com/benchmarks).

No account is needed. Scans, findings and settings stay on your machine; your AI provider receives the source excerpts or requests each review needs.

[Install](#install) · [Quick start](#quick-start) · [Providers](#providers) · [Dashboard](#dashboard) · [Pentests](#pentests) · [CLI](#terminal-commands) · [Data](#data-and-source-handling) · [Updates](#updating) · [Telemetry](#telemetry) · [Development](#development) · [License](#license)

## Install

On macOS, Linux or [WSL 2](#windows-wsl-2):

```sh
curl -fsSL https://install.openhack.com | sh
```

This verifies the release's SHA-256 checksum and installs `openhack` in `~/.local/bin` (license notices go in `openhack-licenses` beside it). It needs no sudo and does not edit your shell profile. If `openhack` is not found, run `export PATH="$HOME/.local/bin:$PATH"`.

The installer currently selects [v2.1.1](https://github.com/openhackai/OpenHack/releases/tag/v2.1.1). To choose a version or directory:

```sh
curl -fsSL https://install.openhack.com | sh -s -- --version 2.1.1 --install-dir "$HOME/.local/bin"
```

**Requirements:** an AI provider, and Docker for pentests only. Bun, Node.js and Python are not needed. Linux builds need glibc; Alpine/musl is not supported.

<details>
<summary><b>Manual download</b></summary>

Download the archive for your system from [GitHub Releases](https://github.com/openhackai/OpenHack/releases), extract it, and run `openhack`. Each has a separate SHA-256 checksum file.

| System | Archive suffix |
| --- | --- |
| macOS, Apple Silicon | `darwin-arm64.tar.gz` |
| macOS, Intel | `darwin-x64.tar.gz` |
| Linux, ARM64 | `linux-arm64.tar.gz` |
| Linux, x64 | `linux-x64.tar.gz` |

macOS builds are Developer ID signed and Apple notarized. Native Windows downloads are deferred until publisher signing is ready. Releases before v2 use the previous harness and cannot be installed by the script.

</details>

### Windows (WSL 2)

Install and run OpenHack inside your WSL 2 distribution, not from PowerShell.

- **Projects:** use Linux paths, such as `/home/you/project` or `/mnt/c/Users/you/project`. Type the path if no folder chooser opens.
- **Dashboard:** if no browser opens, run `openhack --no-open` and visit **http://127.0.0.1:6969** in Windows. This needs WSL's localhost forwarding; without it, use a browser inside WSL.
- **Pentests:** start Docker yourself and make it available to the distribution, for example through Docker Desktop's WSL integration. `docker version` in WSL must show a **Server** version.

## Quick start

```sh
openhack
```

The dashboard opens at **http://127.0.0.1:6969** and walks you through connecting a provider, choosing a model, choosing a project, and starting a scan.

It keeps running after you close the browser; run `openhack` to reopen it or `openhack dashboard stop` to stop it. Use `--no-open` to skip the browser and `--port 6970` to change the port.

To scan from the terminal instead, run `openhack scan` in your project.

## Providers

Connect a provider in **Settings**, or use an environment variable or CLI login:

| Provider | Connect with | Scan flag | Code scans | Pentests | Billing |
| --- | --- | --- | :-: | :-: | --- |
| OpenAI | `OPENAI_API_KEY` | `--openai` | ✅ | ✅ | API account |
| Anthropic | `ANTHROPIC_API_KEY` | `--anthropic` | ✅ | ✅ | API account |
| Morph | `MORPH_API_KEY` | `--provider morph` | ✅ | ✅ | Morph a
