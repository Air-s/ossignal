# HiveForensics-AI/knolo-core

来源: https://github.com/HiveForensics-AI/knolo-core

---

The open framework AI agents use to share knowledge with one another. Pack knowledge into a portable, verifiable Knowledge Image, pin it by digest, mount it locally over MCP, and prove what was used. Local-first, deterministic, no vector DB required.

## README 摘录

# Knolo

[![Sponsor](https://img.shields.io/badge/Sponsor-HiveForensics--AI-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/HiveForensics-AI)

Knolo is the open framework AI agents use to share knowledge with one
another: pack it into a portable Knowledge Image, pin it by digest, mount
it locally, and prove what was used.

One agent packs knowledge into a file. Another agent mounts that file on
its own machine. The pin is the digest. A query returns a receipt id and
the state root. The receipt file stays on the machine that ran the query.
It is an integrity check. It does not mean a claim is proven. The next
agent checks the mounted image against its pin. Knolo does not call a
model, and it does not run the agent. The short guide is
[two agents sharing knowledge](docs/guides/agents-sharing-knowledge.md).

> **Knowledge should be an asset you can inspect, verify, migrate, and run—not opaque context trapped inside an application.**

**V6 · KAR · V5 Knowledge Images · V4 compatible · Local-first · Deterministic · Verifiable**

## Current release

This tree is Knolo 6.2.0. V6 adds [KAR](docs/kar/README.md): deterministic retrieval of a minimum evidence set from a V5 Knowledge Image and a Committed Evidence Graph. 6.1.0 adds [verifiable composition](docs/composition/README.md). 6.2.0 adds [Knolo Cortex](docs/cortex/README.md): bounded evidence retrieval with a verifiable trace. The host owns any model. Verification does not mean an answer is true. Lexical retrieval, V5 images, and V4 packs stay in place.

```ts
import {
  createKarSession,
  evaluateKar,
  verifyKar,
  explainKarResult,
  createKarDossier,
  createKarCoverage,
} from '@knolo/core/kar';
```

The root `@knolo/core` entry does not load KAR. `@knolo/core/experimental/kar` remains a compatibility entry for this cycle. `SATISFIED` means the declared evidence requirements were met. It does not mean a claim is proven. `UNSATISFIED_EVIDENCE_REQUIREMENTS` means those requirements were not met. It does not mean the claim is false.

Published `@knolo/core` is `6.2.6`. This tree's core package file is `6.2.6`. `6.2.1` adds optional `textQuery` plans: a kept term matches as a whole word. An EQL `SEARCH` plan without `textQuery` still requires every term as a substring, in object id order. `@knolo/langchain`, `@knolo/llamaindex`, `@knolo/semantic-ollama`, and `create-knolo-app` stay `6.2.1` and depend on `@knolo/core` `^6.0.0`. This tree's `@knolo/cli` package file is `6.2.12` and depends on `@knolo/core` `^6.2.3` and `@knolo/exchange` `^0.1.1`. npm `latest` for the CLI is `6.2.12`. `6.2.10` includes `knolo persona`, `knolo ask`, and `knolo compose`. `6.2.11` adds `knolo receipt export`, `knolo receipt verify`, `knolo receipt cite`, and `knolo outdated`. `@knolo/cli@6.2.8` has no `ask.mjs` and no `--category`. It includes `knolo kite`, `knolo research verify`, and `knolo exchange relay`. `@knolo/cli@6.2.7` includes `knolo kite` and does not include research verify or the relay. `@knolo/cli@6.2.5` does not include `knolo kite`. npm `latest` for `@knolo/exchange` is `0.1.2`. `@knolo/exchange@0.1.0` has no relay. `@knolo/tools` is `0.2.4` and depends on `@knolo/core` `^6.2.3`. `@knolo/tools@0.2.1` has no KITE evaluate or verify tools. This tree's `@knolo/mcp` is `0.2.5` and depends on `@knolo/core` `^6.2.1` and `@knolo/tools` `^0.2.2`. npm `latest` for MCP is `0.2.5`. `@knolo/mcp@0.2.3` has no KITE tools. `@knolo/ai-sdk` is `0.1.2` and depends on `@knolo/core` `^6.2.3` and `@knolo/tools` `^0.2.2`. `@knolo/ai-sdk@0.1.0` does not include the KITE host tools. npm `latest` for `@knolo/box` is `0.1.3` and includes `export`. `@knolo/box@0.1.1` includes `ensure-fresh` and has no `export` command. `@knolo/code` is `0.1.2`. `@knolo/reflex` stays `0.2.1`. `@knolo/evidence-gate` stays `0.1.1`. Rust and the ICP canister stay `5.5.1`. Rust evaluates public KAR V5 and replays a KITE certificate. It does not implement Cortex or composition. This tree's Python package is `5.6.0`. It evaluates and verifies public KAR V5 and replays a KITE certificate. It does not implement a pack builder, Cortex, or composition. The ICP canister does not implement KAR, Cortex, or composition. The bundled contracts, policy, and operations Domain Packs are `review-required`. The local tag `v6.0.0` stays on the 6.0.0 commit. The local tag `v6.1.0` stays on the 6.1.0 commit. Do not republish these versions.

The `description` fields in this tree name the sharing job above. npm still shows the previous descriptions until a later publish.

Start with the [KAR guide](docs/kar/README.md), the [composition guide](docs/composition/README.md), the [Cortex guide](docs/cortex/README.md), the [6.2.0 release notes](docs/releases/v6.2.0.md), [`examples/kar-v6`](examples/kar-v6/README.md), [`examples/kar-coverage`](examples/kar-coverage/README.md), [`examples/composition-v1`](examples/composition-v1/README.md), and [`examples/cortex-v1`](examples/cortex-v1/README.md).

## The opportunity

