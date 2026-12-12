# biomejs/biome 发布 @biomejs/biome@2.6.11

来源: https://github.com/biomejs/biome/releases/tag/%40biomejs/biome%402.6.11

---

## 2.6.11

### Patch Changes

- [#13537](https://github.com/biomejs/biome/pull/13537) [`751a127`](https://github.com/biomejs/biome/commit/751a1277c174883757bc3473d157658baad842bd) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noUnsafeMemberAccess`](https://biomejs.dev/linter/rules/no-unsafe-member-access/), which reports property accesses on values typed as `any`, and computed accesses whose key is typed as `any`.
  
  ```ts
  declare const value: any;
  value.name;
  ```

- [#13532](https://github.com/biomejs/biome/pull/13532) [`f626d12`](https://github.com/biomejs/biome/commit/f626d120d87e7ebeef05dc8d1ab30ea0deb2df6b) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`useAwaitInsteadOfThen`](https://biomejs.dev/linter/rules/use-await-instead-of-then/), which reports `.then()`, `.catch()`, and `.finally()` calls inside functions and suggests using `await` instead.
  
  ```js
  function example() {
      return myPromise.then(doSomethingSync);
  }
  ```

- [#13604](https://github.com/biomejs/biome/pull/13604) [`b0cba6c`](https://github.com/biomejs/biome/commit/b0cba6cddb50d9aa9ad6f9c8678a7cad21fa6ab3) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`useConsistentGenericConstructors`](https://biomejs.dev/linter/rules/use-consistent-generic-constructors/), which requires the type arguments of a constructor call to be written in one place: on the constructor call (default) or on the type annotation.
  
  ```ts
  const map: Map<string, number> = new Map();
  ```

- [#13529](https://github.com/biomejs/biome/pull/13529) [`ec307b1`](https://github.com/biomejs/biome/commit/ec307b134490f76eee55974f140fe10895a933c3) Thanks [@dyc3](https://github.com/dyc3)! - Added the new nursery rule [`usePackageJsonValidOs`](https://biomejs.dev/linter/rules/use-package-json-valid-os/), which reports an `os` field in `package.json` that isn't an array of known operating systems. The `os` field lists the operating systems that the package supports.
  
  For example, the rule reports the following `package.json` file because `windows` isn't an operating system that package managers recognize. Package managers use `win32` instead:
  
  ```json
  {
    "name": "my-package",
    "os": ["windows"]
  }
  ```

- [#13531](https://github.com/biomejs/biome/pull/13531) [`1a97493`](https://github.com/biomejs/biome/commit/1a974931747f6bb98b1555f4888f1ed77719f5cf) Thanks [@dyc3](https://github.com/dyc3)! - Added the new nursery rule [`usePromiseParamNames`](https://biomejs.dev/linter/rules/use-promise-param-names/). It requires the parameters of the function passed to `new Promise()` to be named `resolve` and `reject`, in this order. A leading underscore, such as `_reject`, is allowed. The `resolveNames` and `rejectNames` options set other allowed names.
  
  ```js
  new Promise((reject, resolve) => {});
  ```

- [#13605](https://github.com/biomejs/biome/pull/13605) [`e4f87bc`](https://github.com/biomejs/biome/commit/e4f87bcb5127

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
