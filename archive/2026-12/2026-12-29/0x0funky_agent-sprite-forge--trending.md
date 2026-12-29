# 0x0funky/agent-sprite-forge

来源: https://github.com/0x0funky/agent-sprite-forge

---

Agent skills that turn a request into 2D game art: characters, moves, maps, and now whole games you can play in the browser.

## README 摘录

# Agent Sprite Forge

Languages: [English](./README.md) | [繁體中文](./README.zh-TW.md) | [简体中文](./README.zh-CN.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md)

<p align="center">
  <img src="./src/banner.png" alt="Agent Sprite Forge banner" width="900" />
</p>

<p align="center">
  <a href="https://trendshift.io/repositories/42911?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-42911" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/42911" alt="0x0funky%2Fagent-sprite-forge | Trendshift" width="250" height="55"/></a>
</p>

<p align="center">
  <strong>Agent skills that turn a request into 2D game art: characters, moves, maps, and whole games you can play in the browser.</strong>
  <br />
  For Claude Code, Codex, Grok and Antigravity. <a href="#one-ai-subscription-is-enough">One AI subscription is enough</a>, and you need no API key.
</p>

<p align="center">
  <a href="#one-ai-subscription-is-enough">Which AI?</a> ·
  <a href="#quickstart">Quickstart</a> ·
  <a href="#what-it-makes">What it makes</a> ·
  <a href="#what-to-say">Prompts</a> ·
  <a href="#games-made-with-it">Games</a> ·
  <a href="#all-pages">All pages</a> ·
  <a href="./CHANGELOG.md">Changelog</a>
</p>

<p align="center">
  <img src="./src/playable/giant.webp" alt="A fox swordswoman sends three fox fires at a giant made of a stone lantern; its arm breaks off with the pillar it held, so it breathes blue fire instead, and she jumps over it and strikes back" width="410" />
  <img src="./src/playable/street.webp" alt="A courier boy in a yellow raincoat runs along a harbour street on a rainy night and fights frogs and a lantern ghost with his umbrella, past a tea house and a shop with a striped awning" width="410" />
  <br />
  <img src="./src/playable/painter-day.webp" alt="A little painter with a straw hat and a big brush crosses a wooden bridge below a waterfall, paints a trail along a meadow path and wades through tall grass that gives way to her" width="410" />
  <img src="./src/playable/painter-night.webp" alt="In a dark forest the painter draws light at the feet of lantern flowers; they open and glow, and the colours come back round them" width="410" />
  <br />
  ▶ Films: <a href="https://github.com/0x0funky/agent-sprite-forge/releases/tag/v1.1.0">what is new in v1.1 (75 s)</a> · <a href="https://github.com/0x0funky/agent-sprite-forge/releases/tag/v1.1.2">what each AI can do (66 s)</a> · <a href="https://github.com/0x0funky/agent-sprite-forge/releases/tag/v1.0.0">the three games above (1:43)</a>
</p>

<p align="center">
  <strong>Want it without the setup?</strong> We're thinking about a browser version: describe a character, get it back with all its moves. <a href="https://asf.suixu.ai/?from=readme-en"><strong>Would you use it? 3 questions →</strong></a>
  <br />
  <strong>Using ASF in your product?</strong> We can adapt and maintain it for you. <a href="https://x.com/0x0funky"><strong>Talk to us on X</strong></a> or write to <a href="mailto:hello@suixu.ai"><strong>hello@suixu.ai</strong></a>.
</p>

## One AI subscription is enough

Codex, Grok or Antigravity can each do it alone. Claude Code directs very well but cannot paint, so it needs one of them beside it.

Here four set-ups got the same finished sprite and the same request, a flying side kick. All they had to go by was ASF's guides:

<p align="center">
  <img src="./src/which-ai/fighters.webp" alt="A fighter with a long turquoise braid leaps and kicks a straw post in two, four times over: made by Codex, by Grok, by Claude with Codex, and by Claude with Codex and Grok; first at game speed, then slowly" width="820" />
</p>

| You have | Who does what | This kick and a run took |
|---|---|---|
| **Codex** | It directs and paints. | 6 pictures, 13 minutes |
| **Grok** | It directs, and its video model moves her. | 3 clips, 22 minutes |
| **Claude Code + Codex** | Claude directs, Codex paints. | 12 pictures, 101 minutes |
| **Claude Code + Codex + Grok**<br />our pick | A Grok clip shows the movement, Codex paints every drawing, Claude directs and checks. | 13 pictures and 2 clips, 65 minutes |
| **Antigravity** | It directs and paints. We tried it on [another figure](./docs/which-ai.md#the-same-robot). | 2 pictures, 23 minutes; then its picture allowance ran out |

One sentence is enough as well. Each of these two otters, sprite and blow, was made by one AI alone from *"A stout otter lumberjack in a checked shirt with a big axe, true pixel art for a side-view action game: standing and breathing, and one heavy blow with the axe."*

<p align="center">
  <img src="./src/which-ai/otters.webp" alt="Two otter lumberjacks in checked shirts split a log with an axe: the one by Codex is broad and wears a yellow cap, the one by Grok is slim with a bare head" width="820" />
  <br />
  <sub>Codex: 5 pictures, 13 minutes. Grok: 6 pictures and a clip, 30 minutes.</sub>
</p>

<sub>One run each, so this shows what each 
