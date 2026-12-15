# vitejs/vite 发布 v8.4.4

来源: https://github.com/vitejs/vite/releases/tag/v8.4.4

---

### Features

* point worker options and /public import errors at the source position ([#24451](https://github.com/vitejs/vite/issues/24451)) ([6a8f984](https://github.com/vitejs/vite/commit/6a8f984ec731699cf80df0c96f860bcc90f2ab90))

### Bug Fixes

* **asset:** watch imported assets in bundled mode ([#23944](https://github.com/vitejs/vite/issues/23944)) ([82f8375](https://github.com/vitejs/vite/commit/82f837530346f6525f562197c915a5af3b8cee44))
* **bundled-dev:** fallback page races ([#24365](https://github.com/vitejs/vite/issues/24365)) ([14b916a](https://github.com/vitejs/vite/commit/14b916a0e8bb6076b9852fc8cc45164fe317fb60))
* **deps:** update rolldown-related dependencies ([#24432](https://github.com/vitejs/vite/issues/24432)) ([9a95c18](https://github.com/vitejs/vite/commit/9a95c1878fb46f888150c3e456dfade2e2c5cc83))
* **glob:** enable sourcemap for native import glob plugin in dev ([#24441](https://github.com/vitejs/vite/issues/24441)) ([7394ece](https://github.com/vitejs/vite/commit/7394eced5cd0d543f6682fe66091a8931b7e8e1f))
* **server:** also apply `server.sourcemapIgnoreList` to `ignoreList` ([#24444](https://github.com/vitejs/vite/issues/24444)) ([bd5e13e](https://github.com/vitejs/vite/commit/bd5e13e2ef244921c6c5b4677dd6dc9e68be9d01))

### Code Refactoring

* **server:** use `environment.warmupRequest` in HTML pre-transform ([#24388](https://github.com/vitejs/vite/issues/24388)) ([d8e6228](https://github.com/vitejs/vite/commit/d8e6228a91303d3dcbf9e259fb6af7c1a487e9b3))

### Tests

* use for-loop consistently over `describe.for` and `describe.each` ([#24439](https://github.com/vitejs/vite/issues/24439)) ([c271288](https://github.com/vitejs/vite/commit/c271288a5bde1c9231fd65d1ebc4ee38f1709c8f))


## README 摘录

<p align="center">
  <br>
  <br>
  <a href="https://vite.dev" target="_blank" rel="noopener noreferrer">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://vite.dev/vite-light.svg">
      <source media="(prefers-color-scheme: light)" srcset="https://vite.dev/vite-dark.svg">
      <img alt="vite logo" src="https://vite.dev/vite-dark.svg" height="60">
    </picture>
  </a>
  <br>
  <br>
</p>
<br/>
<p align="center">
  <a href="https://npmjs.com/package/vite"><img src="https://img.shields.io/npm/v/vite.svg" alt="npm package"></a>
  <a href="https://nodejs.org/en/about/previous-releases"><img src="https://img.shields.io/node/v/vite.svg" alt="node compatibility"></a>
  <a href="https://github.com/vitejs/vite/actions/workflows/ci.yml"><img src="https://github.com/vitejs/vite/actions/workflows/ci.yml/badge.svg?branch=main" alt="build status"></a>
  <a href="https://chat.vite.dev"><img src="https://img.shields.io/badge/chat-discord-blue?style=flat&logo=discord" alt="discord chat"></a>
</p>
<br/>

# Vite ⚡

> Next Generation Frontend Tooling

- 💡 Instant Server Start
- ⚡️ Lightning Fast HMR
- 🛠️ Rich Features
- 📦 Optimized Build
- 🔩 Universal Plugin Interface
- 🔑 Fully Typed APIs

Vite (French word for "quick", pronounced [`/viːt/`](https://cdn.jsdelivr.net/gh/vitejs/vite@main/docs/public/vite.mp3), like "veet") is a build tool that aims to provide a faster and leaner development experience for modern web projects. It consists of two major parts:

- A dev server that provides [rich feature enhancements](https://vite.dev/guide/features) over [native ES modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules), for example extremely fast [Hot Module Replacement (HMR)](https://vite.dev/guide/features#hot-module-replacement).

- A build command that bundles your code with [Rolldown](https://rolldown.rs), pre-configured to output highly optimized static assets for production.

In addition, Vite is highly extensible via its [Plugin API](https://vite.dev/guide/api-plugin.html) and [JavaScript API](https://vite.dev/guide/api-javascript.html) with full typing support.

[Read the Docs to Learn More](https://vite.dev).

## Packages

| Package                                         | Version (click for changelogs)                                                                                                    |
| ----------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------- |
| [vite](packages/vite)                           | [![vite version](https://img.shields.io/npm/v/vite.svg?label=%20)](packages/vite/CHANGELOG.md)                                    |
| [@vitejs/plugin-legacy](packages/plugin-legacy) | [![plugin-legacy version](https://img.shields.io/npm/v/@vitejs/plugin-legacy.svg?label=%20)](packages/plugin-legacy/CHANGELOG.md) |
| [create-vite](packages/create-vite)             | [![create-vite version](https://img.shields.io/npm/v/create-vite.svg?label=%20)](packages/create-vite/CHANGELOG.md)               |

## Contribution

See [Contributing Guide](CONTRIBUTING.md).

## License

[MIT](LICENSE).

## Sponsors

<p align="center">
  <a target="_blank" href="https://github.com/sponsors/vitejs">
    <img alt="sponsors" src="https://sponsors.vite.dev/sponsors.svg">
  </a>
</p>

