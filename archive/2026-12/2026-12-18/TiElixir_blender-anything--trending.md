# TiElixir/blender-anything

来源: https://github.com/TiElixir/blender-anything

---

Film a place on your phone, get it back in Blender at real size. An agent skill that measures first and labels its guesses.

## README 摘录

<p align="center">
  <img src="docs/assets/hero.svg" width="100%" alt="BLENDER-ANYTHING. Film a place on your phone, get it back in Blender at real size. A small room is drawn half as a wireframe and half solid, with labels: clock, plus or minus 4 cm; floor tiles, 60 cm; box depth, guess." />
</p>

<p align="center">
  <a href="https://github.com/TiElixir/blender-anything/actions/workflows/test.yml"><img src="https://github.com/TiElixir/blender-anything/actions/workflows/test.yml/badge.svg" alt="Test status" /></a>
  <a href="https://www.blender.org/download/"><img src="https://img.shields.io/badge/Blender-5-f0a33a?logo=blender&logoColor=white" alt="Blender 5" /></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&logoColor=white" alt="Python 3.10 or newer" /></a>
  <a href="#quick-start"><img src="https://img.shields.io/badge/Claude_Code-plugin-d97757?logo=claude&logoColor=white" alt="Claude Code plugin" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-3fb950" alt="MIT license" /></a>
</p>

<p align="center">
  <a href="#quick-start"><b>Quick start</b></a> ·
  <a href="#what-to-give-it"><b>What to give it</b></a> ·
  <a href="#how-it-works"><b>How it works</b></a> ·
  <a href="#how-well-it-works"><b>Accuracy</b></a> ·
  <a href="#documentation"><b>Docs</b></a>
</p>

**Give your coding agent a video of a real place. It works out where the camera was, measures the scene, rebuilds it in Blender, matches the light, and tells you what it measured and what it guessed.**

<p align="center">
  <img src="docs/assets/hero.gif" width="626" alt="Four square views of one camera move, playing in step. Top left: a phone pans across a room with a hanging egg chair, patterned curtains, a red wardrobe and a cuckoo clock. Top right: the same shot made in Blender. Bottom left: the scene as a white wireframe on black. Bottom right: the scene in plain grey Workbench shading." />
  <br /><sub>Four views of the same moment: the phone video, the Blender scene rebuilt from it, its wireframe, and the model in Workbench.<br />It is ordinary geometry that you can select, edit and light again. This room was made with Claude Opus 5.5 at xhigh effort.</sub>
</p>

## What you get

| | |
|---|---|
| **A solved camera** | The phone's position for each marked frame, worked out together with the walls, ground, roofs and objects. |
| **Real sizes** | Everything in metres, scaled from floor tiles, bricks or one known door height. |
| **Matched light** | The phone's changing exposure and lens glow are fitted, then colours are corrected against the footage. |
| **The same shot** | A camera in the scene follows your phone's path. |
| **The evidence** | Every object is listed as measured, estimated or guessed, with an error in centimetres where there is one. |

It is an agent skill plus ordinary Python scripts, and the scripts run on your computer. Your agent does see the frames it looks at, so its provider's privacy terms apply to them.

## Quick start

You need [Blender 5](https://www.blender.org/download/), [ffmpeg](https://ffmpeg.org/download.html) and Python 3.10 or newer.

**1. Install the plugin** in Claude Code:

```
/plugin marketplace add TiElixir/blender-anything
/plugin install blender-anything@blender-anything
```

**2. Ask:**

> Rebuild this room in Blender from D:\videos\living-room.mp4. The floor tiles are 60 cm, and floorplan.jpg is my robot vacuum's map.

Your agent installs the Python packages it needs into a `.venv` folder inside your project. Your other Python installs are left alone.

Other agents that read `SKILL.md` folders can use `skills/blender-anything` directly. Only Claude Code has been tried so far, with Claude Opus 5.5.

> [!TIP]
> No video to hand? Clone the repository and try a sample: *"Rebuild examples/courtyard/clip.mp4 in Blender. The paving slabs are 80 by 50 cm."*

## What to give it

| input | | what it is for |
|---|---|---|
| A phone video | required | Camera path, shapes, colours and light |
| One known size | recommended | Sets the scale: a tile, a brick, a door. Without it, sizes are only relative |
| A robot vacuum's floor plan | optional | A second opinion on the room's outline, wall angles and scale |
| A phone LiDAR scan | optional | Real size with nothing to measure in the video, and a check on walls and heights |
| A RealityScan or other photogrammetry model | optional | A check on the shape, or the camera solve itself with no marking |

### The robot vacuum trick

If you own a robot vacuum that maps your home, it has already drawn your floor plan. Take a screenshot of the map in its app and hand it over with the video.

The room at the top of this page was made that way. Its floor tiles set the scale, and the vacuum's map was the check:

- **Walls.** One wall looked slanted in the solve, by about 19°. The map shows the same wall at about 18°.
- **Scale.** The map is built from 5 cm squares, which g
