# vitejs/vite 发布 v8.4.2

来源: https://github.com/vitejs/vite/releases/tag/v8.4.2

---

### Features

* allow `@vitejs/devtools` 0.9 as peer deps ([#24289](https://github.com/vitejs/vite/issues/24289)) ([54307dd](https://github.com/vitejs/vite/commit/54307dd110ffbeb56efd1738ef6afef0184836f1))
* **cli:** plugin name on cli startup errors ([#24309](https://github.com/vitejs/vite/issues/24309)) ([f728a5f](https://github.com/vitejs/vite/commit/f728a5f3d3b50f4bbd6392c61a6067d8b488b3a0))

### Bug Fixes

* **deps:** update all non-major dependencies ([#24335](https://github.com/vitejs/vite/issues/24335)) ([98c7103](https://github.com/vitejs/vite/commit/98c71031821fe664ba8de27f24c2277d0e689c4e))
* **deps:** update rolldown-related dependencies ([#24341](https://github.com/vitejs/vite/issues/24341)) ([4d017ed](https://github.com/vitejs/vite/commit/4d017ed3ff294b07718a0450f6c29e9ef3110ca8))
* **scanner:** scan imports in Svelte components with `#snippet` ([#24287](https://github.com/vitejs/vite/issues/24287)) ([c126c33](https://github.com/vitejs/vite/commit/c126c33a8bf9d7b7ad0adce2a37d8b434c6a76c3))

### Performance Improvements

* **build:** skip native transform sourcemaps when `build.sourcemap` is false ([#24337](https://github.com/vitejs/vite/issues/24337)) ([1aaf22b](https://github.com/vitejs/vite/commit/1aaf22b72eac22f9234dd83ecb907beaabe0ab41))

### Miscellaneous Chores

* **optimizer:** update outdated esbuild references in scan comments ([#24292](https://github.com/vitejs/vite/issues/24292)) ([ce120fb](https://github.com/vitejs/vite/commit/ce120fb5fb9b00155f9e1746d5a92905ef295d79))
* update virtual modules convention link ([#24323](https://github.com/vitejs/vite/issues/24323)) ([8b76065](https://github.com/vitejs/vite/commit/8b7606553a7d612079e02cd84858e60263f3aa3f))

### Code Refactoring

* **scanner:** reset `scriptRE` lastIndex before matching HTML scripts ([#24304](https://github.com/vitejs/vite/issues/24304)) ([1bec96e](https://github.com/vitejs/vite/commit/1bec96efa7279f8730e8c210076f2b0db8a1d076))

### Tests

* **dev:** add test for ModuleInfo.meta ([#24342](https://github.com/vitejs/vite/issues/24342)) ([9faa0e9](https://github.com/vitejs/vite/commit/9faa0e913ebff23f38cd42e89251d4d2aceeebb8))
* use for-loop consistently over `test.for` and `test.each` ([#24344](https://github.com/vitejs/vite/issues/24344)) ([2b88f0c](https://github.com/vitejs/vite/commit/2b88f0c5c82699e8d600a6b39d5cd8bebe49d2d8))

