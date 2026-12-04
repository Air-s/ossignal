# sveltejs/svelte 发布 svelte@5.60.2

来源: https://github.com/sveltejs/svelte/releases/tag/svelte%405.60.2

---

### Patch Changes

- fix: preserve enclosing DOM boundaries when hydrating async components ([#18960](https://github.com/sveltejs/svelte/pull/18960))

- fix: release pending async initialization when its branch is destroyed ([#19353](https://github.com/sveltejs/svelte/pull/19353))

- fix: add a migration task instead of declaring `children` twice when a component has both a `children` prop and a default slot ([#19563](https://github.com/sveltejs/svelte/pull/19563))

- fix: validate snippets at runtime in development ([#19540](https://github.com/sveltejs/svelte/pull/19540))

- fix: keep numeric progress and meter values in sync when their bounds change ([#19164](https://github.com/sveltejs/svelte/pull/19164))

- fix: respect active batch and fork values in state proxy membership and length checks ([#19546](https://github.com/sveltejs/svelte/pull/19546))

- fix: ensure `$inspect` array deferral is exception-safe and nesting-safe ([#19553](https://github.com/sveltejs/svelte/pull/19553))

- fix: don't notify `SvelteMap` key trackers when an existing key's value is set ([#19543](https://github.com/sveltejs/svelte/pull/19543))

- fix: don't produce broken output when migrating `let:` on a component without default slot content ([#19566](https://github.com/sveltejs/svelte/pull/19566))

- chore: use importNode everywhere ([#19561](https://github.com/sveltejs/svelte/pull/19561))

- fix: exclude inherited properties from object rest destructuring ([#19207](https://github.com/sveltejs/svelte/pull/19207))

- fix: preserve rendering context when await blocks receive synchronous thenables ([#19556](https://github.com/sveltejs/svelte/pull/19556))

- fix: preserve negative zero during static expression evaluation ([#19202](https://github.com/sveltejs/svelte/pull/19202))

- fix: remove the closing quote of a quoted `this` when migrating `<svelte:component>` ([#19562](https://github.com/sveltejs/svelte/pull/19562))

- fix: avoid exponential self-invalidation walks through shared derived dependencies ([#19033](https://github.com/sveltejs/svelte/pull/19033))

- fix: hydrate async components with CSS custom properties correctly ([#19356](https://github.com/sveltejs/svelte/pull/19356))

- fix: preserve all code points in named character references ([#19200](https://github.com/sveltejs/svelte/pull/19200))

- fix: preserve reactive context when nested async helpers suspend in development ([#19181](https://github.com/sveltejs/svelte/pull/19181))

- fix: use valid HTML comments for server-rendered customizable select anchors ([#18987](https://github.com/sveltejs/svelte/pull/18987))

- fix: avoid creating each fallback effects without DOM nodes ([#19321](https://github.com/sveltejs/svelte/pull/19321))

- fix: avoid connecting deriveds when their reads are not tracked ([#19228](https://github.com/sveltejs/svelte/pull/19228))
