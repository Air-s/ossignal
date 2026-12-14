# vitejs/vite 发布 v8.4.3

来源: https://github.com/vitejs/vite/releases/tag/v8.4.3

---

### Features

* **build:** support `chunkImportMap.include` of Rolldown ([#24124](https://github.com/vitejs/vite/issues/24124)) ([24d9285](https://github.com/vitejs/vite/commit/24d9285cf0efc6ec3a73eb3a47b64616acc3c1a9))
* **glob:** point parse errors at the offending argument ([#24362](https://github.com/vitejs/vite/issues/24362)) ([6f76348](https://github.com/vitejs/vite/commit/6f763486cb98fa467abca57560164c3e2411148d))

### Bug Fixes

* add PluginContext.markNotCacheable with a dummy implementation to fix type error ([#24383](https://github.com/vitejs/vite/issues/24383)) ([0151fb8](https://github.com/vitejs/vite/commit/0151fb81e3202bade6e8b62caeafa195f28150fb))
* **build:** escape inline chunk import maps ([#24392](https://github.com/vitejs/vite/issues/24392)) ([b021d81](https://github.com/vitejs/vite/commit/b021d811b97b565993924d8711a1162926ad4d52))
* **bundled-dev:** handle dev engine rejections after the server is closed ([#24281](https://github.com/vitejs/vite/issues/24281)) ([38cc8c9](https://github.com/vitejs/vite/commit/38cc8c97838c2744e3052dbf999025d40243f13b))
* **bundled-dev:** keep the query and hash on emitted asset URLs ([#24305](https://github.com/vitejs/vite/issues/24305)) ([60244e1](https://github.com/vitejs/vite/commit/60244e1fa209bfdfa215d1c2c7eda14a17c896cc))
* **bundled-dev:** run plugin transforms on `?url` CSS (fix [#22863](https://github.com/vitejs/vite/issues/22863)) ([#24302](https://github.com/vitejs/vite/issues/24302)) ([ca32469](https://github.com/vitejs/vite/commit/ca32469c959b7515390db3bb671c196584c6129d))
* **bundled-dev:** update `?init` wasm imports when the wasm file changes ([#24346](https://github.com/vitejs/vite/issues/24346)) ([61ee118](https://github.com/vitejs/vite/commit/61ee1180994bcfe246175e4b3f06bf01d4226770))
* **cli:** clear stale command locks held by inaccessible processes ([#24421](https://github.com/vitejs/vite/issues/24421)) ([0986a91](https://github.com/vitejs/vite/commit/0986a918bcc8a2e9233e94b06842918198e9eadb))
* **css:** omit generated CSS `?url` modules from sourcemaps ([#24435](https://github.com/vitejs/vite/issues/24435)) ([2931c57](https://github.com/vitejs/vite/commit/2931c57098f45865f488d5a1eb2cbca912834a28))
* **deps:** update all non-major dependencies ([#24431](https://github.com/vitejs/vite/issues/24431)) ([694a698](https://github.com/vitejs/vite/commit/694a698c9a8fb92dadbe17999474f5b4aa6a7339))
* **preview:** close the preview server when it fails to start ([#24322](https://github.com/vitejs/vite/issues/24322)) ([f640954](https://github.com/vitejs/vite/commit/f6409546af8c321e4c70bd8dbe2fa5391a529981))
* **server:** load errors were missing the module id ([#24308](https://github.com/vitejs/vite/issues/24308)) ([5213600](https://github.com/vitejs/vite/commit/5213600f6b99c1e2c2c27b931a5cbf985e5baf4b))
* **server:** resolve waitForRequestsIdle on close ([#24434](https://github.com/vitejs/vite/issues/24434)) ([3b79358](https://github.com/vitejs/vite/commit/3b79358d5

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

