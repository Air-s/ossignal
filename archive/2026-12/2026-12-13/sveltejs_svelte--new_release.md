# sveltejs/svelte 发布 svelte@5.61.0

来源: https://github.com/sveltejs/svelte/releases/tag/svelte%405.61.0

---

### Minor Changes

- feat: read latest values in teardown functions with `$state.eager(...)` ([#19500](https://github.com/sveltejs/svelte/pull/19500))

### Patch Changes

- fix: defer scheduling effects in pending batches until they are processed ([#19572](https://github.com/sveltejs/svelte/pull/19572))

- fix: detach nested `$effect.root` instead of destroying it when a block effect re-runs ([#19657](https://github.com/sveltejs/svelte/pull/19657))

- fix: preserve direct effect self-invalidation when sibling deriveds are connected ([#19645](https://github.com/sveltejs/svelte/pull/19645))

- fix: relax `Bindings` generic in `Component` to prevent giant unions ([#19638](https://github.com/sveltejs/svelte/pull/19638))

- fix: prevent an effect teardown from running twice when it destroys its own root ([#19577](https://github.com/sveltejs/svelte/pull/19577))

- chore: warn that `flushSync` will become a no-op in invalid positions in Svelte 6 ([#19647](https://github.com/sveltejs/svelte/pull/19647))

- fix: reject `fork().commit()` with `fork_timing` when called inside an effect or blocked flush context ([#19659](https://github.com/sveltejs/svelte/pull/19659))

- fix: preserve unused selector comment endings when removing functional global selectors ([#19655](https://github.com/sveltejs/svelte/pull/19655))

- fix: guard against null batch in `schedule_effect` ([#18863](https://github.com/sveltejs/svelte/pull/18863))

- fix: remove unnecessary spaces from element/component tags when migrating ([#19568](https://github.com/sveltejs/svelte/pull/19568))

- fix: avoid false reactivity loss warnings for eager and pending reads ([#19653](https://github.com/sveltejs/svelte/pull/19653))

- fix: scope keyframe names followed by `!important` with no space in between ([#19582](https://github.com/sveltejs/svelte/pull/19582))

- fix: prevent branch traversal markers from leaking across flushes and keep detached `$effect.root`s updating ([#19646](https://github.com/sveltejs/svelte/pull/19646))

- chore: ignore `flushSync` in async mode at invalid positions ([#19532](https://github.com/sveltejs/svelte/pull/19532))

- perf: allocate batch callback maps only when needed ([#19603](https://github.com/sveltejs/svelte/pull/19603))

- fix: unskip re-selected branches after eager block runs in sync mode ([#19656](https://github.com/sveltejs/svelte/pull/19656))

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

