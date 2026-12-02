# vitejs/vite 发布 v8.4.1

来源: https://github.com/vitejs/vite/releases/tag/v8.4.1

---

### Features

* **css:** declare style module sizes to Rolldown ([#24230](https://github.com/vitejs/vite/issues/24230)) ([b7462b4](https://github.com/vitejs/vite/commit/b7462b45d30e0059334324febcc4ff01d7ccd190))
* **types:** expose `ResolvedEnvironmentOptions` ([#24285](https://github.com/vitejs/vite/issues/24285)) ([e0954f2](https://github.com/vitejs/vite/commit/e0954f2a6aa2c93562e53f84df5b9838d23ceb3d))

### Bug Fixes

* **deps:** update @polka/compression to 1.0.0-next.28 ([#24267](https://github.com/vitejs/vite/issues/24267)) ([14c7399](https://github.com/vitejs/vite/commit/14c73999a67cf498c028ef169f3f5345ddb4ec6c))
* **deps:** update all non-major dependencies ([#24252](https://github.com/vitejs/vite/issues/24252)) ([781d558](https://github.com/vitejs/vite/commit/781d55843e9a51d324a844b66c6e485d14a9a22c))
* **deps:** update rolldown-related dependencies ([#24191](https://github.com/vitejs/vite/issues/24191)) ([bd60bef](https://github.com/vitejs/vite/commit/bd60bef4932adf497c477fcb208f30fbcb58dc69))
* **dev:** set `external: false` by default for `this.resolve` ([#24246](https://github.com/vitejs/vite/issues/24246)) ([a19c577](https://github.com/vitejs/vite/commit/a19c5779496c953a14c2631333ce6342c65323c2))
* fallback to non-wasm es-module-lexer if wasm simd is not available ([#24234](https://github.com/vitejs/vite/issues/24234)) ([fe22a73](https://github.com/vitejs/vite/commit/fe22a738265a85ca063572b4159a4d4b7c2c125b))
* merge environment level configs properly in `mergeConfig` ([#24229](https://github.com/vitejs/vite/issues/24229)) ([10889fa](https://github.com/vitejs/vite/commit/10889fad8973de24900212c2c487de433aa66763))
* treat `bun` as a runtime builtin, not a node builtin ([#24228](https://github.com/vitejs/vite/issues/24228)) ([6761388](https://github.com/vitejs/vite/commit/6761388d0d19d2389ad13470053f1915649b833f))

### Performance Improvements

* **build:** avoid the descriptor round-trip when injecting the `ssr` flag ([#24239](https://github.com/vitejs/vite/issues/24239)) ([181a3a7](https://github.com/vitejs/vite/commit/181a3a747347a22ceb30491b38e9f58ea26a5efc))

### Miscellaneous Chores

* follow up on es-module-lexer wasm SIMD fallback ([#24271](https://github.com/vitejs/vite/issues/24271)) ([b0fee68](https://github.com/vitejs/vite/commit/b0fee6802283b2d06e700103f41d68635ec2a29a))
* remove stale notes about unsupported rolldown options ([#24253](https://github.com/vitejs/vite/issues/24253)) ([1738d4f](https://github.com/vitejs/vite/commit/1738d4fe7a34e242202d35d51c79a981bde896b0))

### Code Refactoring

* **dev:** options for hooks always exist ([#24257](https://github.com/vitejs/vite/issues/24257)) ([19d86c3](https://github.com/vitejs/vite/commit/19d86c3ce630949e2db456cced912d61a35f2ec8))
* **utils:** replace find with some ([#24220](https://github.com/vitejs/vite/issues/24220)) ([f6c7ba4](https://github.com/vitejs/vite/commit/f6c7ba4286439727aac6d00fdb4d3c923b3e0fbc))

### Tests

* close environment properly after tests ([#24260]
