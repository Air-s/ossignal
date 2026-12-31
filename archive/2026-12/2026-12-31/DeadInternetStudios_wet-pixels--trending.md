# DeadInternetStudios/wet-pixels

来源: https://github.com/DeadInternetStudios/wet-pixels

---

Pixel art, solved. With dynamic lighting. An AI agent skill and Python toolkit for any game engine, with real-time 3D lighting and weather in Godot.

## README 摘录

<!-- Built with github-readmes. The pictures are generated files, edit the spec and build again. -->

<a id="top"></a>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (min-width: 760px)" srcset="docs/img/readme/wet-pixels.lg.still.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/img/readme/wet-pixels.sm.still.svg">
    <source media="(min-width: 760px)" srcset="docs/img/readme/wet-pixels.lg.svg">
    <img src="docs/img/readme/wet-pixels.sm.svg" width="100%" alt="Wet Pixels. Pixel art, solved. With dynamic lighting.">
  </picture>
</p>

<blockquote>
  <p align="center">
    <em>“Pixel artists, I'm sorry.”</em><br>
    — numbers
  </p>
</blockquote>

<p align="center">
  <a href="#agent-skill">Install</a> · <a href="https://github.com/DeadInternetStudios/wet-pixels/releases/tag/v0.2.0-alpha.1">0.2.0&nbsp;alpha.1</a> · <a href="#light-at-three-sizes">Light</a> · <a href="#docs">Docs</a> · <a href="LICENSE">MIT</a>
</p>

<p align="center">
  <strong>Real 2D pixel art on your canvas. The same pixels act as smart objects in your game engine.</strong><br>
  Make any kind of pixel art game in Godot or any other engine with the Wet Pixels AI skill.<br>
  In Godot, control real-time 3D lighting, weather and time of day across the entire scene.
</p>

<p align="center">
  <a href="#agent-skill"><strong>To install, just point your agent to this page.</strong></a><br>
  Then type <code>/pixel XXX</code> in Claude Code or <code>$pixel XXX</code> in Codex.<br>
  For best results, I recommend <strong>Astra 6.3</strong>, <strong>Opus 5.6</strong> or <strong>Sonnet 5.6</strong>.
</p>

<p align="center">
  <strong>What I’m tackling</strong><br>
  Inconsistent art &nbsp;·&nbsp; Mixed pixel sizes<br>
  Inconsistent palettes &nbsp;·&nbsp; Flat lighting<br>
  Sliding feet &nbsp;·&nbsp; Jittery animation<br>
  Flickering outlines &nbsp;·&nbsp; Broken parallax<br>
  Static shadows &nbsp;·&nbsp; Rain through roofs
</p>

<p align="center">
  <a href="launch/moon-gate.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="launch/moon-gate.png">
      <img src="launch/moon-gate.webp" width="768" alt="A fox parries a bolt in the rain. The view swings around the stage, then separates the paint, normals, shadows and reflections.">
    </picture>
    <br>
    <strong>▶ Moon Gate</strong> · 32 seconds · Full video
  </a>
</p>

At the parry, the fight freezes and the camera turns to show the stage in profile. Watch the red light cross the fox’s mask. The highlights and shadows move while the drawing stays still.

**Every scene makes the next one easier.** When I solve a problem in one scene, I turn the fix into a tool you can use in the next. The same [hand socket](docs/game.md#give-each-light-a-home) that keeps a lantern in place can hold a sword or a fishing rod through an entire walk cycle.

## Agent skill

Send your agent the link to this page with one request.

> Install the [Wet Pixels skill](skills/pixel/SKILL.md) in this project. Follow the [setup instructions](docs/install.md#skill-in-an-existing-game) and run the health check.

Replace `XXX` with what you want. Try the bundled ghost first, even in an empty project.

```text
/pixel Show the ghost at 3×.
Export its sprite sheet.
Include the frame data.
```

In Codex, start with `$pixel`. Here’s a request you can try with your own art pack.

```text
$pixel Find my run cycle.
Keep the original timing.
Show where the feet slide.
```

Your LLM uses the same local tools you can call from Python or the command line. Drawing, animation and [sprite sheet export](docs/program.md#export-a-sprite-for-any-engine) work without Godot. [See which commands write files](docs/program.md#what-touches-disk).

## Try it

<p align="center">
  <a href="./docs/install.md">
    <img src="docs/img/readme/badges.svg" width="400" alt="Requires: Python 3.10+, Pillow 10+; Export: PNG, JSON, WebP.">
  </a>
</p>

To export the ghost yourself, you only need Python and Pillow. On macOS or Linux, run these commands from the source folder.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
pixel doctor
```

[Windows and ZIP installs](docs/install.md)

```sh
pixel import skills/pixel/scripts/wet_pixels/screen/ghost.png --clip ghost -o build/ghost
pixel proof build/ghost --scale 3 -o build/proof.png
pixel export build/ghost --no-godot -o build/sheets
```

Open `build/proof.png` to check the drawing. In `build/sheets`, **ghost.png** holds the pixels and **actor.json** says where each frame starts, how long it lasts and where to put it. The editable layers stay in `build/ghost`.

<details>
<summary><strong>Use Python</strong><br>Read the pivot and save a frame</summary>

```python
from wet_pixels import Drawing

ghost = Drawing.load("build/ghost")
print(ghost.size, ghost.pivot)
ghost.flatten(0).save("build/frame.png")
```

</details>

<details>
<summary><strong>Use your own artwork</strong><br>Open a ZIP or Asep
