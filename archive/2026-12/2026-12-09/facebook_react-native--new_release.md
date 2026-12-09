# facebook/react-native 发布 v0.89.0

来源: https://github.com/react/react-native/releases/tag/v0.89.0

---

### Breaking
- **Accessibility**: `AccessibilityState::selected` is now `std::optional<bool>` in C++ props, preserving an unset `selected` instead of coercing it to `false` ([af4d8eb08a](https://github.com/react/react-native/commit/af4d8eb08ad0d73f98adaa2cab5f4516ca74e875) by Calvin Liu)
- **Assets**: Remove `react-native/assets-registry`. Use `AssetRegistry` from `react-native` and `react-native/asset-utils` instead. ([56c48ac0eb](https://github.com/react/react-native/commit/56c48ac0eb5380eb43494873ba68361d40a9a009) by [@huntie](https://github.com/huntie))
- **Babel**: Turn off `babel/plugin-transform-destructuring` plugin ([73711b301e](https://github.com/react/react-native/commit/73711b301e5b49b8f4850300440209284f4aa27a) by [@retyui](https://github.com/retyui))
- **C++**: Remove deprecated `react/renderer/graphics/Geometry.h` and `react/renderer/graphics/conversions.h`; include `<React/Graphics.h>` or `<React/RendererCore.h>` instead ([1449daad5e](https://github.com/react/react-native/commit/1449daad5e133c80fd643caccf9633201cb4c4f9) by [@j-piasecki](https://github.com/j-piasecki))
- **CLI**: `react-native/community-cli-plugin` will no longer be auto-detected from `react-native`. It must now be specified in `devDependencies`. ([b26baaeba0](https://github.com/react/react-native/commit/b26baaeba026f34963656a8daec7f5f494253160) by [@huntie](https://github.com/huntie))
- **CLI**: Platform registration config for the Community CLI is removed from the `react-native` package. No breaking change with `react-native-community/cli` 21.x (required). ([be9fbdd0d5](https://github.com/react/react-native/commit/be9fbdd0d59ffd88992f16523b5fbfe9db709e6a) by [@huntie](https://github.com/huntie))
- **Image**: Fix explicit `fadeDuration` being ignored on newly created `Image`s ([98d6795e6d](https://github.com/react/react-native/commit/98d6795e6d8cc42b5a854d64b45ec81fd6b96962) by [@bartlomiejbloniarz](https://github.com/bartlomiejbloniarz))
- **JavaScript API**: Mark `unstable_batchedUpdates` as deprecated ([f6fc189b8c](https://github.com/react/react-native/commit/f6fc189b8c264e795a6c069148f3923fdce7eadc) by [@retyui](https://github.com/retyui))
- **VirtualizedList**: Fix `SectionList` and `VirtualizedSectionList` `scrollToLocation` to account for section headers and sticky headers correctly. ([0c35f57447](https://github.com/react/react-native/commit/0c35f574474abc80864753b76759816eec131dd9) by [@amroaltah](https://github.com/amroaltah))

#### Android specific
- **C++**: Remove deprecated `rncore.h`; include `FBReactNativeSpec.h` and call `FBReactNativeSpec_ModuleProvider` instead ([d63648bac6](https://github.com/react/react-native/commit/d63648bac6f1e10cdb2203515111cd3492562f18) by [@javache](https://github.com/javache))
- **New Architecture**: Remove `DefaultNewArchitectureEntryPoint.bridgelessEnabled` and the deprecated three-argument `load(turboModulesEnabled, fabricEnabled, bridgelessEnabled)` overload; bridgeless is always enabled in the New Archit
