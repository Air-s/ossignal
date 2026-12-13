# MervinPraison/PraisonAI

来源: https://github.com/MervinPraison/PraisonAI

---

Private AI agents for highly regulated teams, and for anyone who wants AI on their own computer. Open-source Python agent framework that runs fully offline.

## README 摘录

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/logo_dark.png" />
    <source media="(prefers-color-scheme: light)" srcset=".github/images/logo_light.png" />
    <img alt="PraisonAI Logo" src=".github/images/logo_light.png" width="250" />
  </picture>
</p>

<!-- mcp-name: io.github.MervinPraison/praisonai -->

<p align="center">
<a href="https://github.com/MervinPraison/PraisonAI"><img src="https://static.pepy.tech/badge/PraisonAI" alt="Total Downloads" /></a>
<a href="https://github.com/MervinPraison/PraisonAI"><img src="https://img.shields.io/github/v/release/MervinPraison/PraisonAI" alt="Latest Stable Version" /></a>
<a href="https://github.com/MervinPraison/PraisonAI"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License" /></a>
</p>

# PraisonAI

**AI agents that run on your own computers, even fully offline.**

[2M+ downloads](https://pepy.tech/projects/praisonai) · [9.3K stars](https://github.com/MervinPraison/PraisonAI) · [600+ releases in the last year](https://github.com/MervinPraison/PraisonAI/releases) · [80+ contributors](https://github.com/MervinPraison/PraisonAI/graphs/contributors) · MIT

<table>
<tr>
<td colspan="3">
<b>Private AI</b> <i>(early access)</i><br />
Private AI that earns trust one task at a time. Each task moves to your own AI only after it passes a test. If quality slips, it moves back automatically, and every step is recorded for regulators. For banks, insurers and hospitals.<br />
<a href="https://praison.ai/enterprise/"><img src=".github/images/readme/talk-to-us.svg" alt="Talk to us" width="168" height="40" align="right" /></a>
<a href="#how-the-handover-works-early-access">How the handover works</a> · <a href="#whats-new">What's new</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="src/praisonai-agents"><b>Agents</b></a><br />
<sub>Python agent framework: teams, workflows, memory, tools.</sub><br />
<code>pip install praisonaiagents</code><br />
<a href="#quick-start">Your first agent</a>
</td>
<td width="33%" valign="top">
<a href="src/praisonai-bot"><b>Bot</b></a><br />
<sub>Your agent on Telegram, Discord, Slack and WhatsApp, 24/7.</sub><br />
<code>pip install "praisonai-bot[gateway,bot]"</code><br />
<code>praisonai-bot onboard</code>
</td>
<td width="33%" valign="top">
<a href="src/praisonai-code"><b>Code</b></a><br />
<sub>An agent in your terminal that reads and edits your code.</sub><br />
<code>pip install praisonai-code</code><br />
<code>praisonai-code code</code>
</td>
</tr>
<tr>
<td valign="top">
<a href="src/praisonai-mcp"><b>MCP</b></a><br />
<sub>Your agents and tools inside Cursor, Claude Desktop and other MCP clients.</sub><br />
<code>pip install praisonai-mcp</code><br />
<code>praisonai-mcp connect cursor</code>
</td>
<td valign="top">
<a href="src/praisonai-train"><b>Train</b></a><br />
<sub>Fine-tune an open model on your own GPUs, and train agents on past runs.</sub><br />
<code>pip install "praisonai-train[llm]"</code><br />
<code>praisonai-train --help</code>
</td>
<td valign="top">
<b>All of it</b><br />
<sub>CLI, bots, dashboard and integrations in one install.</sub><br />
<code>pip install "praisonai[dashboard]"</code><br />
<code>praisonai setup</code>
</td>
</tr>
</table>

<p align="center">
  <img src=".github/images/readme/offline-ollama.gif" alt="A terminal: offline.py creates an Agent with model ollama/llama3.2, the API key is shown as none, and the agent answers why the sky is blue in under three seconds" width="800" />
  <br />
  <sub>A real run with <code>pip install praisonai</code>: a local Llama 3.2 model through Ollama, with no API key set.</sub>
</p>

## How it fits together

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/images/readme/architecture-dark.svg" />
    <img src=".github/images/readme/architecture-light.svg" alt="Chat apps and your tools on the left connect to PraisonAI in the middle: the Agents core with Bot, Code, MCP and Train. On the right, cloud models or your own models running fully offline. Underneath, Private AI for regulated teams: Watch, Test, Hand over, Roll back, Record." width="880" />
  </picture>
</p>

## Quick start

Set a key for any supported provider (OpenAI shown here), or skip the key and use a local model as in the next section.

```bash
pip install praisonai
export OPENAI_API_KEY="your-api-key"
```

```python
from praisonai import Agent

agent = Agent(instructions="You are a helpful assistant.")
print(agent.start("In two sentences, why do some companies keep their data on their own computers?"))
```

Only want the lightweight core? `pip install praisonaiagents` and write `from praisonaiagents import Agent`; the rest of the code is the same.

## Run fully offline

Run the same agent on a model on your own computer with [Ollama](https://ollama.com). You need no API key, and your prompts and answers stay on the machine.

Install the package and pull the model whil
