# facebook/react-native 发布 v0.88.2

来源: https://github.com/react/react-native/releases/tag/v0.88.2

---

### Changed

#### Android specific

- **Networking**: `fetch` responses are no longer Base64-encoded for DevTools when no debugger is attached ([fc9c8a7bc6](https://github.com/react/react-native/commit/fc9c8a7bc64cfb065fabcae8b09c3c92d21f0913) by [@hryhoriiK97](https://github.com/hryhoriiK97))

### Fixed

- **Runtime**: Fix deadlock in `RuntimeScheduler` when a task destructor schedules work while the queues are cleared after an error ([3181abc5c9](https://github.com/react/react-native/commit/3181abc5c9b0143090125d726e42aee4269d10b4) by [@hcbylmz](https://github.com/hcbylmz))
- **Touch Handling**: Fix the responder not being released when a touch ends after its view unmounted ([f754dbd20a](https://github.com/react/react-native/commit/f754dbd20a8548cddfa548815a6e1f4bb25b6443) by [@lazerg](https://github.com/lazerg))

#### Android specific

- **Accessibility**: Removing `accessibilityValue` no longer leaves its text in the content description or drops the `accessibilityLabel` ([25b05acd73](https://github.com/react/react-native/commit/25b05acd736249e2c0750034af8618a35461d085) by [@lazerg](https://github.com/lazerg))
- **Hermes**: Fix Hermes source builds after the Hermes repository move ([f6a5042c84](https://github.com/react/react-native/commit/f6a5042c8445c29d169a8b0a641fdd5e47794ecd) by [@javache](https://github.com/javache))
- **Renderer**: Fix `addViewAt` crash when a view that a parent still holds with `startViewTransition` is inserted into another parent ([45152f1f85](https://github.com/react/react-native/commit/45152f1f853541d8db3a24f34ff439ebf9b388b6) by [@pawicao](https://github.com/pawicao))
- **Text**: Draw text decorations after a text update that did not change the view's frame ([7b6e7909b1](https://github.com/react/react-native/commit/7b6e7909b1c40d101f919105d50df6b22134edfa) by [@tshmieldev](https://github.com/tshmieldev))
- **Text**: The last line no longer disappears on Android 15+ when a font's glyphs overhang their advance (ReactTextView now breaks lines on advances, matching measurement) ([dcdb52bc80](https://github.com/react/react-native/commit/dcdb52bc80873c3d6697d930a28add09c542d073) by [@idoyana](https://github.com/idoyana))
- **UIManager**: Avoid unnecessary getConstantsForViewManager calls during UIManager initialization. ([da7c29f6d7](https://github.com/react/react-native/commit/da7c29f6d747ab296c9f8f7d0066ae2aca741ef5) by [@fairysword](https://github.com/fairysword))
- **ViewManagers**: Do not key `WeakHashMap` by `Integer` as preparation for JEP-401 ([375d0a97cd](https://github.com/react/react-native/commit/375d0a97cd16fdb74bfd173cb4991e11ac0b690b) by [@Yqwed](https://github.com/Yqwed))

#### iOS specific

- **DeviceInfo**: Fix a crash in `NativeDeviceInfo.getConstants` caused by a data race on the cached constants ([5534fd964f](https://github.com/react/react-native/commit/5534fd964feacff2e3b681e344ce0812f0497d85) by [@lazerg](https://github.com/lazerg))
- **React Native DevTools**: Fix potential crash when truncating pr
