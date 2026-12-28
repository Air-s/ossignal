# Leonxlnx/cinetic

来源: https://github.com/Leonxlnx/cinetic

---

Cinematic launch films and motion design from code, directed by your coding agent.

## README 摘录

<h1 align="center">
  <a href="https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3.1-launch.mp4">
    <img src="https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3.1-launch.gif" alt="Cinetic 3.1. A butterfly flies out of the word video and the letters follow the cursor." width="752">
  </a>
</h1>

<p align="center">
  <a href="https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3.1-launch.mp4"><b>Watch with sound</b></a> · 40 seconds · 1080p60 ·
  <a href="https://github.com/Leonxlnx/cinetic/blob/media/cinetic-v3.1-launch.en.vtt">Captions</a> ·
  <a href="https://github.com/Leonxlnx/cinetic/blob/media/cinetic-v3.1-launch.credits.md">Credits</a> ·
  <a href="https://github.com/Leonxlnx/cinetic/releases/download/v3.1.0/Cinetic-3.1-Source.zip">Film source</a>
</p>

<p align="center">
  <a href="https://github.com/sponsors/Leonxlnx"><img src=".github/sponsor.svg" alt="Sponsor Leon Lin on GitHub"></a>
</p>

**Cinetic Studio** is a motion design skill for coding agents. Give your agent a brief for a launch, a feature demo, a product update or an explainer. Cinetic Studio helps it write the script, animate the artwork, cut to music and check the export. You get the film **and the code to change it**.

**New in 3.1** · Put a moving shot inside a word, bend type along a path and [time each word to your voice](skills/cinetic-studio/assets/phrasing.html). The [motion design guide](skills/cinetic-studio/references/motion-design.md) shows how to build a scene around a single line.

<p align="center">
  <a href="#install-studio">Install Studio</a> ·
  <a href="examples/jump">Try the edit</a> ·
  <a href="examples/launch">Study the cut</a> ·
  <a href="docs/studio.md">Field guide</a>
</p>

## Install Studio

For the version in this checkout, copy [`skills/cinetic-studio`](skills/cinetic-studio) into your agent’s skills directory. Keep the folder name and contents intact.

For the version on the default branch, run this in your terminal.

```sh
npx skills add Leonxlnx/cinetic --skill cinetic-studio
```

The [published downloads](https://github.com/Leonxlnx/cinetic/releases/latest) include a ZIP and a `.skill` file. Pick one installation method.

### Codex and Claude Code plugins

Both plugins include Studio and the [Cinetic 2 Remotion kit](docs/setup.md). For new films, ask your agent to use Cinetic Studio. Existing projects can continue using `cinetic`.

**Codex CLI** · Run these commands in your terminal.

```sh
codex plugin marketplace add Leonxlnx/cinetic
codex plugin add cinetic@cinetic
```

**Claude Code** · Run these commands one at a time inside Claude Code.

```text
/plugin marketplace add Leonxlnx/cinetic
/plugin install cinetic@cinetic
```

### Rendering locally

**Tools** · The direction guides work with your renderer. The bundled local tools use Python 3.10+ and FFmpeg with libx264 and ffprobe. For the drawing, audio and review tools, run this in the film project’s Python environment.

```sh
python -m pip install numpy scipy skia-python uharfbuzz opencv-python-headless
```

For [frame-by-frame Canvas export](skills/cinetic-studio/references/tools.md#export-a-canvas-by-frame), add Python Playwright and a local Chromium browser. Playing the interactive studies only needs a browser.

[Setup details and first commands](docs/studio.md#start-small) · [Read the skill](skills/cinetic-studio/SKILL.md) · [Using your own renderer](skills/cinetic-studio/references/tools.md) · [What’s new](CHANGELOG.md)

## Inside the 3.1 update

**Try the timing editor.** Open <code>assets/phrasing.html</code> from your installed Studio folder. Load a recording, drag each word over the waveform and play it back. Copy the Python animation or save the shot as an HTML file.

**Remix the film.** [Download the project](https://github.com/Leonxlnx/cinetic/releases/download/v3.1.0/Cinetic-3.1-Source.zip) to explore the ten chapters, the animated letter masks and the separate narration, music and effects tracks. Start with the README in the archive.

## Inside the original v3 launch film

[Watch the one-minute launch](https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3-launch.mp4) · [Preview](https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3-launch.gif) · [English captions](https://github.com/Leonxlnx/cinetic/blob/media/cinetic-v3-launch.en.vtt) · [Credits](https://github.com/Leonxlnx/cinetic/blob/media/cinetic-v3-launch.credits.md)

**Change one word at 00:46.** In [the Jump example](examples/jump), change `ink = "Cobalt"` to `ink = "Coral"`. Render a single frame to check the palette, then watch the word jump and scatter ink across the page.

**See how the cut works.** [Follow the edit map](examples/launch) to rehearse the copy, inspect a handoff frame by frame or listen for the moment the drawing hits the paper. For a seamless animation, try [the four-second loop](examples/loop).

## Try a brief

> Use $cinetic-studio to make a 20-second feature film for our transl
