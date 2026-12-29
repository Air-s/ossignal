# AgentlyLabs/OpenFactory

来源: https://github.com/AgentlyLabs/OpenFactory

---

The open standard for AI factories, running on the AI plans you already pay for. Connect Claude Code, Codex, Grok and more in one terminal: one AI builds, another reviews, and you make the decisions.

## README 摘录

<p align="center">
  <a href="https://openfactory.agently.dev/film.mp4"><img src="assets/film.webp" width="100%" alt="A small pink worker types openfactory in a terminal. Then five terminals stand side by side: Codex, Grok, Claude Code, OpenCode and Antigravity. They fold into one, and that one shows every chat."></a>
</p>

<h1 align="center">OpenFactory</h1>

<h3 align="center">Made by <a href="https://agently.dev/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=openfactory">Agently</a></h3>

<h2 align="center">The open standard for AI factories</h2>

<p align="center"><b>Running on the AI plans you already pay for.</b><br>Connect Claude Code, Codex, Grok and more in one terminal. One AI builds, another reviews, and you make the decisions.</p>

<p align="center"><b><a href="https://openfactory.agently.dev/film.mp4">Watch the film</a></b> · <b><a href="https://openfactory.agently.dev">Try the live demo</a></b> · <a href="#connect-your-ai">Connect your AI</a> · <a href="#start-here">Set up a factory</a></p>

<p align="center">
  <a href="https://github.com/AgentlyLabs/openfactory/actions/workflows/test.yml"><img src="https://github.com/AgentlyLabs/openfactory/actions/workflows/test.yml/badge.svg" alt="Tests"></a>
  <a href="https://www.npmjs.com/package/@agentlylabs/openfactory"><img src="https://img.shields.io/npm/v/@agentlylabs/openfactory?label=version" alt="version"></a>
  <img src="https://img.shields.io/badge/dependencies-0-1A7A42" alt="No dependencies">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6550B5" alt="MIT"></a>
</p>

<table>
<tr>
<td width="50%" valign="top"><a href="#connect-your-ai"><img src="assets/accounts.webp" width="100%" alt="Two Claude accounts side by side, each with how much of the five hours and of the week is used"></a><br><b>All your AI plans, one terminal</b><br>Claude Code, Codex, Grok and more, with as many accounts as your plans allow. See every limit, and choose who answers.<br><b><a href="#connect-your-ai">Connect your AI</a></b></td>
<td width="50%" valign="top"><a href="#turn-your-agents-into-a-factory"><img src="assets/factory.webp" width="100%" alt="Four block characters on one conveyor belt: Find, Build, Check and Ship"></a><br><b>Your own AI factory</b><br>One agent builds, your tests check, another agent reviews. Roles, workflows and limits are plain files you own.<br><b><a href="#turn-your-agents-into-a-factory">Set up a factory</a></b></td>
</tr>
</table>

```bash
npm install -g @agentlylabs/openfactory   # once
openfactory                               # from then on, anywhere
```

It finds the AI tools you have and connects them. Already signed in? Then your first message is two key presses away.

> **No terminal? Use [Agently Rooms](#agently-the-same-idea-for-your-whole-company).** The same idea for your whole team, with nothing to host. **[Try Agently for free](https://agently.dev/?utm_source=github&utm_medium=readme&utm_campaign=openfactory)**

## Connect your AI

**You already pay for Claude, ChatGPT or Grok. Now they work side by side.**

<img src="assets/screen-accounts.png" width="100%" alt="The Accounts page with sample data: three Claude accounts, ChatGPT and Grok in one list, each with its plan and how much of the five hours and of the week is used. Below it, more about the chosen account.">

- **Several accounts of the same kind.** Work and private, or two plans, each with its own sign-in. Ones you have on this computer already are found, and one Enter adds them. Check what your plans allow first.
- **Every limit at a glance.** What is used in five hours and in the week, when it starts again, and a warning before one runs out.
- **Your sign-ins stay yours.** Each tool signs in by itself. OpenFactory never reads a password or a key, and needs no account of its own.

| | Several accounts | Chat | What is used | Builds and reviews |
|---|---|---|---|---|
| **Claude Code** | ✓ | ✓ | ✓ | ✓ |
| **Codex** | ✓ | ✓ | ✓ | ✓ |
| **Grok Build** | ✓ | ✓ | ✓ | With [a few lines of yours](docs/run.md#your-workers) |
| **Antigravity CLI** | | ✓ | ✓ | With [a few lines of yours](docs/run.md#your-workers) |
| **Gemini CLI** | ✓ | In its own app | | With [a few lines of yours](docs/run.md#your-workers) |
| **OpenCode** | | ✓ | | With [a few lines of yours](docs/run.md#your-workers) |

We use the first two ourselves. The others follow their own docs, and we have not signed in with them yet.

## Know what every agent is doing

**The hard part of running five agents is noticing the one that went quiet.** Press `w` and see all of them in one list.

<img src="assets/screen-who.png" width="100%" alt="The list Who is doing what with sample data: one Claude chat asks a question, one has shown no activity for 6 minutes, two agents are at work and one finished 70 minutes ago. Each says what it did last.">

- **Who needs you, who is quiet, who works.** With what each one did last, and how long ago.
- **Hand over with one key.** Another account go
