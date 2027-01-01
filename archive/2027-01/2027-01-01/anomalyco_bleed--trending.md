# anomalyco/bleed

来源: https://github.com/anomalyco/bleed

---

A design tool in your browser. Layout, photo editing, live shaders, and code on one canvas, for people and agents. Free, no account.

## README 摘录

<div align="center">

<a href="https://bleed.build">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="web/public/brand/app-icon-dark.svg">
    <img src="web/public/brand/app-icon.svg" alt="Bleed" width="88" height="88">
  </picture>
</a>

# Bleed

**A design tool in your browser.**<br>
Layout, photo editing, live shaders, and code share one canvas.<br>
People and agents can work on the same file.

[**Open the editor**](https://bleed.build/app) &nbsp;·&nbsp; [Website](https://bleed.build) &nbsp;·&nbsp; [Agent docs](https://bleed.build/llms.txt) &nbsp;·&nbsp; [Report an issue](https://github.com/anomalyco/bleed/issues/new/choose)

</div>

<a href="https://bleed.build/app?sample=showcase"><img src="web/public/img/shot-design.webp" alt="The Bleed editor in Design mode, with a six-card grid selected on the canvas and its layout settings in the panel on the right." width="100%"></a>

Bleed is free and needs no account. Your files stay on your computer, in browser storage, a folder, or a `.bleed` file. It is written in [Blood](https://github.com/anomalyco/blood) (~88% of the repo, ~285k lines; compiled to WebAssembly for the web and native binaries for desktop).

**Desktop (alpha).** Native builds for [macOS](https://bleed.build/download/macos-arm64) (Apple silicon), [Windows](https://bleed.build/download/windows-x86_64) (x64), and [Linux](https://bleed.build/download/linux-x86_64) (x64), with the `bleed` command included. See [Releases](https://github.com/anomalyco/bleed/releases) for signing and install notes.

## One canvas, four ways to work

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="web/public/img/shot-design-1440.webp" alt="Design mode: a recorder app with its card grid selected." width="100%"><br>
      <b>Design</b><br>
      Auto layout and CSS Grid, components, variable modes, pen, bend, and knife tools, live booleans, and prototypes with Morph.
    </td>
    <td width="50%" valign="top">
      <img src="web/public/img/shot-photo-1440.webp" alt="Photo mode: four graded car images with a histogram and a Curves adjustment." width="100%"><br>
      <b>Photo</b><br>
      Selections, masks, brushes, healing, liquify, 52 non-destructive adjustments and filters, 3D LUTs, and background removal that runs on your GPU.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="web/public/img/shot-shaders-1440.webp" alt="Eight live shader fills above a row of vector shapes and booleans." width="100%"><br>
      <b>Shaders</b><br>
      14 built-in GPU fills for any shape, plus your own WGSL with its parameters as sliders.
    </td>
    <td width="50%" valign="top">
      <img src="web/public/img/shot-code-1440.webp" alt="Code mode: measured distances on the canvas, with CSS and a box model in the panel." width="100%"><br>
      <b>Code</b><br>
      Copy CSS, HTML, Tailwind, React, SwiftUI, Blood, or W3C DTCG tokens. Turn HTML, CSS, and Tailwind into editable layers.
    </td>
  </tr>
</table>

| | |
|---|---|
| **Opens** | `.bleed`, `.fig`, `.psd`, `.svg`, HTML, and images |
| **Exports** | `.bleed`, layered PSD, SVG, PDF, PNG, JPG, and WebP |
| **Fonts** | 4,437 families you can search by feeling, plus installed fonts and any `.woff2` |
| **Renderer** | WebGPU, with a WebGL2 fallback |
| **Size** | 4.84 MiB for the core editor, compressed with Brotli (optional workers load on demand) |

## Work with an agent

Add Bleed to any MCP client once:

```json
{
  "mcpServers": {
    "bleed": {
      "type": "http",
      "url": "https://bleed.build/mcp"
    }
  }
}
```

Then, in the editor, choose **Agents → Connect agent** and give your agent the `bdp_...` code. It calls `project_connect` to join the file you have open. With no file yet, `project_create` returns a link to a new one.

- **You set the access.** Read, comment, or edit, for 15 minutes to 24 hours. The default is 4 hours.
- **It sees what it made.** Renders can number every layer, with an ID and a box for each.
- **You can take it back.** Undo a whole agent turn in one click.
- **It has the full tool.** 83 document tools, 7 project tools, and 325 RPC commands. 157 design rules check an agent's work and never apply to people.

To work without a browser open, use `bleed mcp` from the [command line](#command-line). The agent skill is in [`skills/bleed-design/SKILL.md`](skills/bleed-design/SKILL.md).

## Your files stay with you

There are no accounts, no central database, no cookies, and no client-side telemetry. The hosted server keeps aggregate daily page-view, download, and rough returning-visitor counts on the server (opt-in via `BLEED_STATS_FILE`, using keyed 31-day IP hashes in a private sidecar file, with no raw IP addresses stored in stats). Packaged desktop builds check `https://anoma.ly/release/bleed/desktop/<channel>.json` at launch and hourly with a plain HTTPS GET (no install ID or query string; set `BLEED_NO_UPDATE_CHECK=1` to disable). No design files are stored on our server.

| Way to 
