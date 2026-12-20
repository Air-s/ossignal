# openhackai/OpenHack

来源: https://github.com/openhackai/OpenHack

---

The #1 Open Source Pentest Harness

## README 摘录

# OpenHack

OpenHack is a local AI security scanner. It reviews source code, and it pentests running web apps you are authorized to test. Pick a project or a target, connect your AI provider, and review findings in a browser dashboard or your terminal.

![OpenHack v2 demo showing onboarding, scanning, and reviewing findings](docs/assets/openhack-v2-demo.gif)

OpenHack does two things:

- **Source scans** map your codebase, assign focused source reviews, challenge each candidate finding, and judge the evidence. A confirmed finding comes with a proof of concept to run yourself.
- **Pentests** test a running web app from the outside in a Docker sandbox, have each finding reproduced by a separate agent, and write and run a proof of concept. See [Pentests](#pentests) and the [benchmarks](https://openhack.com/benchmarks).

Scan history, findings, notes, and configuration stay in your local workspace. No account is needed. The selected AI provider processes the source excerpts or requests needed for each review.

## Install

On macOS or Linux:

```sh
curl -fsSL https://install.openhack.com | sh
```

The installer currently selects **v2.1.1**. It detects your OS and processor, downloads the matching GitHub release archive, verifies its SHA-256 checksum, and installs `openhack` in `~/.local/bin`. License notices are preserved in `~/.local/bin/openhack-licenses`. It needs no sudo, does not modify shell profiles, and does not start the app automatically. If needed, add the directory to your current terminal's PATH:

```sh
export PATH="$HOME/.local/bin:$PATH"
openhack
```

To select a version or installation directory:

```sh
curl -fsSL https://install.openhack.com | sh -s -- --version 2.1.1 --install-dir "$HOME/.local/bin"
```

**Release status:** [v2.1.1 is available](https://github.com/openhackai/OpenHack/releases/tag/v2.1.1) for macOS and Linux. Both macOS builds are Developer ID signed and Apple notarized. Windows downloads are deferred until publisher signing is ready. Earlier releases use the previous harness and are not installed by this script.

To install manually, use the standalone downloads on [GitHub Releases](https://github.com/openhackai/OpenHack/releases). Choose the archive matching your operating system and processor:

| Operating system | Processor | Archive suffix |
| --- | --- | --- |
| macOS | Apple Silicon | `darwin-arm64.tar.gz` |
| macOS | Intel | `darwin-x64.tar.gz` |
| Linux | ARM64 | `linux-arm64.tar.gz` |
| Linux | x64 | `linux-x64.tar.gz` |

The standalone executable includes the Bun runtime, dashboard assets and the pentest engine. It requires no separate Bun, Node.js, Python, or package installation; pentests also need Docker (see [Pentests](#pentests)). Linux archives target glibc systems; Alpine/musl is not supported by these builds.

Extract the archive, then run `openhack`. You can place the executable in a directory on your `PATH` to run it from any terminal. Archives also include licenses and a build manifest; a separate SHA-256 checksum file accompanies each download.

An AI provider is required to scan. API-key mode needs no additional provider software. To use a Codex or Claude Code subscription, install and sign in to that provider's official CLI.

## Start your first scan

```sh
openhack
```

OpenHack opens the dashboard at **http://127.0.0.1:6969**. The inline setup walks you through four steps:

1. **Connect a provider.** Use an existing Codex or Claude Code login, save an API key (OpenAI, Anthropic, Morph, or a hosted service such as OpenRouter, Together AI, Fireworks AI, Groq, DeepSeek, Mistral AI, xAI or Cerebras), or add another OpenAI-compatible endpoint.
2. **Choose a model.** Pick one the provider lists, or type a model ID.
3. **Choose a project.** Browse with the native folder chooser or enter a directory path. On systems without a native chooser, use the built-in folder browser. You can skip this and scan later.
4. **Start the scan.** Review the settings and follow the scan's progress.

After setup, **Run scan** opens a page where you pick a project you scanned before or another folder, and the provider and model for that scan.

The dashboard runs in the background. Closing the browser leaves it running; running `openhack` again reopens it. Use `openhack --no-open` to start it without opening a browser, or `openhack --port 6970` to choose another port.

## Providers

| Provider | Authentication | Billing |
| --- | --- | --- |
| OpenAI API | OpenAI API key | Your API account |
| Anthropic API | Anthropic API key | Your API account |
| Morph | Morph API key | Your Morph account |
| Hosted OpenAI-compatible services | An API key for OpenRouter, Together AI, Fireworks AI, Groq, DeepSeek, Mistral AI, xAI or Cerebras | That service's account |
| Custom endpoint | Any other OpenAI-compatible API (Chat Completions or Responses), with a bearer key, a key in another header, or no key | Wherever the endpoint bills |
| Codex | Official Codex CLI login | ChatGPT plan limits or 
