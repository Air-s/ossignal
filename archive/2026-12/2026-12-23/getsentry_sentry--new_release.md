# getsentry/sentry 发布 26.12.2

来源: https://github.com/getsentry/sentry/releases/tag/26.12.2

---

### Breaking Changes 🛠

- (options) Restrict the global option store to self-hosted by @joshuarli in [#135022](https://github.com/getsentry/sentry/pull/135022)

### New Features ✨

#### AI Monitoring

- Cache conversation titles by first message by @vaind with @claude in [#135769](https://github.com/getsentry/sentry/pull/135769)
- Fetch LiteLLM's deprecated AI models list daily by @jonbesga and @vgrozdanic in [#135533](https://github.com/getsentry/sentry/pull/135533)

#### API

- Describe Sentry's web pages in @sentry/api by @BYK with @sentry-junior in [#135832](https://github.com/getsentry/sentry/pull/135832)
- Treat metrics labels as legacy datasets by @mjq with @sentry-junior in [#135499](https://github.com/getsentry/sentry/pull/135499)

#### Apidocs

- Show new S036/S037 findings in the API findings comment by @akhilp117 in [#135749](https://github.com/getsentry/sentry/pull/135749)
- Record the OpenAPI response check in the daily API baseline by @akhilp117 in [#135564](https://github.com/getsentry/sentry/pull/135564)

#### Auth

- Offer permission bundles on new personal tokens by @DominikB2014 and @TkDodo with @sentry-junior in [#135372](https://github.com/getsentry/sentry/pull/135372)
- List scope bundles and the permissions they include by @DominikB2014 with @sentry-junior in [#135407](https://github.com/getsentry/sentry/pull/135407)

#### Bitbucket

- Backfill repo webhooks that hit the rate limit by @wedamija in [#135475](https://github.com/getsentry/sentry/pull/135475)
- Store commits from Forge push events by @giovanni-guidini with @getsantry in [#134483](https://github.com/getsentry/sentry/pull/134483)
- Receive Forge push events through the control silo by @giovanni-guidini in [#134482](https://github.com/getsentry/sentry/pull/134482)

#### Charts

- Use plural names for annotation types by @adrianviquez in [#135701](https://github.com/getsentry/sentry/pull/135701)
- Add a legend to the annotations drawer chart by @adrianviquez in [#135587](https://github.com/getsentry/sentry/pull/135587)
- Keep only the sort direction toggle in the annotations list by @adrianviquez in [#135585](https://github.com/getsentry/sentry/pull/135585)

#### Checkout

- Start logging post-payment setup experiment exposures by @Abdkhan14 in [#135720](https://github.com/getsentry/sentry/pull/135720)
- Track Give Feedback and Edit plan clicks on checkout success by @Abdkhan14 in [#135736](https://github.com/getsentry/sentry/pull/135736)
- Update the copy on the post-payment setup modals by @Abdkhan14 in [#135711](https://github.com/getsentry/sentry/pull/135711)
- Track the setup page and its cards by @Abdkhan14 in [#135363](https://github.com/getsentry/sentry/pull/135363)
- Track views and clicks on the checkout success screen by @Abdkhan14 in [#135362](https://github.com/getsentry/sentry/pull/135362)
- Add the Connect code task to the setup page by @Abdkhan14 in [#135320](https://github.com/getsentry/sentry/pull/135320)
- Add the Connect chat task to the setup 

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
