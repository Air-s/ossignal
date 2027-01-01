# farrashaykar/not-just-x

来源: https://github.com/farrashaykar/not-just-x

---

Anti-slop and humanizer skill for every medium: English and Indonesian, with beta Mandarin, Japanese, Korean and French. Detects machine-made habits, keeps facts and voice. No frontier model required.

## README 摘录

<p align="center">
  <img src="docs/assets/banner.svg" alt="not-just-x: anti-slop and humanizer for every medium" width="100%">
</p>

<p align="center">
  <a href="https://github.com/farrashaykar/not-just-x/actions/workflows/test.yml"><img src="https://github.com/farrashaykar/not-just-x/actions/workflows/test.yml/badge.svg" alt="tests"></a>
  <a href="https://github.com/farrashaykar/not-just-x/releases/latest"><img src="https://img.shields.io/github/v/release/farrashaykar/not-just-x?label=version&color=0f172a" alt="latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License: MIT"></a>
  <a href="https://nodejs.org"><img src="https://img.shields.io/badge/node-%E2%89%A520-339933.svg" alt="Node.js 20 or newer"></a>
  <img src="https://img.shields.io/badge/dependencies-0-blue.svg" alt="Zero dependencies">
  <a href="#what-it-handles"><img src="https://img.shields.io/badge/languages-EN%20%7C%20ID%20%7C%20ZH%20%7C%20JA%20%7C%20KO%20%7C%20FR%20beta-7c3aed.svg" alt="English, Indonesian, Chinese, Japanese, Korean and French"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-yellow.svg" alt="PRs welcome"></a>
</p>

<p align="center">
  <a href="https://www.npmjs.com/package/not-just-x"><img src="https://img.shields.io/npm/v/not-just-x?label=npm&color=CB4007&logo=npm" alt="npm version"></a>
  <a href="https://www.npmjs.com/package/not-just-x"><img src="https://img.shields.io/npm/dm/not-just-x?label=downloads&color=CB3837&logo=npm" alt="npm downloads"></a>
  <a href="https://github.com/farrashaykar/not-just-x/stargazers"><img src="https://img.shields.io/github/stars/farrashaykar/not-just-x?label=stars&color=0f172a" alt="GitHub stars"></a>
  <a href="https://upstar.dev/t/agent-skills"><img src="https://img.shields.io/badge/Upstar-%235%20Agent%20skills%20this%20week-0f172a?style=flat" alt="Upstar: #5 in Agent skills this week (Dec 24-30, 2026)"></a>
  <a href="#install"><img src="https://img.shields.io/badge/Claude%20Code-plugin-8A2BE2.svg" alt="Claude Code plugin"></a>
</p>

<p align="center">
  <a href="https://clawhub.ai/farrashaykar/skills/not-just-x"><img src="https://img.shields.io/badge/ClawHub-listed-ff6a3d.svg" alt="ClawHub"></a>
  <a href="https://toolindex.org/tools/not-just-x/"><img src="https://toolindex.org/badges/not-just-x.svg" alt="Listed in ToolIndex" height="20" width="156"></a>
  <a href="https://trendoday.com/github/repo/farrashaykar/not-just-x"><img src="https://trendoday.com/badge/github/repo/farrashaykar/not-just-x.svg?size=s&style=flat" alt="Trendoday: best rank #3 on Rising, 28 Dec 2026"></a>
  <a href="https://skillsdepository.com/skills/gh-farrashaykar-not-just-x/"><img src="https://skillsdepository.com/badges/scan-a.svg" alt="Skills Depository: scan A"></a>
</p>

<p align="center">
  <a href="https://github.com/farrashaykar/not-just-x/issues"><img src="https://img.shields.io/badge/support-GitHub%20issues-181717.svg?logo=github" alt="Support: GitHub issues"></a>
  <a href="#tested-models-and-harnesses"><img src="https://img.shields.io/badge/harness%20%26%20IDE-Claude%20Code%20%7C%20OpenCode%20%7C%20any%20agent-8A2BE2.svg" alt="Harness and IDE: Claude Code, OpenCode or any agent"></a>
  <a href="#toolbox"><img src="https://img.shields.io/badge/interfaces-CLI%20%7C%20MCP%20%7C%20Action-blue.svg" alt="Interfaces: CLI, MCP server and GitHub Action"></a>
</p>

<p align="center">
  <a href="https://upstar.dev/r/farrashaykar/not-just-x"><picture><source media="(prefers-color-scheme: dark)" srcset="https://upstar.dev/badge/farrashaykar/not-just-x/day/claude-code-dark.svg"><img alt="Upstar: #1 Riser Of The Day in Claude Code, December 28, 2026" src="https://upstar.dev/badge/farrashaykar/not-just-x/day/claude-code.svg" width="250" height="55"></picture></a>
</p>

<p align="center">
  <strong>English</strong> &middot; <a href="README.id.md">Bahasa Indonesia</a> &middot; <a href="README.ms.md">Bahasa Melayu</a> &middot; <a href="README.es.md">Español</a> &middot; <a href="README.ja.md">日本語</a> &middot; <a href="README.zh.md">简体中文</a>
</p>

# not-just-x

An anti-slop and humanizer skill for every medium, in English, Indonesian and Mandarin Chinese, with beta packs for Japanese, Korean and French.

It finds the habits that make text sound machine-made, explains why, and rewrites them so they read like a careful person wrote them. Facts stay where they are. It works on prose, captions, product pages, career documents, papers, code comments and developer text, UI strings, documentation, prompts and data narratives. One skill folder, plain Markdown references, small Node scripts, zero dependencies.

The name comes from the sentence every model loves: "It's not just X, it's Y."

**You don't need a frontier model to avoid AI slop or write like a person.** The rules, checks and rewrite guidance live in plain files and small scripts, so they work alongside the model you already use.

## Proof at a glance

| Signal | Result |

