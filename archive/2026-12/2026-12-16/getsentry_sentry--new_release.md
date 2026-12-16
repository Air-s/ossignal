# getsentry/sentry 发布 26.12.0

来源: https://github.com/getsentry/sentry/releases/tag/26.12.0

---

### Breaking Changes 🛠

- (api) Move the response cache and retry policy out of @sentry/api/client by @BYK with @sentry-junior in [#132687](https://github.com/getsentry/sentry/pull/132687)
- (scraps) Require accessible names for SegmentedControl and Tabs by @TkDodo in [#133191](https://github.com/getsentry/sentry/pull/133191)

### New Features ✨

#### Ab

- Support presigned URLs for artifact bundle redirects by @lcian in [#134671](https://github.com/getsentry/sentry/pull/134671)
- Add simple migration of artifact bundles to Objectstore by @lcian in [#133450](https://github.com/getsentry/sentry/pull/133450)
- Write artifact bundles to Objectstore by @lcian in [#131772](https://github.com/getsentry/sentry/pull/131772)
- Read artifact bundles from Objectstore by @lcian in [#131268](https://github.com/getsentry/sentry/pull/131268)
- Add nullable Objectstore fields to artifact bundles by @lcian in [#131802](https://github.com/getsentry/sentry/pull/131802)

#### Aci

- Draw anomaly detection lines on slack chart by @RudraPatel2003 in [#134242](https://github.com/getsentry/sentry/pull/134242)
- Draw percent threshold lines on slack chart by @RudraPatel2003 in [#134241](https://github.com/getsentry/sentry/pull/134241)
- Add open periods below slack chart by @RudraPatel2003 in [#134240](https://github.com/getsentry/sentry/pull/134240)
- Add threshold band shading to slack chart by @RudraPatel2003 in [#134239](https://github.com/getsentry/sentry/pull/134239)
- Shift slack chart open periods by @RudraPatel2003 in [#134238](https://github.com/getsentry/sentry/pull/134238)
- Add new chart option for higher resolution charts by @RudraPatel2003 in [#134237](https://github.com/getsentry/sentry/pull/134237)
- Extract anomaly detection logic to util by @RudraPatel2003 in [#134236](https://github.com/getsentry/sentry/pull/134236)
- Extract shiftSeriesToBucketEnd logic into util by @RudraPatel2003 in [#134235](https://github.com/getsentry/sentry/pull/134235)
- Move incident marker series logic out of hook by @RudraPatel2003 in [#134234](https://github.com/getsentry/sentry/pull/134234)
- Move useMetricDetectorThresholdSeries logic out of hook by @RudraPatel2003 in [#134233](https://github.com/getsentry/sentry/pull/134233)
- Add more static, percent-change, and anomaly metric monitor debug charts by @RudraPatel2003 in [#134232](https://github.com/getsentry/sentry/pull/134232)
- Add higher resolution slack chart config to backend by @RudraPatel2003 in [#134039](https://github.com/getsentry/sentry/pull/134039)
- Add higher resolution slack chart config to frontend by @RudraPatel2003 in [#134038](https://github.com/getsentry/sentry/pull/134038)
- Add workflow settings registry documentation by @RudraPatel2003 in [#133503](https://github.com/getsentry/sentry/pull/133503)
- Populate OpenAPI schema with all LIST-able Workflow types by @RudraPatel2003 in [#133469](https://github.com/getsentry/sentry/pull/133469)
- Add per-type Workflow creation quota by @RudraPatel2003 in [

## README 摘录

<p align="center">
  <p align="center">
    <a href="https://sentry.io/?utm_source=github&utm_medium=logo" target="_blank">
      <picture>
        <source srcset="https://sentry-brand.storage.googleapis.com/sentry-logo-white.png" media="(prefers-color-scheme: dark)" />
        <source srcset="https://sentry-brand.storage.googleapis.com/sentry-wordmark-dark-280x84.png" media="(prefers-color-scheme: light), (prefers-color-scheme: no-preference)" />
        <img src="https://sentry-brand.storage.googleapis.com/sentry-wordmark-dark-280x84.png" alt="Sentry" width="280">
      </picture>
    </a>
  </p>
  <p align="center">
    Users and logs provide clues. Sentry provides answers.
  </p>
</p>

# What's Sentry?

Sentry is the debugging platform that helps every developer detect, trace, and fix issues. Code breaks, fix it faster.

<p align="center">
  <img src="https://github.com/getsentry/sentry/raw/master/.github/screenshots/issue-details.png" width="270" />
  <img src="https://github.com/getsentry/sentry/raw/master/.github/screenshots/seer.png" width="270" />
  <img src="https://github.com/getsentry/sentry/raw/master/.github/screenshots/insights.png" width="270" />
  <img src="https://github.com/getsentry/sentry/raw/master/.github/screenshots/traces.png" width="270" />
  <img src="https://github.com/getsentry/sentry/raw/master/.github/screenshots/trace-explorer.png" width="270" />
  <img src="https://github.com/getsentry/sentry/raw/master/.github/screenshots/replays.png" width="270" />
  <img src="https://github.com/getsentry/sentry/raw/master/.github/screenshots/insights.png" width="270" />
  <img src="https://github.com/getsentry/sentry/raw/master/.github/screenshots/logs.png" width="270" />
  <img src="https://github.com/getsentry/sentry/raw/master/.github/screenshots/uptime.png" width="270" />
</p>

## Official Sentry SDKs

<p align="center">
  <a href="https://github.com/getsentry/sentry-javascript"><img src=".github/sdk-pills/javascript.svg" height="40" alt="JavaScript" /></a>
  <a href="https://github.com/getsentry/sentry-electron"><img src=".github/sdk-pills/electron.svg" height="40" alt="Electron" /></a>
  <a href="https://github.com/getsentry/sentry-react-native"><img src=".github/sdk-pills/react-native.svg" height="40" alt="React Native" /></a>
  <a href="https://github.com/getsentry/sentry-python"><img src=".github/sdk-pills/python.svg" height="40" alt="Python" /></a>
  <a href="https://github.com/getsentry/sentry-ruby"><img src=".github/sdk-pills/ruby.svg" height="40" alt="Ruby" /></a>
  <a href="https://github.com/getsentry/sentry-php"><img src=".github/sdk-pills/php.svg" height="40" alt="PHP" /></a>
  <a href="https://github.com/getsentry/sentry-laravel"><img src=".github/sdk-pills/laravel.svg" height="40" alt="Laravel" /></a>
  <a href="https://github.com/getsentry/sentry-go"><img src=".github/sdk-pills/go.svg" height="40" alt="Go" /></a>
  <a href="https://github.com/getsentry/sentry-rust"><img src=".github/sdk-pills/rust.svg" height="40" alt="Rust" /></a>
  <a href="https://github.com/getsentry/sentry-java"><img src=".github/sdk-pills/java.svg" height="40" alt="Java / Kotlin" /></a>
  <a href="https://github.com/getsentry/sentry-cocoa"><img src=".github/sdk-pills/apple.svg" height="40" alt="Objective-C / Swift" /></a>
  <a href="https://github.com/getsentry/sentry-dotnet"><img src=".github/sdk-pills/dotnet.svg" height="40" alt="C# / F#" /></a>
  <a href="https://github.com/getsentry/sentry-native"><img src=".github/sdk-pills/cpp.svg" height="40" alt="C / C++" /></a>
  <a href="https://github.com/getsentry/sentry-dart"><img src=".github/sdk-pills/flutter.svg" height="40" alt="Dart / Flutter" /></a>
  <a href="https://github.com/getsentry/perl-raven"><img src=".github/sdk-pills/perl.svg" height="40" alt="Perl" /></a>
  <a href="https://github.com/getsentry/sentry-clj"><img src=".github/sdk-pills/clojure.svg" height="40" alt="Clojure" /></a>
  <a href="https://github.com/getsentry/sentry-elixir"><img src=".github/sdk-pills/elixir.svg" height="40" alt="Elixir" /></a>
  <a href="https://github.com/getsentry/sentry-unity"><img src=".github/sdk-pills/unity.svg" height="40" alt="Unity" /></a>
  <a href="https://github.com/getsentry/sentry-unreal"><img src=".github/sdk-pills/unreal.svg" height="40" alt="Unreal Engine" /></a>
  <a href="https://github.com/getsentry/sentry-godot"><img src=".github/sdk-pills/godot.svg" height="40" alt="Godot Engine" /></a>
  <a href="https://github.com/getsentry/sentry-powershell"><img src=".github/sdk-pills/powershell.svg" height="40" alt="PowerShell" /></a>
</p>

# Resources

- [Documentation](https://docs.sentry.io/)
- [Discussions](https://github.com/getsentry/sentry/discussions) (Bugs, feature requests,
  general questions)
- [Discord](https://discord.gg/PXa5Apfe7K)
- [Contributing](https://docs.sentry.io/internal/contributing/)
- [Bug Tracker](https://github.com/getsentry/sentry/issues)
- [Code](https://github.com/getsentry/sentry)
- [Transifex](https://explore.tra
