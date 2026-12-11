# cloudflare/security-audit-skill

来源: https://github.com/cloudflare/security-audit-skill

---

A coding-agent skill for multi-phase security audits with independently verified, machine-readable findings

## README 摘录

# security-audit

A coding-agent skill that turns your agent into a security auditor. It audits a whole codebase, reviews each change in CI against the result of that audit, and can go deeper with a six-phase workflow of isolated agents that reproduces findings in a sandbox.

This is the skill that seeded Cloudflare's vulnerability discovery harness, described in [Build your own vulnerability harness](https://blog.cloudflare.com/build-your-own-vulnerability-harness). The harness grew into a multi-stage, fleet-wide system; this skill is the single-repo starting point it evolved from.

The first part is for the people who use the skill. The second part is for the agent that installs and runs it, and for anyone who wants the details.

## For humans

Ask your coding agent, in the repository you want to check:

```
security audit this codebase
security review of this branch against main
write a threat model file for this repository
```

The agent picks the workflow, reads the repository, and tells you what it plans to run, how many agents, how long, and what it will cost. It asks before it starts agents, before it sends public package names to an advisory database, and before it fetches dependency source. Your code goes only to the model provider of your harness.

What you get: a report of security defects, each with the attack path through the code, the impact, a fix, and the verdict of a second, independent check. Questions that only code outside the repository can answer are listed for the owners.

What to expect:

- A full audit of a medium repository takes about 1-2.5 hours and $17-51 at effort `medium`; a small one 20-40 minutes.
- Findings are strong leads from reading the code, not proof: the default audit runs no code. Confirm them before you act.
- Two runs find different defects. For important code, let the agent run it twice; it merges both runs into one report.

Needs: a coding agent with sub-agents (OpenCode, Claude Code, Codex, or Pi / oh-my-pi; see the table under Install), Node.js 18 or later, and git.

To install it, give your agent this README and ask it to install the skill (`For agents`, `Install`).

Questions and feedback: security-ai-research@cloudflare.com

## For agents

### Install

Clone the repository:

```bash
git clone https://github.com/cloudflare/security-audit-skill.git ~/src/security-audit-skill
```

Copy the skill directory into the skills directory of your harness. Copy it, with links resolved, rather than linking to the clone: a skill that changes during an audit mixes two versions (`plan-units.cjs` warns about a symlink or uncommitted changes).

| Harness | Skills directory |
|---------|------------------|
| OpenCode | `~/.config/opencode/skills/` |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Pi / oh-my-pi (`omp`) | `~/.omp/agent/skills/` |

```bash
SKILLS=~/.config/opencode/skills   # the directory of your harness, from the table
mkdir -p "$SKILLS"
rm -rf "${SKILLS:?}/security-audit" && cp -rL ~/src/security-audit-skill/skills/security-audit "$SKILLS/security-audit"
ls "$SKILLS/security-audit/SKILL.md"   # check: the harness reads this file
```

If your harness version uses another directory, check its documentation; then start a new session and ask the agent which skills it has: `security-audit` must be in the list. To update, pull and copy again. The scripts need Node 18 or later and git; they have no other dependencies.

Tested on one small repository (5 units), with `gpt-6.1-sol` and `claude-opus-5-5` at effort `medium`, every step from the unit review to the final report, reviewers started by `delegate/run-agents.cjs`:

| Harness | Version | gpt-6.1-sol | claude-opus-5-5 | Setup |
|---------|---------|-------------|-----------------|-------|
| OpenCode | 1.18.34 | done, 40 min | done, 36 min | none |
| Claude Code | 2.1.318 | done, 19 min | done, 18 min | none |
| Codex | 0.166.0 | done, 26 min | not tested yet | driver with `--sandbox danger-full-access`; see `DELEGATION.md` |
| Pi / oh-my-pi (`omp`) | 18.16.0 | done, 37 min | not tested yet | this run started the reviewers with `run-agents.cjs --harness opencode`; use the native OMP reviewers of `DELEGATION.md` instead |

All finished runs found the same core defects. Run time and findings vary between runs.

Settings: any capable model. Reasoning effort `high` gives the most depth; `medium` cuts the cost and the time. Use the same model and effort for the driver and every agent. `DELEGATION.md` (`Notes for each harness`) lists what to check in each harness before a large audit.

### What it does

The agent chooses the mode from the request (`SKILL.md`, `Choose a workflow`). A security question or a focused review uses guidance mode: the agent reads the parts of the skill that fit and writes no audit files. A request for a threat model file gets one draft (`THREAT-MODEL.md`). The other three are workflows. The first two are one design: they share the reviewer rules, the finding contract, an
