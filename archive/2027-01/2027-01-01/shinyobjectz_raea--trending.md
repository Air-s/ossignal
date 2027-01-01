# shinyobjectz/raea

来源: https://github.com/shinyobjectz/raea

---

Render Anything Engine: tell your AI what to make. Videos, motion graphics, 3D and games in TypeScript, with Solid and Three.js, rendered on your own GPU. macOS, Linux and Windows.

## README 摘录

<p align="center">
  <a href="https://renderanything.ai"><img src=".github/readme/banner.webp" width="100%" alt="Render Anything. Make more. Learn faster. Videos, graphics and games, with your AI agent."></a>
</p>

<p align="center">
  <a href="#get-it"><b>Install</b></a> ·
  <a href="https://renderanything.ai">Website</a> ·
  <a href="https://renderanything.ai/docs">Guide</a> ·
  <a href="https://renderanything.ai/4k-render-benchmark">Benchmark</a> ·
  <a href="https://github.com/shinyobjectz/raea/releases">Releases</a>
</p>

**Render Anything makes videos, ads, motion graphics and games on your own computer.** Your AI agent does the editing, and you say what to change. The engine and its command are called `raea`.

The picture above is a film it drew: 180 frames in 0.8 seconds, from [one file of code](.github/readme/banner.tsx).

## Get it

Mac (Apple silicon) and Linux (x86_64):

```sh
curl -fsSL https://raea.io/install | sh
```

Windows 10 and 11, in PowerShell:

```powershell
irm https://raea.io/install.ps1 | iex
```

It's free and needs no account. Claude Code, Codex and other agents that can run a command learn how to use it from the skill that comes with it. Then ask for something:

> Cut these clips into a 15-second ad with captions. Try three openings, in 9:16 and 1:1.

Linux uses the system's FFmpeg, and its sound for music: `sudo apt install ffmpeg libasound2t64 libpipewire-0.3-0`. Used raea before? [See what changed](#coming-from-02).

## Every version, in one place

<p align="center"><img src=".github/readme/app.webp" width="100%" alt="24 versions of an ad for a made-up drink in one grid: four openings, two lengths and three shapes, with one playing and a comment beside it"></p>

`raea serve` opens your work in the browser.

- **Cut by the words.** raea hears who says what. Your agent picks lines, not timecodes, and captions follow when the cut changes.
- **One cut, every version.** Openings, offers, lengths and sizes share it, so one change reaches them all.
- **Comment on the picture.** Pause, point and write. Your agent answers with what it was and what it is now.
- **See what works.** Find what the best posts in your field have in common, and put it in the next brief.

## Fast where campaigns are slow

<p align="center"><img src=".github/readme/speed.png" width="100%" alt="Making all 12 ads: Render Anything 36.5 seconds, Remotion 12 minutes 8, HyperFrames 14 minutes 22. Changing the price in all 12: 7.9 seconds, 12 minutes 9 and 13 minutes 33."></p>

Campaigns repeat themselves: the same footage under a different opening or price. Render Anything makes each part once and uses it in every ad that has it, so it draws 2,062 of the campaign's 12,084 frames. You don't set anything up.

These are each tool's own render command on an M5 Pro. A script made for one campaign could have the others share parts too. [The benchmark](https://renderanything.ai/4k-render-benchmark) says how it was measured and where it won't help.

## A film is code

<p align="center"><a href=".github/readme/flight.tsx"><img src=".github/readme/flight.webp" width="100%" alt="Pip, a black cat in flying goggles, winks and rolls a little red plane upside down through the clouds."></a></p>

Pip gives you a wink. Now watch the wingtips. As the plane rolls, the camera pulls back to keep them in frame. Both moves follow the same number, `progress`, which goes from 0 to 1 between frames 14 and 82.

```tsx
const progress = roll === "off" ? 0 : ramp(frame, 14, 82);
const wide = sin(PI * progress) ** 2;
camera.position.set(0, 2.3, 12.8 + 10 * wide);
plane.rotateX(-2 * PI * easeInOut(progress));
```

**Try it yourself.** Save [flight.tsx](.github/readme/flight.tsx). That one file draws everything from Pip’s goggles to the clouds. Run these commands in the same folder to make the film above, then a second take that keeps the wink and skips the roll.

```sh
raea render flight.tsx flight.mp4 --in rays=on
raea render flight.tsx cruise.mp4 --in rays=on,roll=off
```

A scene can mix text, footage, sound and 3D using [Solid](https://www.solidjs.com) and [Three.js](https://threejs.org). Run `raea page flight.tsx` to see your changes as you save. Try changing the red paint to `#6236ff`.

<details>
<summary>Web pages, games and video export</summary>

- `raea page flight.tsx site` builds a website that plays the scene directly in the browser.
- Save [the sample game](sdk/help/game.tsx) as `game.tsx` and run `raea play game.tsx` to play it in a window.
- `raea render scene.tsx ad.mp4 --all` renders every version and size in a [project](https://renderanything.ai/docs/versions).

Video export runs on your GPU without a browser. On Macs and on Linux with Intel graphics, video stays on the GPU from the source footage to the finished file. Other systems use FFmpeg, which takes longer.

</details>

### Real light, when you want it

Park the plane and look under the wheels. On the left, the floor is plain blue. On the right, the wheels cast soft shadow
