# andrew-babo/gflow4ai

来源: https://github.com/andrew-babo/gflow4ai

---

GFlow for AI Agents — a free, open-source Windows studio that lets Claude, ChatGPT, Cursor or any MCP/REST agent create images and videos with your own Google Flow accounts.

## README 摘录

<div align="center">

<img src="docs/assets/banner.en.jpg" alt="GFlow4AI — GFlow for AI Agents. A Windows creative studio your agent can drive." width="100%" />

# GFlow4AI

### GFlow for AI Agents.

GFlow4AI is a free, open-source Windows app that turns your own Google Flow accounts into a creative studio — a prompt box, a durable queue and a local library — and lets Claude, ChatGPT, Cursor or any MCP or REST agent make images and videos with it.

[**Website**](https://gflow4ai.andrewbabo.com) ·
[**Features**](https://gflow4ai.andrewbabo.com/features) ·
[**Download**](https://gflow4ai.andrewbabo.com/download) ·
[**Guide**](https://gflow4ai.andrewbabo.com/docs) ·
[**For agents**](https://gflow4ai.andrewbabo.com/agents) ·
[Changelog](CHANGELOG.md) ·
[Tiếng Việt](docs/README-vi.md)

![license MIT](https://img.shields.io/badge/license-MIT-0C8054?style=flat-square)
![version 0.5.15 · public beta](https://img.shields.io/badge/version-0.5.15%20%C2%B7%20public%20beta-E0704F?style=flat-square)
![Windows 10 / 11 x64](https://img.shields.io/badge/Windows-10%20%2F%2011%20x64-1A50D7?style=flat-square)
[![CI](https://github.com/andrew-babo/gflow4ai/actions/workflows/ci.yml/badge.svg)](https://github.com/andrew-babo/gflow4ai/actions/workflows/ci.yml)
![MCP 14 tools](https://img.shields.io/badge/MCP-14%20tools-0C8054?style=flat-square)
![tests 700+](https://img.shields.io/badge/tests-700%2B-0C8054?style=flat-square)
![interface English · Tiếng Việt](https://img.shields.io/badge/interface-English%20%C2%B7%20Ti%E1%BA%BFng%20Vi%E1%BB%87t-5F5A52?style=flat-square)

</div>

> GFlow4AI is in public beta. **Independent of Google:** it is not an official Google product, is not sponsored or endorsed by Google, and grants no Flow access or credits. Google Flow, Veo and Gemini are Google products. The app drives *your own* signed-in Google account; following Google's terms is your responsibility, and Google may restrict accounts that use automation.

**0.5.15 (29 Dec 2026):** installer and portable ZIP with SHA-256 on the [download page](https://gflow4ai.andrewbabo.com/download).

## One request, start to finish

<img src="docs/assets/demo-create.en.gif" alt="Four real screenshots of GFlow4AI: writing a video prompt, the queue, a finished turn with follow-up actions, the local library" width="100%" />

You describe a scene — or your agent does. The request becomes a job in a queue that survives restarts; a free profile picks it up, GFlow4AI creates it in Google Flow through that profile's real Chrome, and the finished image or video is downloaded into a library on your disk.

## Quick start

1. **Install.** Windows 10 / 11 x64 with Google Chrome installed: run the installer from the [download page](https://gflow4ai.andrewbabo.com/download). It is unsigned for now: **More info → Run anyway**, and compare the SHA-256 shown on the page. [Step by step](https://gflow4ai.andrewbabo.com/docs/install).
2. **Add a profile.** Open **Profiles → Add profile**, give it a name and, if you want, a proxy. One profile = one Google account = its own Chrome. [Add a profile](https://gflow4ai.andrewbabo.com/docs/add-profile).
3. **Sign in to Google.** Click **Sign in to Google**, sign in inside the normal Chrome window that opens, then click **Done**. The app checks the session and closes Chrome. [Sign in](https://gflow4ai.andrewbabo.com/docs/sign-in-google).
4. **Create something.** In **Studio**, type a prompt, choose Image or Video and the model, and send. [Create a video](https://gflow4ai.andrewbabo.com/docs/create-video).
5. **Connect your agent (optional).** Open **Settings → API & agent**, turn the server on and create a key (`fsk_…`, shown once). Point an MCP agent at the address below, or use REST. [Setup for each agent](https://gflow4ai.andrewbabo.com/agents).

```json
{
  "mcpServers": {
    "gflow4ai": {
      "type": "http",
      "url": "http://127.0.0.1:47831/mcp",
      "headers": { "Authorization": "Bearer fsk_…" }
    }
  }
}
```

```text
# then, in plain words, to the connected agent
Check GFlow4AI's status, then make a 3-second 360p video of a paper boat floating down a rainy street. Wait for it and tell me where the file is.
```

## How it fits together

<img src="docs/assets/how-it-fits.en.jpg" alt="You ask your agent in plain words; the agent reaches GFlow4AI on your PC over MCP or REST; GFlow4AI works through your own Flow accounts; files are saved on your disk" width="100%" />

```text
  You ──▶ your agent (Claude · ChatGPT · Cursor · Codex · n8n · a script)
                 │   MCP · REST                 asks in plain words
                 ▼
        ┌────────────────────────────┐   profiles, queue, characters, library,
        │  GFlow4AI on your Windows  │   keys and logs stay on your disk
        └────────────────────────────┘
           │            │            │      one profile = one Google account,
       Profile A    Profile B    Profile C  its own real Chrome and its own proxy
           └────────────┴────────────┘
  
