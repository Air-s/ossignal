# facebook/react-native 发布 v0.89.1

来源: https://github.com/react/react-native/releases/tag/v0.89.1

---

### Added

#### Android specific
- **React Native DevTools**: `InspectorNetworkReporter.reportRequestStart` overload to report redirects, for networking stacks that replace `NetworkingModule` ([26b4897f61](https://github.com/react/react-native/commit/26b4897f611780d357938891909e426bd6076e5e) by [@huntie](https://github.com/huntie))

#### iOS specific
- **React Native DevTools**: `RCTInspectorNetworkReporter` `maybeStoreResponseBody:body:` method, to store text response previews from Swift ([1dacaec1f1](https://github.com/react/react-native/commit/1dacaec1f106dfa9ec9f0e9652cac79108f8d670) by [@huntie](https://github.com/huntie))
- **React Native DevTools**: `RCTInspectorNetworkReporter` method to report redirects, for networking stacks that replace `RCTNetworking` ([e7ee65e14a](https://github.com/react/react-native/commit/e7ee65e14a49659d03ab6bbe8106d39d819bb607) by [@huntie](https://github.com/huntie))

### Changed
- **React Native DevTools**: Upgrade `react-devtools-core` to 8.0.0 ([48001cdb82](https://github.com/react/react-native/commit/48001cdb8272436d55159e9ae234be372e932d27) by [@huntie](https://github.com/huntie))

#### iOS specific
- **ScrollView**: Apply safe area content padding in the first frame a scroll view draws, not one frame later ([37f43d75e2](https://github.com/react/react-native/commit/37f43d75e2080750ed9bc00e4c031f75b3496aed) by [@huntie](https://github.com/huntie))
- Strip local symbols from the Release prebuilt React and ReactNativeDependencies frameworks ([60170266bb](https://github.com/react/react-native/commit/60170266bb3e2461f8ab3c208d7f911248a1fd7f) by [@chrfalch](https://github.com/chrfalch))

### Fixed
- Fix Fast Refresh losing hook signatures and non-exported components with Metro 0.83.2 and later ([b591ab4a5e](https://github.com/react/react-native/commit/b591ab4a5ebadb89a6c63f5b737f3cf5b7e4b632) by [@robhogan](https://github.com/robhogan))
- **VirtualizedList**: `VirtualizedList` (and `FlatList`/`SectionList`) no longer calls `onLayout` with the layout of `ListEmptyComponent` ([df5c1a1233](https://github.com/react/react-native/commit/df5c1a123325e53ca2e4fb4a11b27b958803b234) by [@kagantemizkan](https://github.com/kagantemizkan))

#### Android specific
- Close stale packager connections when the dev server changes ([1df562ccad](https://github.com/react/react-native/commit/1df562ccadd26f5f23dec8755659f7ea054b879c) by [@vonovak](https://github.com/vonovak))
- Fix a crash loading cookies in apps that depend on OkHttp 5 ([b0c9abbe12](https://github.com/react/react-native/commit/b0c9abbe12cbfff5ef778e04472a1bf2434f4c24) by [@ide](https://github.com/ide))
- Fix the debugger staying connected through the previous Metro server after switching to another one ([bee5288ea8](https://github.com/react/react-native/commit/bee5288ea8070ed48341ba5ac53dc5782fcc5332) by [@vonovak](https://github.com/vonovak))

#### iOS specific
- Preserve Mac Catalyst framework symlinks in the published prebuilt frameworks ([74830437ae](https://github

## README 摘录

<p align="center">
   <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://reactnative.dev/react-native-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="https://reactnative.dev/react-native-light.svg">
      <img alt="React Native logo" src="https://reactnative.dev/react-native-light.svg" height="80">
    </picture>
</p>

<p align="center">
  <strong>Learn once, write anywhere:</strong><br>
  Create native apps for Android, iOS, and more using React
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="React Native is released under the MIT license" /></a>
  <a href="https://www.npmjs.com/package/react-native"><img src="https://img.shields.io/npm/v/react-native.svg?color=blue" alt="Current npm package version" /></a>
  <a href="https://www.npmjs.com/package/react-native"><img src="https://img.shields.io/npm/dm/react-native.svg" alt="Monthly npm downloads" /></a>
  <a href="https://twitter.com/intent/follow?screen_name=reactnative"><img src="https://img.shields.io/badge/Follow_@reactnative-black?logo=x&logoColor=white" alt="Follow @reactnative on X" /></a>
</p>

<h4 align="center">
  <a href="https://reactnative.dev/docs/environment-setup">Getting Started</a>
  <span> · </span>
  <a href="https://reactnative.dev/docs/tutorial">Learn the Basics</a>
  <span> · </span>
  <a href="https://reactnative.dev/showcase">Showcase</a>
  <span> · </span>
  <a href="https://reactnative.dev/docs/contributing">Contribute</a>
  <span> · </span>
  <a href="https://reactnative.dev/help">Community</a>
  <span> · </span>
  <a href="./.github/SUPPORT.md">Support</a>
</h4>

# React Native

React Native lets you build native apps using [React](https://react.dev/). Written
in JavaScript, rendered with native code.

- **Native UI.** React Native primitives render to native platform UI, meaning your app
  uses the same native platform APIs other apps do. Gestures, text scaling, and
  accessibility behave the way users expect on each OS.
- **React, everywhere.** Declarative UI, components, hooks, and Suspense, reused
  across Android, iOS, and [other platforms](https://reactnative.dev/docs/out-of-tree-platforms).
- **Developer Velocity.** See local changes in seconds. Changes to JavaScript code are applied with Fast Refresh, without rebuilding the native app.
- **Extend it yourself.** Native Modules let you call platform code directly from JavaScript, synchronously and type-safe — or reach for [thousands of existing libraries](https://reactnative.directory/).

React Native is developed and supported by many companies and individual core contributors. Find out more on the [React Foundation website](https://react.foundation/).

## Building your first React Native app

Follow the [Getting Started guide](https://reactnative.dev/docs/environment-setup) for a new app, or [Integration with Existing Apps](https://reactnative.dev/docs/integration-with-existing-apps) to adopt React Native incrementally.

### Using a Framework

We believe that the best way to experience React Native is through a Framework, a toolbox with all the necessary APIs to let you build production ready apps. [Expo](https://docs.expo.dev/get-started/set-up-your-environment/) is a production-grade React Native Framework, with file-based routing, a standard library of native modules, and much more.

To create a new Expo project, run the following in your terminal:

    npx create-expo-app@latest

Then follow the rest of [Expo's getting started guide](https://docs.expo.dev/get-started/set-up-your-environment/) to start building.

### Without a Framework

You can also use React Native without a Framework, however we've found that most developers benefit from one — navigation, native dependencies, and platform tooling are problems the ecosystem has already solved. If a Framework doesn't suit your app, follow [Getting Started Without a Framework](https://reactnative.dev/docs/getting-started-without-a-framework).

## Documentation

The full documentation for React Native can be found on our [website](https://reactnative.dev/docs/getting-started).

- [Introduction](https://reactnative.dev/docs/getting-started)
- [Getting Started](https://reactnative.dev/docs/environment-setup)
- [Learn the Basics](https://reactnative.dev/docs/tutorial)
- [Components and APIs](https://reactnative.dev/docs/components-and-apis)
- [UI & Interaction](https://reactnative.dev/docs/style)
- [Native Modules](https://reactnative.dev/docs/native-platform)
- [Debugging](https://reactnative.dev/docs/debugging)
- [Upgrading](https://reactnative.dev/docs/upgrading)
- [Architecture](https://reactnative.dev/architecture/overview)

The source for the React Native docs and website is hosted on a separate repository, [**react/react-native-website**](https://github.com/react/react-native-website).

## Contributing

The main purpose of this repository is to continue evolving React Native core. We want to make contri
