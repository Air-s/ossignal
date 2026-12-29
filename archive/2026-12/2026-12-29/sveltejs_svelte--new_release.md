# sveltejs/svelte 发布 svelte@5.63.1

来源: https://github.com/sveltejs/svelte/releases/tag/svelte%405.63.1

---

### Patch Changes

- fix: emit a proper compile error instead of throwing for `bind:group` on an undeclared target ([#20056](https://github.com/sveltejs/svelte/pull/20056))

- fix: update `SvelteURL.origin` when a blob URL changes origin ([#20048](https://github.com/sveltejs/svelte/pull/20048))

- fix: hydrate server-rendered HTML regions when the client value is empty ([#19266](https://github.com/sveltejs/svelte/pull/19266))

- fix: avoid repeatedly scanning rejected trailing-comment gaps in nested expressions ([#19892](https://github.com/sveltejs/svelte/pull/19892))

- fix: reject invalid class and style directive shorthand names ([#20027](https://github.com/sveltejs/svelte/pull/20027))

- fix: call the action's `update` in `fromAction` when a `$state` argument is mutated in place ([#19939](https://github.com/sveltejs/svelte/pull/19939))

- fix: handle new array entries and object properties in springs ([#19918](https://github.com/sveltejs/svelte/pull/19918))

- fix: fall back to `defaultValue`/`defaultChecked` during server rendering when `value`/`checked` is null or undefined ([#19897](https://github.com/sveltejs/svelte/pull/19897))

- fix: update `bind:buffered`, `bind:seekable` and `bind:played` when a media element is emptied ([#19951](https://github.com/sveltejs/svelte/pull/19951))

- fix: resolve private reactive fields from enclosing classes ([#19945](https://github.com/sveltejs/svelte/pull/19945))

- perf: skip comment and parenthesis walks that cannot change an expression ([#19880](https://github.com/sveltejs/svelte/pull/19880))

- fix: warn about ARIA attributes prohibited by explicit and implicit roles ([#19840](https://github.com/sveltejs/svelte/pull/19840))

- chore: remove `aria-query` and `axobject-query` dependencies ([#19889](https://github.com/sveltejs/svelte/pull/19889))

- fix: don't warn about a missing `href` on `<a>` elements with a dynamic `id` or `name` ([#20146](https://github.com/sveltejs/svelte/pull/20146))

- fix: keep failed boundaries from retrying when error handler dependencies change ([#19968](https://github.com/sveltejs/svelte/pull/19968))

- fix: warn about classes declared inside top-level functions in `.svelte.js` and `.svelte.ts` modules ([#19729](https://github.com/sveltejs/svelte/pull/19729))

- fix: avoid rewriting unchanged DOM properties during unrelated template updates ([#19139](https://github.com/sveltejs/svelte/pull/19139))

- fix: preserve component updates when a derived cleans up an effect that was already unlinked ([#18815](https://github.com/sveltejs/svelte/pull/18815))

- fix: preserve text selected in server-rendered inputs before hydration ([#19935](https://github.com/sveltejs/svelte/pull/19935))

- fix: don't update the length of a `$state` array when a non-index string key is assigned ([#19929](https://github.com/sveltejs/svelte/pull/19929))

- fix: wait for async dependencies when choosing a snippet in `{@render}` ([#20062](https://github.com/sveltejs/svelte/pull/20062))

- perf: skip 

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

