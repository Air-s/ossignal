# EddizEge/nobody

来源: https://github.com/EddizEge/nobody

---

A man who does not exist, drawn live in your browser. Pull his cheek, splash him, make it snow, or drag him from 8 to 90. TypeScript, WebGPU and Web Audio: no image files, no 3D scans.

## README 摘录

![The same man at 8, 24, 58 and 90, side by side, looking straight at you from a dark background.](docs/ages.jpg)

# Nobody

A man who does not exist, drawn live by your graphics card. Take hold of his cheek and pull. Throw a glass of water at him, turn on the hair dryer, make it snow. Or drag one slider and watch the same face go from 8 to 90.

There are no image files, no 3D scans, no sound files and no runtime libraries: only TypeScript, WebGPU and Web Audio, built into one HTML file. His face was measured from AI-generated portraits, and those measurements are in the code as tables of numbers. [What was measured](#what-was-measured) says what they are.

**[Meet him](https://lab.edizegemercan.com/play/nobody/)** · **[Watch the film](https://lab.edizegemercan.com/posts/nobody/#film)**

![Five stages of the same head: a grid of points, a white surface, skin without light, skin in studio light, and the finished man with hair and wet eyes.](docs/layers.jpg)

## Run it

You need Node 20.19 or newer in the 20 line, or 22.12 and up (this is what Vite asks for).

```sh
npm ci
npm run dev      # http://127.0.0.1:5510
npm run build    # writes dist/index.html
```

The build is a single HTML file of about 3.3 MB (2.5 MB gzipped). Put it on any web server that uses https, because browsers keep WebGPU closed on plain http addresses. Opening the file from your disk works too.

`npm run typecheck` checks the types. `npm run count` counts the lines of code.

## Controls

| Input | What it does |
|---|---|
| Left button on his face | Take hold of it and pull, or use the tool in your hand |
| Left button beside him | Turn around him |
| Right or middle button | Turn around him. Close up, move over his face |
| Wheel, or `+` `-` | Closer, further away |
| Arrow keys | Turn around him. Close up, move over his face |
| `Home` or `0` | Back to the first view |
| `1` `2` `3`, or the icons on the right | Flashlight, water, hair dryer |
| Slider on the left | How cold or hot the room is |
| Slider at the bottom | His age |
| `Space`, `Shift` and arrows | Use and aim the tool with the keyboard |

On a touch screen one finger pulls. Two fingers that land together move the camera, and a second finger that lands later takes the other cheek.

## Address parameters

| Parameter | Effect |
|---|---|
| `?yas=24` | Start at that age, from 8 to 90 |
| `?lang=en`, `tr`, `es`, `zh`, `ja` | Language |
| `?hafif=1`, `0` | Force the lighter version on or off. It uses smaller maps and has no water and no sweat |
| `?usul=0`, `1`, `2` | How carefully the page opens: `0` at full speed, `1` as on a weak computer, `2` as after an opening that was cut short |
| `?alet=0` | No tools, only the man |
| `?kayit=1` | For recordings: no ring at the cursor, and `H` hides the interface |

![His wet face from close up, eyes closed. A film of water runs over his forehead and drops hang on his cheeks.](docs/water.jpg)

## How it works

**The head.** One control mesh is subdivided three times into about 165,000 points. Age and expression only move those points, their order never changes, so everything that is attached to the skin stays attached. See [`src/kafes/kafa.ts`](src/kafes/kafa.ts).

**Skin colour is blood and melanin.** Every spot of skin stores how much melanin, blood and oxygen it holds. A two-layer model over 31 wavelengths turns that into a colour. Light then spreads under the surface over distances from 0.12 to 4 mm, and shines red through his ears when you hold the flashlight behind them. See [`src/cizici/renk.ts`](src/cizici/renk.ts), [`src/cizici/yuzey.wgsl`](src/cizici/yuzey.wgsl) and [`src/cizici/fenerderi.wgsl`](src/cizici/fenerderi.wgsl).

**Pores and creases.** A compute shader scatters the pores once at the start and connects them with fine lines. Close up, the finest relief is a three-dimensional cell pattern cut by the surface of the skin. It is computed in real millimetres, so it does not stretch where the texture map does. See [`src/doku/uret.wgsl`](src/doku/uret.wgsl) and [`src/hucre/kubbe.wgsl`](src/hucre/kubbe.wgsl).

**A cheek you can pull.** Under the skin is a body of 51,855 small tetrahedra, soft for fat and stiff for cartilage. It is solved on the graphics card 480 times per second. The same tissue makes his expressions: 23 muscles, driven by action codes in the style of the Facial Action Coding System. Pressure pushes the blood out of the skin and it comes back when you let go. See [`src/fizik/coz.wgsl`](src/fizik/coz.wgsl), [`src/fizik/kas.ts`](src/fizik/kas.ts) and [`src/fizik/harita.wgsl`](src/fizik/harita.wgsl).

**Hair without triangles.** 197,162 hairs grow from a seed at the start. Compute shaders draw them one by one, work out exactly how much of a pixel each hair covers, and keep the three nearest per pixel. See [`src/kil/kok.ts`](src/kil/kok.ts) and [`src/kil/kil.wgsl`](src/kil/kil.wgsl).

**Studio light.** Three rectangular lamps, seen from 32 points for their soft shadows. Light that bounces from skin to skin is r
