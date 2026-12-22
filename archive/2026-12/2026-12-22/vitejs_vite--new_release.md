# vitejs/vite 发布 v8.4.5

来源: https://github.com/vitejs/vite/releases/tag/v8.4.5

---

### Features

* **css:** support es2026 build target for lightningcss ([#24533](https://github.com/vitejs/vite/issues/24533)) ([530dcb2](https://github.com/vitejs/vite/commit/530dcb2e2bd25f641d058c73b4bf23c0693d7b54))

### Bug Fixes

* **build:** close result on watch errors ([#24226](https://github.com/vitejs/vite/issues/24226)) ([3626087](https://github.com/vitejs/vite/commit/362608769eb5e89c004b333cdbabcd31b1d4a32f))
* **build:** skip directories when locating license files (fix [#24526](https://github.com/vitejs/vite/issues/24526)) ([#24530](https://github.com/vitejs/vite/issues/24530)) ([e7606b8](https://github.com/vitejs/vite/commit/e7606b866480ee91a45ffa1945b3ee1fabba80a1))
* **css:** preserve bare query flags during stylesheet HMR ([#24496](https://github.com/vitejs/vite/issues/24496)) ([ad574d1](https://github.com/vitejs/vite/commit/ad574d13e4fefa0f88694468a82ab565dd7ce5ac))
* **deps:** update all non-major dependencies ([#24529](https://github.com/vitejs/vite/issues/24529)) ([034c7fc](https://github.com/vitejs/vite/commit/034c7fc2648c9d7a4fa3eb38fab4839cb53a2655))
* **deps:** update rolldown-related dependencies ([#24490](https://github.com/vitejs/vite/issues/24490)) ([331f6e0](https://github.com/vitejs/vite/commit/331f6e00fa69ac73d62162a3086bd30fdf55b9d9))
* **dev:** enable sourcemap for native dynamic import vars plugin in dev ([#24538](https://github.com/vitejs/vite/issues/24538)) ([7cd712c](https://github.com/vitejs/vite/commit/7cd712cd3aefdfa731c233ca54ef103551557d3f))
* **dev:** forward `moduleType` to transform hooks from `this.load()` ([#24459](https://github.com/vitejs/vite/issues/24459)) ([7a9c074](https://github.com/vitejs/vite/commit/7a9c074fb4904d3da95be163f2fa3415350c2782))
* **glob:** only clear the current environment's glob matchers on buildStart ([#24367](https://github.com/vitejs/vite/issues/24367)) ([b4f527e](https://github.com/vitejs/vite/commit/b4f527e05879fa5c817e4969901593998dac1161))
* **resolve:** handle browser field false exclusion in resolvePackageEntry ([#24522](https://github.com/vitejs/vite/issues/24522)) ([4fb505c](https://github.com/vitejs/vite/commit/4fb505c78b5c95281fa25f1300155fb5e6fd2ad1))
* **scanner:** don't scan a file twice on Windows when it is also an entry ([#24481](https://github.com/vitejs/vite/issues/24481)) ([b59eb2e](https://github.com/vitejs/vite/commit/b59eb2e6a9d6296c934d781aac9a9b6bc0e7fc22))
* **server:** ignore directories in isFileReadable ([#24414](https://github.com/vitejs/vite/issues/24414)) ([2ac12eb](https://github.com/vitejs/vite/commit/2ac12eba2a23c2424092156227db8e1bef7a2c46))

### Performance Improvements

* **build:** avoid cloning hook options in `injectSsrFlag` ([#24512](https://github.com/vitejs/vite/issues/24512)) ([13e0aba](https://github.com/vitejs/vite/commit/13e0abace379572f8549dadff48dd02875c27f74))
* **build:** avoid quadratic entry chunk lookup in `vite:build-html` ([#24478](https://github.com/vitejs/vite/issues/24478)) ([9ec2b96](https://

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

