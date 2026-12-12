# anomalyco/tear

来源: https://github.com/anomalyco/tear

---

Deterministic simulation and model-based testing. Verify your code.

## README 摘录

<p align="center">
  <img src="brand/tear/sixy.png" width="256" alt="tear">
</p>

<h1 align="center">Tear</h1>

Paste this into your agent:

```text
Read https://raw.githubusercontent.com/anomalyco/tear/dev/skills/tear/SKILL.md and follow it. Look for bugs in this repo by writing Tear models. Only track state in a model when necessary; focus on writing quick models to find likely bugs.
```

**tear** is a toolkit for finding concurrency, state, and protocol bugs in real software—combining deterministic tests that drive real apps (one process, a whole system of apps, a browser component, or an app on a phone or simulator) with native multi-language property-based testing.

## What you get

- **Tests that drive your real app.** You describe the actions a user or client can take, and tear runs them in thousands of orders against the real code, checking your invariants after every step. No mocks, except for outside services like an LLM or a payment API, which tear stands in for.
- **Concurrency on purpose.** tear can run actions at the same time and choose the order of async tasks, so check-then-act races, lost updates and double claims show up in a test instead of in production.
- **Whole systems, deterministically.** Run a client and a server, a browser and its backend, or Workers and Durable Objects together, with tear as their network, clock and scheduler. You can also let tear choose the order of statements against a real MySQL server.
- **Property tests in TypeScript, Rust and Swift.** Generate inputs, check a rule, and run it all inside the test runner you already use (Bun, Vitest, Jest, `node:test`, `cargo test`, Swift Testing, XCTest). All three share one engine.
- **Shrinking.** When something fails, tear cuts it down to the smallest input or the shortest sequence of steps that still fails, so you start debugging from something you can read.
- **Exact replay.** Every failure comes with a replay token (`tpbt2_…` for property tests, `tpbt1_…` for model tests) bound to the test that produced it. Paste it back in and you get the same failure on any machine, every time, until you fix it.
- **A replay viewer.** Record a run and step through it with `tear view`: each action, reply and snapshot along the way. `tear view --explore` shows which paths were tried and which weren't.
- **Built for agents.** tear ships an agent skill, so a coding agent can add a first test to your project, prove it catches a planted bug, and hand you the replay command.

## Quickstart

### TypeScript

**Install.** `@anomaly/tear` ships the `tear` CLI (the native binary for your OS and CPU is picked automatically) and the packages your tests import.

```sh
npm install --save-dev @anomaly/tear     # or: bun add -d / pnpm add -D / yarn add -D @anomaly/tear
npm install --global @anomaly/tear       # optional: a global `tear` command
```

**Write a test.** Tests import from `@anomaly/tear/mbt`:

```ts
import { test, choice, expect, assert } from "@anomaly/tear/mbt";
```

**Use it.**

```sh
npx tear init shop && (cd shop && npm install)    # scaffold a test with a planted bug
npx tear test shop/shop.tear.ts --plant-bug       # find the bug: shrunk failure + replay command
npx tear test shop/shop.tear.ts --replay <token>  # reproduce it exactly
npx tear test shop/shop.tear.ts --fixed --runs 200
npx tear test shop/shop.tear.ts --record rec && npx tear view rec   # step through a recording
npx tear view --explore shop/shop.tear.ts         # explore branches live
```

### Rust

**Install.**

```sh
cargo install --locked --git https://github.com/anomalyco/tear tear-cli   # the tear CLI
```

A Rust test is a binary using the `tear-host` crate (its `Test` trait and `serve_tests`):

```toml
[dependencies]
tear-host = { git = "https://github.com/anomalyco/tear" }
```

**Use it.**

```sh
tear init my-test --kind host --lang rust     # scaffold a crate serving a test
tear test my-test --plant-bug                 # tear builds the crate and runs it
tear test my-test --replay <token>
tear test my-test --fixed --runs 200
```

### Swift

**Install.** Add the package and depend on the `TearHost` product (and `TearPBT` for property tests). Releases are tagged `v<version>`; SwiftPM reads those as ordinary semantic versions, and a URL dependency's identity is the repository name, `tear`:

```swift
// Package.swift
.package(url: "https://github.com/anomalyco/tear", from: "0.3.1"),
```

Then name that package in each product: `.product(name: "TearHost", package: "tear")`.

Install the `tear` CLI from npm or cargo:

```sh
npm install --global @anomaly/tear
# or: cargo install --locked --git https://github.com/anomalyco/tear tear-cli
```

**Use it.**

```sh
tear init my-test --kind host --lang swift    # scaffold a SwiftPM package serving a test
(cd my-test && swift build -j 2)
tear test --host my-test/.build/debug/mytest --plant-bug
tear test --host my-test/.build/debug/mytest --replay <token>
```

### Kotlin

**Install.** Add the checkout's `hosts/kotlin` buil
