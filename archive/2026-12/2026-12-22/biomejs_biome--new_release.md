# biomejs/biome 发布 @biomejs/biome@2.6.12

来源: https://github.com/biomejs/biome/releases/tag/%40biomejs/biome%402.6.12

---

## 2.6.12

### Patch Changes

- [#13713](https://github.com/biomejs/biome/pull/13713) [`f6cf45c`](https://github.com/biomejs/biome/commit/f6cf45c55a59b0a6b366fd4919fcb1b627cd2c4c) Thanks [@dyc3](https://github.com/dyc3)! - Added the new nursery rule [`noArrayReverse`](https://biomejs.dev/linter/rules/no-array-reverse/), which suggests `toReversed()` instead of `reverse()` so the original array stays unchanged.
  
  ```ts
  const array: number[] = [1, 2, 3];
  const reversed = array.reverse(); // Also reverses `array`. Use `array.toReversed()` instead.
  ```

- [#13636](https://github.com/biomejs/biome/pull/13636) [`47b5d28`](https://github.com/biomejs/biome/commit/47b5d2886637888aa1b5b254e2b126c1f2d5c395) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noDeclarationsBeforeEarlyExit`](https://biomejs.dev/linter/rules/no-declarations-before-early-exit/), which reports `let` and `const` declarations placed before an early `return`, `throw`, `break`, `continue`, or `process.exit()` when the variable is only used after it.
  
  ```js
  function greet(name) {
      const greeting = "Hello";
      if (!name) {
          return;
      }
      console.log(greeting, name);
  }
  ```

- [#13714](https://github.com/biomejs/biome/pull/13714) [`885d77d`](https://github.com/biomejs/biome/commit/885d77d85b29c47e62a6334fdd14de7f3e386ef4) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noDuplicateLogicalOperands`](https://biomejs.dev/linter/rules/no-duplicate-logical-operands/), which reports an operand of `&&` or `||` that repeats the operand right before it, such as `isReady && isReady`.

- [#13635](https://github.com/biomejs/biome/pull/13635) [`4152d29`](https://github.com/biomejs/biome/commit/4152d29336b58a05bd8116453cf1e9e9cfc8c11f) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noExcessiveNestedCalls`](https://biomejs.dev/linter/rules/no-excessive-nested-calls/), which reports calls nested too deeply inside the arguments of other calls. The `max` option sets the allowed depth, which defaults to `3`.
  
  ```js
  foo(bar(baz(qux()))); // `qux()` is reported
  ```

- [#13612](https://github.com/biomejs/biome/pull/13612) [`cc0d7a8`](https://github.com/biomejs/biome/commit/cc0d7a8c2e173ac465a08c2bdadd2ec90e20fc26) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noMisleadingLineBreaks`](https://biomejs.dev/linter/rules/no-misleading-line-breaks/), which reports line breaks that look like the end of a statement but aren't.
  
  ```js
  const foo = bar
  (1 || 2).baz(); // calls `bar` as a function
  ```

- [#13715](https://github.com/biomejs/biome/pull/13715) [`63b277a`](https://github.com/biomejs/biome/commit/63b277a2c2986898ed2534ee38b57099a954c716) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noMismatchedAccessorTypes`](https://biomejs.dev/linter/rules/no-mismatched-accessor-types/), which reports a getter whose return type isn't accepted by the setter of the

## README 摘录

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/biomejs/resources/main/svg/slogan-dark-transparent.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/biomejs/resources/main/svg/slogan-light-transparent.svg" />
    <img alt="Shows the banner of Biome, with its logo and the phrase 'Biome - Toolchain of the web'." src="https://raw.githubusercontent.com/biomejs/resources/main/svg/slogan-light-transparent.svg" width="700" />
  </picture>
</div>

  <br>
  <br>

[![CI on main][ci-badge]][ci-url]
[![Discord chat][discord-badge]][discord-url]
[![npm version][npm-badge]][npm-url]
[![VSCode version][vscode-badge]][vscode-url]
[![Open VSX version][open-vsx-badge]][open-vsx-url]

  [ci-badge]: https://github.com/biomejs/biome/actions/workflows/main.yml/badge.svg
  [ci-url]: https://github.com/biomejs/biome/actions/workflows/main.yml
  [discord-badge]: https://badgen.net/discord/online-members/BypW39g6Yc?icon=discord&label=discord&color=60a5fa
  [discord-url]: https://biomejs.dev/chat
  [npm-badge]: https://npmx.dev/api/registry/badge/version/@biomejs/biome?color=60a5fa&style=shieldsio&label=%40biomejs%2Fbiome
  [npm-url]: https://npmx.dev/package/@biomejs/biome
  [vscode-badge]: https://badgen.net/vs-marketplace/v/biomejs.biome?label=Visual%20Studio%20Marketplace&icon=visualstudio&labelColor=374151&color=60a5fa
  [vscode-url]: https://marketplace.visualstudio.com/items?itemName=biomejs.biome
  [open-vsx-badge]: https://badgen.net/open-vsx/v/biomejs/biome?label=Open%20VSX%20Registry&icon=data:image/svg%2Bxml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0idXRmLTgiPz4KPHN2ZyB2aWV3Qm94PSI0LjYgNSA5Ni4yIDEyMi43IiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciPgogIDxwYXRoIGQ9Ik0zMCA0NC4yTDUyLjYgNUg3LjN6TTQuNiA4OC41aDQ1LjNMMjcuMiA0OS40em01MSAwbDIyLjYgMzkuMiAyMi42LTM5LjJ6IiBmaWxsPSIjYzE2MGVmIi8%2BCiAgPHBhdGggZD0iTTUyLjYgNUwzMCA0NC4yaDQ1LjJ6TTI3LjIgNDkuNGwyMi43IDM5LjEgMjIuNi0zOS4xem01MSAwTDU1LjYgODguNWg0NS4yeiIgZmlsbD0iI2E2MGVlNSIvPgo8L3N2Zz4=&labelColor=374151&color=60a5fa
  [open-vsx-url]: https://open-vsx.org/extension/biomejs/biome

<!-- Insert new entries lexicographically by language code.
     For example given below is the same order as these files appear on page:
     https://github.com/biomejs/biome/tree/main/packages/@biomejs/biome -->

[हिन्दी](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.hi.md) | English | [Español](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.es.md) | [Français](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.fr.md) | [繁體中文](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.zh-TW.md) | [简体中文](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.zh-CN.md) | [日本語](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.ja.md) | [Polski](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.pl.md) | [Português do Brasil](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.pt-BR.md) | [한국어](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.kr.md) | [Русский](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.ru.md) | [Українська](https://github.com/biomejs/biome/blob/main/packages/%40biomejs/biome/README.uk.md)
<br>

**Biome** is a performant toolchain for web projects, it aims to provide developer tools to maintain the health of said projects.

**Biome is a [fast formatter](https://github.com/biomejs/benchmark#formatting)** for _JavaScript_, _TypeScript_, _JSX_, _JSON_, _CSS_, _GraphQL_, _HTML_, _Markdown_, _YAML_, and _SCSS_ that scores **[97% compatibility with _Prettier_](https://algora.io/challenges/prettier)**.

**Biome is a [performant linter](https://github.com/biomejs/benchmark#linting)** for _JavaScript_, _TypeScript_, _JSX_, _JSON_, _CSS_, _GraphQL_, _HTML_, _Markdown_, _YAML_, and _SCSS_ that features **[more than 750 rules](https://biomejs.dev/linter/javascript/rules/)** from ESLint, typescript-eslint, and [other sources](https://github.com/biomejs/biome/discussions/3).
It **outputs detailed and contextualized diagnostics** that help you to improve your code and become a better programmer!

**Biome** is designed from the start to be used [interactively within an editor](https://biomejs.dev/editors/first-party-extensions/).
It can format and lint malformed code as you are writing it.

### Installation

```shell
npm install --save-dev --save-exact @biomejs/biome
```

### Usage

```shell
# format files
npx @biomejs/biome format --write

# lint files and apply the safe fixes
npx @biomejs/biome lint --write

# run format, lint, etc. and apply the safe fixes
npx @biomejs/biome check --write

# check all files against format, lint, etc. in CI environments
npx @biomejs/biome ci
```

If you want to give Biome a run without ins
