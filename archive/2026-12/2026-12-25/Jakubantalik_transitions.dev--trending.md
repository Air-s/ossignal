# Jakubantalik/transitions.dev

来源: https://github.com/Jakubantalik/transitions.dev

---

UI motion agent, a library of 66+ crafted transitions, skills that fits your workflow.

## README 摘录

# Transitions.dev

Transitions.dev is an interactive collection of reusable CSS transitions. Each card on the index page demonstrates a different interaction pattern and ships a copy-ready, portable CSS snippet for each.

[Live library](https://transitions.dev/library.html) · [Reference for coding agents](https://transitions.dev/llms.txt) · [Agent skill](https://transitions.dev/skill.html) · [Motion Agent](https://transitions.dev/agent.html) · [Report an issue](https://github.com/Jakubantalik/transitions.dev/issues)

## Transitions

| # | Name | What it shows |
|---|------|---------------|
| 1 | **[Card resize](https://transitions.dev/transitions/card-resize/)** | Smooth card resize transition. |
| 2 | **[Number pop-in](https://transitions.dev/transitions/number-pop-in/)** | Digit flip with blur and stagger. |
| 3 | **[Notification badge](https://transitions.dev/transitions/notification-badge/)** | Diagonal slide with spring pop-in. |
| 4 | **[Text states swap](https://transitions.dev/transitions/text-states-swap/)** | Text swap transition with blur. |
| 5 | **[Menu dropdown](https://transitions.dev/transitions/menu-dropdown/)** | Origin-aware open / close transition. |
| 6 | **[Modal open / close](https://transitions.dev/transitions/modal-open-close/)** | Modal transition with scale. |
| 7 | **[Panel reveal](https://transitions.dev/transitions/panel-reveal/)** | Panel open / close transition. |
| 8 | **[Page side-by-side](https://transitions.dev/transitions/page-side-by-side/)** | Forward / back page transition. |
| 9 | **[Icon swap](https://transitions.dev/transitions/icon-swap/)** | Scale and blur icon swap. |
| 10 | **[Success check](https://transitions.dev/transitions/success-check/)** | Confirmation icon with fade, rotate, blur, Y-bob, and SVG path draw. |
| 11 | **[Avatar group hover](https://transitions.dev/transitions/avatar-group-hover/)** | Hovered avatar springs up while neighbours follow with a falloff. |
| 12 | **[Error state shake](https://transitions.dev/transitions/error-state-shake/)** | Input shake on validation error with auto-revert to neutral. |

These are the first 12. The library has 66 transitions (51 free, 15 Pro): [see them all](https://transitions.dev/transitions/).

Each card has a copy button that emits a self-contained CSS snippet: semantic CSS custom properties on `:root`, the transition rules namespaced under `t-*` classes, and a `@media (prefers-reduced-motion: reduce)` guard — so you can paste the snippet into any project and apply it to any component without pulling in demo-specific markup or sizing.

## Install with the CLI (npm)

Pull any transition into your project from the terminal — no manual copy:

```bash
npx transitions-dev add card-resize      # free, no account needed
npx transitions-dev add --free           # every free transition at once
npx transitions-dev list                 # see everything available
```

Pro transitions unlock after a passwordless browser sign-in (device flow — no API key in your terminal):

```bash
npx transitions-dev login                # opens the browser to confirm a code
npx transitions-dev add confetti-burst    # pulls the Pro CSS + React
```

CLI source: [`cli/`](./cli) (published as the public `transitions-dev` package; `transitions-pro` is the old name and forwards to it — it holds no premium source; Pro recipes are fetched from the authenticated API).

## Use as an agent skill

The same transitions are packaged as an installable agent skill so AI coding tools (Cursor, Claude Code, Codex, …) can apply them directly inside your project.

```bash
npx skills add Jakubantalik/transitions.dev
```

Skill source lives in [`skills/transitions-dev/`](./skills/transitions-dev) — `SKILL.md`, 54 per-transition reference files (`01-card-resize.md` … `54-table-sort-reorder.md`), and `_root.css` (the universal install block on its own).

The same command also installs [`skills/transitions-ui-generation/`](./skills/transitions-ui-generation): it makes any UI appear as if an agent is generating it. A dotted wireframe is drawn from the element's own structure, then the real UI is revealed. It has two modes, `skeleton` and `skeleton-texts` (with an agent log, the motion CSS being written and a step line), and one dependency-free runtime for any framework. Preview it with [`demo.html`](./skills/transitions-ui-generation/demo.html).

Besides components (`ui`, the default), it has variants for big type and photos: `text` (every glyph of a headline traced along its real outline in dots, then fading in), `small-text` (a dotted line through each line), `image` (a sketch of the photo's tones, a halftone of its own pixels, colour dots, then the photo) and `auto` (all of them in one block). Preview them with [`demo-text.html`](./skills/transitions-ui-generation/demo-text.html) and [`demo-editorial.html`](./skills/transitions-ui-generation/demo-editorial.html). And `transform` morphs one version of a UI into a new one (every part moves and resizes into its
