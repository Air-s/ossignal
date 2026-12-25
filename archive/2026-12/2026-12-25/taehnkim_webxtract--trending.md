# taehnkim/webxtract

来源: https://github.com/taehnkim/webxtract

---

99KB ML model for extracting fields from HTML

## README 摘录

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/logo-light.svg">
    <img alt="Webxtract ML extractor for raw HTML" src="docs/logo-light.svg" width="420">
  </picture>
</p>

<p align="center">
  <strong>Extract article metadata, text and Markdown from raw HTML.</strong><br/>
  JavaScript · Zero runtime dependencies · Node and browser bundles under 100 KB gzipped.
</p>

<p align="center">
  <a href="https://webxtract.taekim.dev"><img src="https://img.shields.io/badge/demo-webxtract.taekim.dev-006fe6?style=flat-square" alt="Live demo"></a>
  <a href="https://www.npmjs.com/package/webxtract"><img src="https://img.shields.io/badge/npm-webxtract-cb3837?style=flat-square&logo=npm" alt="npm"></a>
  <a href="https://webxtract.taekim.dev/#benchmarks"><img src="https://img.shields.io/badge/benchmarks-accuracy%20%26%20speed-178c47?style=flat-square" alt="Benchmarks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-72736b?style=flat-square" alt="MIT License"></a>
</p>

---

<p align="center">
  <a href="https://webxtract.taekim.dev">
    <img width="2132" height="1312" alt="Webxtract live browser playground highlighting extracted Title, Authors, Date, and Body boxes" src="https://github.com/user-attachments/assets/15a95bac-047c-491a-a8db-83a5a1abb607" />
  </a>
</p>

## What's new in v0.0.7

- More complete article text, especially on Chinese pages and pages with long menus.
- Better Markdown for images and captions. Exact matches rose from 207 to 236 on 250 Defuddle fixtures.
- Optional YAML metadata with `{ formats: ['markdown'], frontmatter: true }`.
- Fewer product pages labeled as articles, down from 748 to 466 on a 986-page test.

[Release notes](https://github.com/taehnkim/webxtract/releases/tag/v0.0.7) · [Benchmarks and limitations](https://github.com/taehnkim/webxtract/blob/v0.0.7/packages/dom-extractor/research/v10/README.md#v007-release-comparison)

## Install

[Webxtract v0.0.7](https://www.npmjs.com/package/webxtract/v/0.0.7) supports JavaScript and TypeScript. Python support is unreleased.

```sh
npm install webxtract
```

Use ES modules with Node.js 20+ or a browser bundler that supports the browser export condition, top-level await and `DecompressionStream`.

## Quick start

```js
import { extract } from 'webxtract'

const html = `<article>
  <h1>Why we batched our writes</h1>
  <a rel="author">Tae Kim</a>
  <time datetime="2026-05-04">May 4, 2026</time>
  <p>Our crawler used to write one row per request. Most of its time went into waiting for the database to reply.</p>
  <p>We grouped the rows into batches of <strong>100</strong>. Each worker could now save a hundred articles in a single round trip.</p>
</article>`

const article = await extract(html)
console.log(article.title)       // "Why we batched our writes"
console.log(article.authors)     // ["Tae Kim"]
console.log(article.publishedAt) // "2026-05-04"
console.log(article.bodyText)
```

Pass the HTML string directly. If you know the source URL, use `extract(html, { url })` to resolve relative links and supply metadata hints. Webxtract runs locally without fetching the page or executing its scripts. Input must be nonempty HTML up to 10 MiB.

## Choose your output formats

Pass a nonempty `formats` array to choose which body fields to return. Combine formats in any order. Repeating a format has no effect.

| Requested formats | Body fields | Additional data |
| --- | --- | --- |
| Omitted or `['text']` | `bodyText` | Article metadata and confidence scores |
| `['markdown']` | `markdown` | Metadata and structured media |
| `['html']` | `html` | Metadata and structured media |
| `['text', 'markdown']` | `bodyText`, `markdown` | Metadata and structured media |
| `['text', 'markdown', 'html']` | All three | Metadata and structured media |

All results include `isArticle`, `title`, `authors`, `publishedAt` and confidence scores. Missing authors return `[]`. Missing titles, dates and requested plain text return `null`. Unrequested body fields are absent.

For month-only dates like `January 2012`, `publishedAt` defaults to `2012-01-01` and `publishedAtRaw` keeps the original text.

### Markdown and HTML

Use the same HTML from the quick start.

```js
const post = await extract(html, { formats: ['markdown'] })
console.log(post.markdown)      // Includes **100**
console.log(post.images)        // [] for this example
console.log('html' in post)     // false
console.log('bodyText' in post) // false

const page = await extract(html, { formats: ['text', 'markdown', 'html'] })
console.log(page.bodyText, page.markdown, page.html)
console.log(page.images, page.embeds, page.codeBlocks, page.footnotes)
```

Text alone uses the fast extraction path. A product page can return readable `bodyText` with `isArticle: false`. Check `isArticle` before indexing articles. Requesting Markdown or HTML enables experimental rich ex
