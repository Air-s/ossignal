# getsentry/sentry 发布 26.12.1

来源: https://github.com/getsentry/sentry/releases/tag/26.12.1

---

### Breaking Changes 🛠

- (inbox) Remove item deletion from the inbox API by @malwilley in [#134764](https://github.com/getsentry/sentry/pull/134764)
- (scraps) Use the same prop names across menus and selects by @priscilawebdev in [#135073](https://github.com/getsentry/sentry/pull/135073)

### New Features ✨

#### Aci

- Shade the incident window on the investigation chart by @RudraPatel2003 in [#135246](https://github.com/getsentry/sentry/pull/135246)
- Shade an anomaly period in the Discover Slack chart by @RudraPatel2003 in [#135245](https://github.com/getsentry/sentry/pull/135245)
- Size the breached metric investigation chart like alerts by @RudraPatel2003 in [#135233](https://github.com/getsentry/sentry/pull/135233)
- Draw the anomaly investigation chart in higher resolution by @RudraPatel2003 in [#135232](https://github.com/getsentry/sentry/pull/135232)
- Add higher resolution Discover chart types by @RudraPatel2003 in [#135231](https://github.com/getsentry/sentry/pull/135231)
- Add higher resolution Discover Slack chart styles by @RudraPatel2003 in [#135230](https://github.com/getsentry/sentry/pull/135230)
- Register higher resolution discover charts flag by @RudraPatel2003 in [#135229](https://github.com/getsentry/sentry/pull/135229)
- Align anomaly bounds with the metric line by @RudraPatel2003 in [#134961](https://github.com/getsentry/sentry/pull/134961)
- Plot percent change thresholds at bucket end by @RudraPatel2003 in [#134955](https://github.com/getsentry/sentry/pull/134955)
- Fetch seer anomaly detection data on backend when rendering charts by @RudraPatel2003 in [#134244](https://github.com/getsentry/sentry/pull/134244)
- Fetch percent change info on backend for slack charts by @RudraPatel2003 in [#134243](https://github.com/getsentry/sentry/pull/134243)

#### AI Conversations

- Show matching classifiers on conversation details by @vgrozdanic in [#135271](https://github.com/getsentry/sentry/pull/135271)
- Show matching classifiers in the conversations table by @vgrozdanic in [#135093](https://github.com/getsentry/sentry/pull/135093)
- Suggest classifier filters in search by @vgrozdanic in [#135085](https://github.com/getsentry/sentry/pull/135085)
- Return classifier labels for conversations by @vgrozdanic in [#135079](https://github.com/getsentry/sentry/pull/135079)
- Filter conversations by classifier result by @vgrozdanic in [#134904](https://github.com/getsentry/sentry/pull/134904)

#### Analytics

- Print one Analytics Debug Mode entry per event by @ryan953 with @github-advanced-security in [#134608](https://github.com/getsentry/sentry/pull/134608)
- Highlight tracked buttons in Analytics XRay Mode by @ryan953 in [#134628](https://github.com/getsentry/sentry/pull/134628)

#### Apidocs

- Shorten the API findings comment by @akhilp117 in [#134784](https://github.com/getsentry/sentry/pull/134784)
- Diff the API schemas against a spec built from the merge base by @akhilp117 in [#134890](https://github.com/getsentry/sentry/pul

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
