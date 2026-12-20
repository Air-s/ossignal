# sveltejs/svelte 发布 svelte@5.63.0

来源: https://github.com/sveltejs/svelte/releases/tag/svelte%405.63.0

---

### Minor Changes

- feat: warn about autoplaying `<audio>` and `<video>` elements that are not muted ([#19871](https://github.com/sveltejs/svelte/pull/19871))

- feat: add `$state.deep` and `$derived.deep` for explicitly deep reactive state and derived values ([#19750](https://github.com/sveltejs/svelte/pull/19750))

### Patch Changes

- fix: analyze block binding defaults and wait for their async dependencies ([#19858](https://github.com/sveltejs/svelte/pull/19858))

- fix: reject await expressions in synchronous block and derived destructuring patterns ([#19852](https://github.com/sveltejs/svelte/pull/19852))

- fix: reject uncalled runes passed as function arguments ([#19856](https://github.com/sveltejs/svelte/pull/19856))

- fix: warn about every string that contains bidirectional control characters ([#19887](https://github.com/sveltejs/svelte/pull/19887))

- perf: visit each derived once when marking reactions after a write ([#19862](https://github.com/sveltejs/svelte/pull/19862))

- fix: preserve nullish and async derived overrides during server rendering ([#19854](https://github.com/sveltejs/svelte/pull/19854))

- fix: check every `<track>` of a `<video>` for captions in `a11y_media_has_caption` ([#19876](https://github.com/sveltejs/svelte/pull/19876))

- fix: keep form bindings in sync when a control is named `elements` ([#19844](https://github.com/sveltejs/svelte/pull/19844))

- fix: keep assignments to inherited keys like `toString` on state proxies ([#19735](https://github.com/sveltejs/svelte/pull/19735))

- fix: defer class derived expressions that reference later declarations ([#19857](https://github.com/sveltejs/svelte/pull/19857))

- fix: evaluate nested destructuring defaults once and in binding order ([#19851](https://github.com/sveltejs/svelte/pull/19851))

- perf: keep acorn's parser options in fast mode ([#19885](https://github.com/sveltejs/svelte/pull/19885))

- perf: strip TypeScript-only properties in one pass per node ([#19882](https://github.com/sveltejs/svelte/pull/19882))

- fix: evaluate private reactive field assignment and update receivers once ([#19853](https://github.com/sveltejs/svelte/pull/19853))

- fix: preserve optional chaining through private reactive fields ([#19855](https://github.com/sveltejs/svelte/pull/19855))

- perf: avoid repeated dependency checks when reading shared disconnected deriveds and avoid allocating a Set for effect self-invalidation ([#19870](https://github.com/sveltejs/svelte/pull/19870))

- fix: detect focus inside shadow roots for `bind:focused` ([#19772](https://github.com/sveltejs/svelte/pull/19772))

- fix: respect constructor parameters shadowing runes in class field assignments ([#19850](https://github.com/sveltejs/svelte/pull/19850))

- fix: preserve store subscriptions started during cleanup ([#19861](https://github.com/sveltejs/svelte/pull/19861))

- fix: track `bind:focused` on `<svelte:window>`, `<svelte:document>` and `<svelte:body>` ([#19842](https://github.com/sveltejs/sv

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

