# oven-sh/bun 发布 bun-v1.5.0

来源: https://github.com/oven-sh/bun/releases/tag/bun-v1.5.0

---

To install Bun v1.5
```bash
curl -fsSL https://bun.com/install | bash
# or you can use npm
# npm install -g bun
```

Windows:
```bash
powershell -c "irm bun.com/install.ps1|iex"
```

To upgrade to Bun v1.5.0:
```bash
bun upgrade
```

Read the [blog post](https://bun.com/1.5):
<a href="https://bun.com/1.5">
<img width="1200" height="630" alt="Bun 1.5" src="https://bun.com/og/blog/bun-v1.5.png" />
</a>

### Thank you

Bun is free, open source, and MIT-licensed. We receive a lot of contributions from the community, and we'd like to thank everyone who fixed a bug or contributed since Bun v1.4.

- [@0xh3x](https://github.com/0xh3x)
- [@1cedsoda](https://github.com/1cedsoda)
- [@alex-mextner](https://github.com/alex-mextner)
- [@alii](https://github.com/alii)
- [@ankur-arch](https://github.com/ankur-arch)
- [@aphrody-dev](https://github.com/aphrody-dev)
- [@Artoria2e5](https://github.com/Artoria2e5)
- [@bompus](https://github.com/bompus)
- [@C0casio45](https://github.com/C0casio45)
- [@cirospaciari](https://github.com/cirospaciari)
- [@CliffLin](https://github.com/CliffLin)
- [@davidhevn](https://github.com/davidhevn)
- [@deepshekhardas](https://github.com/deepshekhardas)
- [@Dex4Sure](https://github.com/Dex4Sure)
- [@dylan-conway](https://github.com/dylan-conway)
- [@eastlondoner](https://github.com/eastlondoner)
- [@EffortlessSteven](https://github.com/EffortlessSteven)
- [@eriklangille](https://github.com/eriklangille)
- [@filipesarturi](https://github.com/filipesarturi)
- [@fredluz](https://github.com/fredluz)
- [@gerardp](https://github.com/gerardp)
- [@gohryt](https://github.com/gohryt)
- [@himself65](https://github.com/himself65)
- [@hughescr](https://github.com/hughescr)
- [@ig-ant](https://github.com/ig-ant)
- [@Jarred-Sumner](https://github.com/Jarred-Sumner)
- [@jdjkelly](https://github.com/jdjkelly)
- [@jecquas](https://github.com/jecquas)
- [@jobansd](https://github.com/jobansd)
- [@jvitormelo](https://github.com/jvitormelo)
- [@kernoeb](https://github.com/kernoeb)
- [@KilianB](https://github.com/KilianB)
- [@MarshallOfSound](https://github.com/MarshallOfSound)
- [@Neekoras](https://github.com/Neekoras)
- [@nikeee](https://github.com/nikeee)
- [@nikelborm](https://github.com/nikelborm)
- [@ousamabenyounes](https://github.com/ousamabenyounes)
- [@pjb3](https://github.com/pjb3)
- [@RajeshKumar11](https://github.com/RajeshKumar11)
- [@ralyodio](https://github.com/ralyodio)
- [@RubenPari](https://github.com/RubenPari)
- [@sorenbs](https://github.com/sorenbs)
- [@sosukesuzuki](https://github.com/sosukesuzuki)
- [@steipete](https://github.com/steipete)
- [@SyMind](https://github.com/SyMind)
- [@zigazajc007](https://github.com/zigazajc007)


## README 摘录

<p align="center">
  <a href="https://bun.com"><img src="https://github.com/user-attachments/assets/50282090-adfd-4ddb-9e27-c30753c6b161" alt="Logo" height=170></a>
</p>
<h1 align="center">Bun</h1>

<p align="center">
<a href="https://bun.com/discord" target="_blank"><img height=20 src="https://img.shields.io/discord/876711213126520882" /></a>
<img src="https://img.shields.io/github/stars/oven-sh/bun" alt="stars">
<a href="https://twitter.com/jarredsumner/status/1542824445810642946"><img src="https://img.shields.io/static/v1?label=speed&message=fast&color=success" alt="Bun speed" /></a>
</p>

<div align="center">
  <a href="https://bun.com/docs">Documentation</a>
  <span>&nbsp;&nbsp;•&nbsp;&nbsp;</span>
  <a href="https://bun.com/discord">Discord</a>
  <span>&nbsp;&nbsp;•&nbsp;&nbsp;</span>
  <a href="https://github.com/oven-sh/bun/issues/new">Issues</a>
  <span>&nbsp;&nbsp;•&nbsp;&nbsp;</span>
  <a href="https://github.com/oven-sh/bun/issues/159">Roadmap</a>
  <br />
</div>

### [Read the docs →](https://bun.com/docs)

## What is Bun?

Bun is an all-in-one toolkit for JavaScript and TypeScript apps. It ships as a single executable called `bun`.

At its core is the _Bun runtime_, a fast JavaScript runtime designed as **a drop-in replacement for Node.js**. It's written in Rust and powered by JavaScriptCore under the hood, dramatically reducing startup times and memory usage.

```bash
bun run index.tsx             # TS and JSX supported out-of-the-box
```

The `bun` command-line tool also implements a test runner, script runner, and Node.js-compatible package manager. Instead of 1,000 node_modules for development, you only need `bun`. Bun's built-in tools are significantly faster than existing options and usable in existing Node.js projects with little to no changes.

```bash
bun test                      # run tests
bun run start                 # run the `start` script in `package.json`
bun install <pkg>             # install a package
bunx cowsay 'Hello, world!'   # execute a package
```

## Install

Bun supports Linux (x64 & arm64), macOS (x64 & Apple Silicon), and Windows (x64 & arm64).

> **Linux users** — Kernel version 5.6 or higher is strongly recommended, but the minimum is 5.1.

> **x64 users** — if you see "illegal instruction" or similar errors, check our [CPU requirements](https://bun.com/docs/installation#cpu-requirements)

```sh
# with install script (recommended)
curl -fsSL https://bun.com/install | bash

# on windows
powershell -c "irm bun.sh/install.ps1 | iex"

# with npm
npm install -g bun

# with Homebrew
brew tap oven-sh/bun
brew install bun

# with Docker
docker pull oven/bun
docker run --rm --init --ulimit memlock=-1:-1 oven/bun
```

### Upgrade

To upgrade to the latest version of Bun, run:

```sh
bun upgrade
```

Bun automatically releases a canary build on every commit to `main`. To upgrade to the latest canary build, run:

```sh
bun upgrade --canary
```

[View canary build](https://github.com/oven-sh/bun/releases/tag/canary)

## Quick links

- Intro
  - [What is Bun?](https://bun.com/docs/index)
  - [Installation](https://bun.com/docs/installation)
  - [Quickstart](https://bun.com/docs/quickstart)
  - [TypeScript](https://bun.com/docs/typescript)
  - [TypeScript 6](https://bun.com/docs/typescript-6)

- Templating
  - [`bun init`](https://bun.com/docs/runtime/templating/init)
  - [`bun create`](https://bun.com/docs/runtime/templating/create)

- Runtime
  - [`bun run`](https://bun.com/docs/runtime/index)
  - [File types (Loaders)](https://bun.com/docs/runtime/file-types)
  - [JSX](https://bun.com/docs/runtime/jsx)
  - [Environment variables](https://bun.com/docs/runtime/environment-variables)
  - [Bun APIs](https://bun.com/docs/runtime/bun-apis)
  - [Web APIs](https://bun.com/docs/runtime/web-apis)
  - [Node.js compatibility](https://bun.com/docs/runtime/nodejs-compat)
  - [Plugins](https://bun.com/docs/runtime/plugins)
  - [Watch mode / Hot Reloading](https://bun.com/docs/runtime/watch-mode)
  - [Module resolution](https://bun.com/docs/runtime/module-resolution)
  - [Auto-install](https://bun.com/docs/runtime/auto-install)
  - [bunfig.toml](https://bun.com/docs/runtime/bunfig)
  - [Debugger](https://bun.com/docs/runtime/debugger)
  - [REPL](https://bun.com/docs/runtime/repl)
  - [$ Shell](https://bun.com/docs/runtime/shell)

- Package manager
  - [`bun install`](https://bun.com/docs/pm/cli/install)
  - [`bun add`](https://bun.com/docs/pm/cli/add)
  - [`bun remove`](https://bun.com/docs/pm/cli/remove)
  - [`bun update`](https://bun.com/docs/pm/cli/update)
  - [`bun link`](https://bun.com/docs/pm/cli/link)
  - [`bun pm`](https://bun.com/docs/pm/cli/pm)
  - [`bun outdated`](https://bun.com/docs/pm/cli/outdated)
  - [`bun publish`](https://bun.com/docs/pm/cli/publish)
  - [`bun patch`](https://bun.com/docs/pm/cli/patch)
  - [`bun why`](https://bun.com/docs/pm/cli/why)
  - [`bun audit`](https://bun.com/docs/pm/cli/audit)
  - [`bun info`](https://bun.com/docs/pm/cli/info)
  - [Global cach
