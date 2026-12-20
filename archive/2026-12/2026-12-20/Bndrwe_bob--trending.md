# Bndrwe/bob

来源: https://github.com/Bndrwe/bob

---

3D modeling, lighting and path tracing for AI agents. One 1.08 MB file, no dependencies.

## README 摘录

# Bob

**A 3D modeling, lighting and rendering engine for AI agents.** One 1.09 MB file, no dependencies.

> **Bob is built for AI agents.** You tell your agent what you want; it writes a short Bob script,
> reads the checks Bob sends back, fixes its own mistakes and hands you the model, picture or video.
> To edit by hand, open Bob's files in Blender or any 3D tool.

**[Download the latest release](https://github.com/bndrwe/bob/releases/latest)** or [install in one
line](#how-to-use-it). If you want to support future work on Bob,
[buy me a coffee](https://buymeacoffee.com/bndrw88).

- **Small:** one static binary of 1,093,104 bytes, no dependencies.
- **Fast:** on Bob's 31-part benchmark set, up to 407x faster than Blender (192x on average) and
  up to 4.3x faster than Sculta (1.9x on average) ([numbers and limits](#benchmarks)).
- **Photoreal:** a CPU path tracer with HDRI and physical skies, real metals, glass, subsurface
  scattering, photo textures, depth of field and lens effects.
- **Made for agents:** the core language fits on one screen (`bob spec`, about 1,300 tokens), and
  every part comes back with compact checks an agent can read (closed solid, holes, volume, size,
  parts that almost touch), so it can see and fix its own mistakes. Errors give the line, the
  column and the fix, and `--preview` checks a scene without a full render. Since 0.1.7 an agent
  reads about 43% fewer tokens learning Bob and checking its work. Works from the shell or as an
  [MCP server](tools/mcp/README.md).

![Bob against Sculta and Blender](bench/results/figures/summary.png)

## How to use it

You don't need to learn Bob. Your agent does.

**1. Install it.** Paste this to your coding agent (Claude Code, Codex, Cursor, or any agent with a
shell):

```
Install Bob from github.com/bndrwe/bob by running its installer: tools/install.sh on Linux or
macOS, tools/install.ps1 in PowerShell on Windows. Then run `bob spec` to learn the language.
```

It runs natively on Linux and in cloud agents, and on macOS and Windows through Docker or WSL. Using Claude Desktop, Cursor
or another MCP app? The installer also sets up Bob's [MCP server](tools/mcp/README.md) and prints
the line to add.

**2. Ask for what you want, in plain words.**

> A white ceramic coffee mug on a walnut table, soft morning light from a window. Render it at
> 1080p and give me a GLB I can open in Blender.

> A wall bracket for a 25 mm pipe with two screw holes, as an STL I can 3D print.

> A 5 second camera orbit around a brass desk lamp, as a looping GIF.

**3. Your agent builds it with Bob.** It writes a few lines of Bob script and runs it. Bob builds
each part, usually in milliseconds, and reports back on each one: is it a closed solid, how many pieces,
how many holes, its volume and size, and whether two parts almost touch without being joined.
That last one catches mistakes a person would only notice in the picture:

```
warning: parts "mug" and "handle" almost touch (gap 0.0055); join them with add() or move one
- mug: V=128 F=98 WT=ok NM=0 B=0 g=0 vol=0.167 bbox=[-0.40,-0.40,0.00]..[0.40,0.40,1.00]
- handle: V=300 F=290 WT=ok NM=0 B=0 g=0 vol=0.005 bbox=[0.41,-0.05,0.20]..[0.64,0.05,0.80]
```

The agent reads that, attaches the handle, and runs it again:

```
- mug: V=422 F=400 WT=ok NM=0 B=0 g=1 vol=0.172 bbox=[-0.40,-0.40,0.00]..[0.62,0.40,1.00]
```

One solid part with one hole through it (`g=1`, the handle loop). Then Bob renders the scene.

**4. Get your files.** Pictures as PNG, animations as GIF or video, and models as GLB, STL or OBJ
for Blender, a 3D printer, a game engine or a web page.

**5. Change it by asking.** "Make the mug blue and the handle thicker." The agent edits the script
and Bob rebuilds it, usually in well under a second. To edit by hand, open the GLB in Blender; Bob's add-on
brings in its materials, camera and lights ([details](#using-bobs-files-in-other-tools)).

<details>
<summary><b>Install it yourself</b></summary>

On Linux or macOS:

```sh
curl -fsSL https://raw.githubusercontent.com/bndrwe/bob/main/tools/install.sh | sh
```

On Windows, in PowerShell:

```powershell
irm https://raw.githubusercontent.com/bndrwe/bob/main/tools/install.ps1 | iex
```

Bob is a 64-bit Linux program (its compiler, Rattle, only targets x86-64 Linux), which is where
most agents run anyway: cloud agents, CI and dev containers run it natively. On a Mac the installer
runs it through Docker (Docker Desktop, OrbStack or Colima), on Windows through WSL, so `bob`
works the same everywhere. On Apple Silicon the installer runs it under QEMU inside Docker,
because Docker's default Rosetta emulation gives wrong results for Bob
([#34](https://github.com/bndrwe/bob/issues/34)). The installers also save `skills/bob/SKILL.md` as a Claude Code skill;
for other agents, put it wherever the agent reads its instructions.

To download the binary by hand, take it from the
[latest release](https://github.com/bndrwe/bob/releases/latest). Each new binary on `main` is
k
