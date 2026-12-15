# facebookresearch/code-proof

来源: https://github.com/facebookresearch/code-proof

---

Agentic skill that find bugs in real code with Lean 4, and prove their absence in C

## README 摘录

# code-proof

Find bugs in real code with Lean 4, and prove their absence in C. Builds on the axiomatic basis for computer programming introduced by Sir Charles Antony Richard (Tony) Hoare (1934–2026).

Every report states the lane used, the scope of the theorem, and what remained unchecked. Never describe code as "verified" or "guaranteed" without those limits.

| Lane | Goal | How it works | Languages | Typical time | Interaction |
|---|---|---|---|---|---|
| **breeze** | Find bugs | Encodes a few functions in a small imperative Lean model, logs each simplification in `LEDGER.md`, proves or refutes the spec, and replays counterexamples on the real code | Any | Minutes | Low; runs autonomously |
| **flight** | Find bugs across many functions and protocols | Translates code mechanically into a Lean semantics tested against the language's compiler/interpreter, proves functions equal to Lean models, and proves or refutes multi-function properties over them (Leanified Hoare Logic, LHL) | Any (15 bootstrapped example semantics and frontends; all grow on demand) | Days to weeks | Pauses for property approval and semantics extensions |
| **cert** | Prove absence of bugs | Extracts C into CompCert's formal C semantics (`Csem`) and proves absence of undefined behaviour, postconditions, or any-client library contracts in Lean | C only (Linux x86_64) | Days to weeks | Pauses for assumptions and proof gaps |

**What a theorem guarantees.** Breeze and flight primarily find bugs: a replayed counterexample proves a real bug, while a proof only holds as far as the encoding (breeze) or tested semantics (flight) matches the real code. Cert proves absence of undefined behaviour in CompCert's `Csem` plus the stated spec for the extracted C file. Its trusted base is the Lean port of `Csem`, the libc specs, the C front end, the theorem statement, and any SafeC edits; it does not cover signed overflow (which wraps in `Csem`), termination, stack overflow, unmodelled concurrency, or compiler binaries.

**Self-contained.** `skills/code-proof/` holds breeze's Lean package (from [leanified-hoare-logic](https://github.com/facebookresearch/leanified-hoare-logic)), flight's semantics (`semantics/`), and cert's verifier (`proofcert/`, from [proofcert](https://github.com/facebookresearch/proofcert)); `skills/code-proof/PINS.toml` records the commit for each component.

**Included flight semantics are bootstrapped examples, not complete language specs.** The 15 shipped languages (`C`, `C++`, `C#`, `Erlang`, `Go`, `Hack`, `Java`, `JavaScript`, `Kotlin`, `OCaml`, `PTX`, `Python`, `Rust`, `Swift`, `TypeScript`) are starting points that the agent extends on demand and checks against each language's pinned compiler or interpreter (see [`skills/code-proof/semantics/README.md`](skills/code-proof/semantics/README.md)).

When flight must add a construct or grow a language, it extends that `semantics/` directory itself, on a `dev` branch, and offers the tested batches upstream as pull requests (flight step 4, `semantics/AGENTS.md`). Project-specific APIs belong in `.code-proof/flight/Overlay/`.

## Install

Any of these options installs the identical folder:

| Harness | Command |
|---|---|
| Claude Code (plugin) | `/plugin marketplace add facebookresearch/code-proof`, then `/plugin install code-proof@code-proof` |
| Claude Code, Codex, pi, Cursor, Gemini CLI, GitHub Copilot, OpenCode, and other Agent Skills harnesses | `npx skills add facebookresearch/code-proof` (add `-g` for every project, `-a <agent>` for one harness) |
| GitHub Copilot, Claude Code, Cursor, Codex, Gemini CLI | `gh skill install facebookresearch/code-proof code-proof` |
| From a clone or extracted archive | `bash install.sh` (copies `skills/code-proof` to `~/.agents/skills/code-proof` and `~/.claude/skills/code-proof`) |

Afterwards, ask your agent to check a function:

- **Quick check (breeze — minutes, any language):**
  ```text
  Use the code-proof skill in breeze lane to check parse_header
  in src/parser.c against its docstring.
  ```
- **Multi-function check (flight — any language; 15 bootstrapped example semantics and frontends, extended on demand):**
  ```text
  Use the code-proof skill in flight lane on src/ringbuf.cpp to
  look for bugs in push/pop: out-of-bounds access and FIFO order.
  ```
- **CompCert C proof (cert — C safety or any-client library contract):**
  ```text
  Use the code-proof skill in cert lane on src/decode.c to prove
  no undefined behaviour in CompCert Csem for all valid inputs.
  ```

Alternatively say *"Use the code-proof skill on …"* — once preflight completes, it suggests the appropriate lane and seeks approval before starting. Preflight (`skills/code-proof/scripts/preflight.sh`) examines tools for each lane first and reports anything missing.

## Requirements

`prerequisites.json` enumerates them together with installation guidance:

- **all lanes:** bash, python3 3.11+, git, jq, and Lean via [elan](https://github.com/leanprover/elan) (the too
