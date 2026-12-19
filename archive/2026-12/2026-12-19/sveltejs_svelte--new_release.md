# sveltejs/svelte 发布 svelte@5.62.0

来源: https://github.com/sveltejs/svelte/releases/tag/svelte%405.62.0

---

### Minor Changes

- feat: mark `EventDispatcher`, `hydrate`'s `events` option and `on:` properties in `svelte/elements` as deprecated ([#19717](https://github.com/sveltejs/svelte/pull/19717))

- feat: allow `$state` and `$derived` in computed class fields ([#19817](https://github.com/sveltejs/svelte/pull/19817))

- feat: deprecate actions (`use:`) in favour of attachments (`{@attach ...}`) ([#19743](https://github.com/sveltejs/svelte/pull/19743))

- feat: deprecate `compatibility.componentApi` and `SvelteComponent`, and warn about legacy component construction in expressions ([#19716](https://github.com/sveltejs/svelte/pull/19716))

- feat: warn about deprecated Svelte syntax in both legacy and runes mode ([#19713](https://github.com/sveltejs/svelte/pull/19713))

- feat: deprecate the unused `filename` option of `parse` and explicit requests for the legacy AST in `parse` and `compile` ([#19718](https://github.com/sveltejs/svelte/pull/19718))

- feat: deprecate `class:` directives in favour of the `class` attribute ([#19714](https://github.com/sveltejs/svelte/pull/19714))

- feat: deprecate `{#await ...}` blocks when `experimental.async` is enabled ([#19710](https://github.com/sveltejs/svelte/pull/19710))

- feat: deprecate legacy mode ([#19712](https://github.com/sveltejs/svelte/pull/19712))

- feat: add `onAnimationFrame` lifecycle function ([#14594](https://github.com/sveltejs/svelte/pull/14594))

### Patch Changes

- fix: prevent deferred block updates from replaying intros or replacing content during a parent outro ([#19588](https://github.com/sveltejs/svelte/pull/19588))

- fix: avoid effect loops through unchanged deriveds and stale derived reads after writes during async batch evaluation ([#19692](https://github.com/sveltejs/svelte/pull/19692))

- fix: make deriveds wait for async bindings they read, including through functions ([#19697](https://github.com/sveltejs/svelte/pull/19697))

- fix: support `let:` directives on `<svelte:element>` ([#19715](https://github.com/sveltejs/svelte/pull/19715))

- fix: allow comments alongside explicit default slots ([#19713](https://github.com/sveltejs/svelte/pull/19713))

- fix: allow non-configurable spread props to be overridden during server rendering ([#18820](https://github.com/sveltejs/svelte/pull/18820))

- fix: don't throw when server-rendering a `<svelte:element>` without a tag inside another element in dev ([#19296](https://github.com/sveltejs/svelte/pull/19296))

- fix: ignore `reset` events dispatched on non-form elements ([#19830](https://github.com/sveltejs/svelte/pull/19830))

- fix: support top-level `for await...of` in component instance scripts ([#19688](https://github.com/sveltejs/svelte/pull/19688))

- fix: hydrate `<svelte:element this="textarea">` with a `defaultValue` ([#19792](https://github.com/sveltejs/svelte/pull/19792))

- perf: reduce the memory allocated by each state update ([#19754](https://github.com/sveltejs/svelte/pull/19754))

- fix: keep declared options selected w

## README 摘录

<a href="https://svelte.dev">
	<picture>
		<source media="(prefers-color-scheme: dark)" srcset="assets/banner_dark.png">
		<img src="assets/banner.png" alt="Svelte - web development for the rest of us" />
	</picture>
</a>

[![License](https://img.shields.io/npm/l/svelte.svg)](LICENSE.md) [![Chat](https://img.shields.io/discord/457912077277855764?label=chat&logo=discord)](https://svelte.dev/chat)

## What is Svelte?

Svelte is a new way to build web applications. It's a compiler that takes your declarative components and converts them into efficient JavaScript that surgically updates the DOM.

Learn more at the [Svelte website](https://svelte.dev), or stop by the [Discord chatroom](https://svelte.dev/chat).

## Supporting Svelte

Svelte is an MIT-licensed open source project with its ongoing development made possible entirely by fantastic volunteers. If you'd like to support their efforts, please consider:

- [Becoming a backer on Open Collective](https://opencollective.com/svelte).

Funds donated via Open Collective will be used for compensating expenses related to Svelte's development such as hosting costs. If sufficient donations are received, funds may also be used to support Svelte's development more directly.

## Roadmap

You may view [our roadmap](https://svelte.dev/roadmap) if you'd like to see what we're currently working on.

## Contributing

Please see the [Contributing Guide](CONTRIBUTING.md) and the [`svelte`](packages/svelte) package for information on contributing to Svelte.

## Is svelte.dev down?

Probably not, but it's possible. If you can't seem to access any `.dev` sites, check out [this SuperUser question and answer](https://superuser.com/q/1413402).

## License

[MIT](LICENSE.md)

