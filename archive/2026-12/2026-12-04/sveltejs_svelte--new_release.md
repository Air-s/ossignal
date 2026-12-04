# sveltejs/svelte 发布 svelte@5.60.1

来源: https://github.com/sveltejs/svelte/releases/tag/svelte%405.60.1

---

### Patch Changes

- fix: prevent responsive image retention in Chromium ([#18835](https://github.com/sveltejs/svelte/pull/18835))

- fix: compile a function call in the children of a bound `contenteditable` ([#19297](https://github.com/sveltejs/svelte/pull/19297))

- fix: recognize case-insensitive CSS url functions ([#19195](https://github.com/sveltejs/svelte/pull/19195))

- fix: allow array destructuring of primitive strings ([#19209](https://github.com/sveltejs/svelte/pull/19209))

- fix: read a declaration tag in a `<svelte:head>` that comes before it ([#19420](https://github.com/sveltejs/svelte/pull/19420))

- fix: create a `<svelte:element>` inside `<math>` in the MathML namespace, not the SVG one ([#19295](https://github.com/sveltejs/svelte/pull/19295))

- fix: remove the value of `accessors` too when migrating `<svelte:options>` ([#19036](https://github.com/sveltejs/svelte/pull/19036))

- fix: keep comments in `<script module>` from applying to the instance script ([#18940](https://github.com/sveltejs/svelte/pull/18940))

- fix: decode all valid Unicode numeric character references up to U+10FFFF ([#18903](https://github.com/sveltejs/svelte/pull/18903))

- fix: don't crash server rendering when a checkbox `bind:group` value is `null` or `undefined` ([#19258](https://github.com/sveltejs/svelte/pull/19258))

- fix: preserve the current component and styles when an HMR module fails to load ([#19002](https://github.com/sveltejs/svelte/pull/19002))

- fix: warn about redundant `<img>` alt text when `aria-hidden="false"` ([#19161](https://github.com/sveltejs/svelte/pull/19161))

- fix: elide template inspections in production and deprecate `{@debug ...}` ([#19524](https://github.com/sveltejs/svelte/pull/19524))

- fix: retain the latest target when a legacy spring is set immediately after a hard set ([#19194](https://github.com/sveltejs/svelte/pull/19194))

- fix: accept a negative `a` in `:nth-child(an+b)` and an uppercase `n` ([#18772](https://github.com/sveltejs/svelte/pull/18772))

- fix: reveal pending boundaries directly on commit without scheduling extra batches ([#19490](https://github.com/sveltejs/svelte/pull/19490))

- fix: avoid walking client-only special elements or emitting block markers for dev-only tags during SSR ([#19538](https://github.com/sveltejs/svelte/pull/19538))

- fix: respect `preserveMomentum` when a `Spring` is already moving ([#18955](https://github.com/sveltejs/svelte/pull/18955))

- fix: proxy `$state` initialized from props with primitive fallbacks ([#19208](https://github.com/sveltejs/svelte/pull/19208))

- fix: decode illegal numeric character references (NUL, surrogates, above U+10FFFF) as U+FFFD ([#19550](https://github.com/sveltejs/svelte/pull/19550))

- fix: put a blank line after `<svelte:options>` when printing ([#19549](https://github.com/sveltejs/svelte/pull/19549))

- fix: report invalid `transition:`, `in:` and `out:` modifiers at compile time ([#19551](https://github.com/sveltejs/svelte/pull/19551)
