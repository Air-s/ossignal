# sveltejs/svelte 发布 svelte@5.64.0

来源: https://github.com/sveltejs/svelte/releases/tag/svelte%405.64.0

---

### Minor Changes

- feat: add `$derived.deep.by` ([#19947](https://github.com/sveltejs/svelte/pull/19947))

### Patch Changes

- fix: remove the `value` attribute of `<progress>`, `<meter>` and `<li>` when the value is null or undefined instead of setting it to `0` ([#19923](https://github.com/sveltejs/svelte/pull/19923))

- fix: don't crash on out-of-range escape sequences in CSS identifiers ([#20174](https://github.com/sveltejs/svelte/pull/20174))

- fix: hydrate `{@html ...}` content that contains empty comments ([#20077](https://github.com/sveltejs/svelte/pull/20077))

- fix: scope keyframes when a tab or newline follows `@keyframes`, or whitespace precedes the colon of an `animation` declaration ([#19673](https://github.com/sveltejs/svelte/pull/19673))

- fix: recognize capture event handlers in accessibility checks ([#20108](https://github.com/sveltejs/svelte/pull/20108))

- fix: recognize mixed-case media types in `MediaQuery` ([#20176](https://github.com/sveltejs/svelte/pull/20176))

- fix: prevent `derived` stores with more than 32 inputs from emitting inconsistent intermediate values ([#20167](https://github.com/sveltejs/svelte/pull/20167))

- fix: compute CSP script hashes on server runtimes without a global `Buffer` ([#19592](https://github.com/sveltejs/svelte/pull/19592))

- fix: treat CSS attribute selector `i`/`s` flags case-insensitively ([#20093](https://github.com/sveltejs/svelte/pull/20093))

- fix: allow comments at the end of `{const ...}` and `{let ...}` declaration tags ([`8d9eda8`](https://github.com/sveltejs/svelte/commit/8d9eda86e4e18409d1ec40594bd114fdfb9487d1))

- fix: correct legacy svelte-ignore mapping for module script reactive declarations ([#19971](https://github.com/sveltejs/svelte/pull/19971))

- fix: re-evaluate `out:` transitions after a previous outro was interrupted ([#20112](https://github.com/sveltejs/svelte/pull/20112))

- fix: preserve legacy component instance methods (`$on`, `$set`, `$destroy`) with HMR enabled ([#19485](https://github.com/sveltejs/svelte/pull/19485))

- perf: treeshake state proxies from apps that don't need them ([#20163](https://github.com/sveltejs/svelte/pull/20163))

- fix: update `bind:paused` when a playing media element loses its source ([#20084](https://github.com/sveltejs/svelte/pull/20084))

- fix: synchronize opaque URL pathnames when clearing the query or fragment ([#18973](https://github.com/sveltejs/svelte/pull/18973))

- fix: keep the quotes around a single expression in a `class` attribute value in `print` ([#19231](https://github.com/sveltejs/svelte/pull/19231))

- fix: assign to private fields in dev when the assignment is used as an expression ([#19983](https://github.com/sveltejs/svelte/pull/19983))

- fix: don't crash during SSR when calling the function returned from `createBubbler` ([#20113](https://github.com/sveltejs/svelte/pull/20113))

- fix: respect disabled intros around dynamic elements ([#19991](https://github.com/sveltejs/svelte/pull/19991))

- fix: k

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

