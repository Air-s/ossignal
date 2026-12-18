# 51bodila/101-percent-of-astra-6.3

来源: https://github.com/51bodila/101-percent-of-astra-6.3

---

unlock 101% of GPT-6.3 Astra, set up the way OpenAI's engineers recommend. full AGENTS.md, one install

## README 摘录

<div align="center">

<img alt="101% of Astra 6.3. Sixteen Codex skills set it up the way OpenAI's docs and engineers recommend." src="assets/banner.png" width="100%">

<br/>

[![Tests](https://img.shields.io/github/actions/workflow/status/51bodila/101-percent-of-astra-6.3/test.yml?branch=main&style=flat-square&label=tests&logo=github)](https://github.com/51bodila/101-percent-of-astra-6.3/actions/workflows/test.yml)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-16-0969DA?style=flat-square)](#-the-16-skills)
[![Codex](https://img.shields.io/badge/Codex-0.134%2B-1F1E1D?style=flat-square)](#-install)
[![Tested](https://img.shields.io/badge/tested_on-Windows%2C_Linux%2C_macOS_15-1f883d?style=flat-square)](#-check-the-repo)
[![Quotes checked](https://img.shields.io/badge/quotes_checked-2026--12--18-1f883d?style=flat-square)](SOURCES.md)
[![Stars](https://img.shields.io/github/stars/51bodila/101-percent-of-astra-6.3?style=flat-square&logo=github&color=0969DA)](https://github.com/51bodila/101-percent-of-astra-6.3/stargazers)
[![License](https://img.shields.io/badge/license-MIT-1F1E1D?style=flat-square)](LICENSE)

[![Install in 1 paste](https://img.shields.io/badge/Install-in_1_paste-0969DA?style=for-the-badge&logo=github&logoColor=white)](#-install)
[![Follow @0xCodila](https://img.shields.io/badge/Follow-@0xCodila-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=0xCodila)

**[🚀&nbsp;Install](#-install)** &nbsp;·&nbsp;
**[🧭&nbsp;Pick a skill](#-pick-a-skill)** &nbsp;·&nbsp;
**[🧰&nbsp;The 16 skills](#-the-16-skills)** &nbsp;·&nbsp;
**[📜&nbsp;Rules](#-the-agentsmd-rules)** &nbsp;·&nbsp;
**[🔍&nbsp;Sources](SOURCES.md)** &nbsp;·&nbsp;
**[🧹&nbsp;Uninstall](#-uninstall)**

<sub>⭐ If this saves you tokens, star the repo so others can find it, and follow <a href="https://x.com/0xCodila">@0xCodila</a> for more Codex setups.</sub>

</div>

---

## ⚡ What is this?

GPT-6.3 Astra, set up the way OpenAI's own docs and engineers recommend: **16 Agent Skills, one block of AGENTS.md rules and one Codex profile**, in one install.

- 🧰 **16 skills Codex opens on its own.** A table in AGENTS.md tells it which skill fits which task, and you can still call one by name. Trim old prompts, brief a task, plan a big build, run a long task in Persistent mode, push one number overnight, pick the effort, check the result, stop repeat mistakes, keep a project wiki, split work across agents, build a UI, check motion, refactor safely, review with your own rules, test your rules and skills, and find security holes.
- 📜 **19 short hard rules for AGENTS.md**, added as one marked block. Your own lines stay.
- 🧩 **A Codex profile**: `codex -p astra` runs `gpt-6.3-astra` at medium effort. Your `config.toml` is never touched.
- 🔍 **Every rule has a source** in [SOURCES.md](SOURCES.md), with a link. The few rules that are our own are marked OURS there.
- 🧪 **Tested** on Ubuntu and Windows on every push, and on macOS 15 (Intel) by hand. Running the installer twice changes nothing, and the uninstaller removes what it added.

> [!TIP]
> **Fastest way in:** paste the prompt from [Install](#-install) into Codex. It reads the installer before it runs it, then shows you what changed.

[![Ask ChatGPT which skill you need](https://img.shields.io/badge/Ask_ChatGPT:_which_skill_do_I_need%3F-0969DA?style=for-the-badge&logo=openai&logoColor=white)](https://chatgpt.com/?q=Read%20github.com%2F51bodila%2F101-percent-of-astra-6.3%20and%20help%20me%20pick%20which%20of%20its%2016%20Codex%20skills%20to%20use%20with%20GPT-6.3%20Astra.%20Ask%20me%202%20short%20questions%2C%20one%20at%20a%20time%20%28what%20I%20am%20working%20on%2C%20and%20what%20goes%20wrong%20now%29%2C%20then%20name%20the%20skill%20and%20the%20exact%20%24%20command%20to%20type%20in%20Codex.)

---

## 🧭 Pick a skill

| You want to… | Type this in Codex |
| --- | --- |
| Clean up an AGENTS.md or prompts written for older models | `$astra-tune-instructions` |
| Turn a rough request into a clear brief before a real task | `$astra-task-brief fix the failing login test` |
| Build something new or big without a mess | `$astra-spec-first` |
| Run a long, hard task that checks its own progress | `$astra-persistent-mode` |
| Leave Codex working overnight to push one number: speed, size or a score | `$astra-overnight` |
| Pick the model, effort and speed, or find out why a task cost so much | `$astra-pick-effort` |
| Make sure "done" really means done | `$astra-verify-done` |
| Stop Codex from making the same mistake twice | `$astra-retro` |
| Make each new chat start with what the last one learned | `$astra-wiki` |
| Split a big task across several agents without a mess | `$astra-subagents` |
| Build or fix a UI that matches a design | `$astra-ui` |
| Make an animation or a video and check it frame by frame | `$astra-motion` |
| Refactor or migrate code without breaking it | `$astra-refactor` |
| Review a PR with your project's own rules | `$astra-code-review` |
