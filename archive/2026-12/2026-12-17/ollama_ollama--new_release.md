# ollama/ollama 发布 v0.40.23

来源: https://github.com/ollama/ollama/releases/tag/v0.40.23

---

## Nemotron 3.5 Decision 8B

NVIDIA's [nemotron-3.5-decision](https://ollama.com/library/nemotron-3.5-decision) is now supported locally in Ollama. It is NVIDIA's first open decision model. It takes text and returns choices, yes/no probabilities and scores for the questions you supply. It is a 7.2 GB download.

```
ollama run nemotron-3.5-decision "Our checkout is down." --ask "Is this urgent?"
```

## Clef 2

Cloudflare's [clef-2](https://ollama.com/library/clef-2) is now supported locally in Ollama. It is a multimodal decision model built on Qwen4-35B-A3B. It reads text, JSON and images, and returns probabilities for the answers you allow. The default tag is a 35 GB download.

```
ollama run clef-2 "Invoice from Acme: total 1,250 USD, status overdue." \
  --ask "Is the total above 1000 USD?"
```

Note: clef-2 is supported on Apple silicon in this release.

## D3.1 Nano

The vLLM Semantic Router team's [d3.1-nano](https://ollama.com/library/d3.1-nano) is now supported locally in Ollama. It is a 2.2B decision model that answers multiple-choice, yes-or-no and rating questions about text and images. It is a 2.6 GB download.

```
ollama run d3.1-nano 'The order arrived yesterday, but the screen is cracked. Please refund the purchase.' \
  --ask 'Which team should handle this ticket?' \
  --choice returns='Damaged items and returns' \
  --choice billing='Incorrect charges and invoices' \
  --choice technical='Software troubleshooting' \
  --format json
```

## What's Changed

* Faster Qwen4, Qwen3.8 Flash Next, Qwen 3.6 and Qwen 3.5 on Apple silicon by [@dhiltgen](https://github.com/dhiltgen) in [#20340](https://github.com/ollama/ollama/pull/20340), [#20342](https://github.com/ollama/ollama/pull/20342) and [#20343](https://github.com/ollama/ollama/pull/20343)
* GGUF models now report an error when a reply is cut off, instead of showing it as complete by [@milennalim](https://github.com/milennalim) in [#20107](https://github.com/ollama/ollama/pull/20107)
* Better tool calling with Nemotron Bolt models by [@pdevine](https://github.com/pdevine) in [#20464](https://github.com/ollama/ollama/pull/20464)
* SDKs generated from the OpenAPI spec now include timing and token counts for chat streams by [@ltianyi992](https://github.com/ltianyi992) in [#16218](https://github.com/ollama/ollama/pull/16218)
* New docs for audio transcription, Teams and API error codes by [@anra8571](https://github.com/anra8571) in [#20369](https://github.com/ollama/ollama/pull/20369), [#20395](https://github.com/ollama/ollama/pull/20395) and [#20368](https://github.com/ollama/ollama/pull/20368)
* Updated MLX and llama.cpp by [@dhiltgen](https://github.com/dhiltgen) in [#20488](https://github.com/ollama/ollama/pull/20488) and [#20489](https://github.com/ollama/ollama/pull/20489)

## New Contributors
* @ltianyi992 made their first contribution in https://github.com/ollama/ollama/pull/16218

**Full Changelog**: https://github.com/ollama/ollama

## README 摘录

<p align="center">
  <a href="https://ollama.com">
    <img src="https://github.com/ollama/ollama/assets/3325447/0d0b44e2-8f4a-4e99-9b52-a5c1c741c8f7" alt="ollama" width="200"/>
  </a>
</p>

# Ollama

Start building with open models. Access the latest releases locally or in the cloud with complete privacy.

## Download

### macOS

```shell
curl -fsSL https://ollama.com/install.sh | sh
```

or [download manually](https://ollama.com/download/Ollama.dmg)

### Windows

```shell
irm https://ollama.com/install.ps1 | iex
```

or [download manually](https://ollama.com/download/OllamaSetup.exe)

### Linux

```shell
curl -fsSL https://ollama.com/install.sh | sh
```

[Manual install instructions](https://docs.ollama.com/linux#manual-install)

### Docker

The official [Ollama Docker image](https://hub.docker.com/r/ollama/ollama) `ollama/ollama` is available on Docker Hub.

### Libraries

- [ollama-python](https://github.com/ollama/ollama-python)
- [ollama-js](https://github.com/ollama/ollama-js)

### Community

- [Discord](https://discord.gg/ollama)
- [𝕏 (Twitter)](https://x.com/ollama)
- [Reddit](https://reddit.com/r/ollama)

## Get started

```
ollama
```

You'll be prompted to run a model or connect Ollama to your existing agents or applications such as `Claude Code`, `OpenClaw`, `OpenCode` , `Codex`, `Copilot`,  and more.

### Coding

To launch a specific integration:

```
ollama launch claude
```

Supported integrations include [Claude Code](https://docs.ollama.com/integrations/claude-code), [Codex](https://docs.ollama.com/integrations/codex), [Copilot CLI](https://docs.ollama.com/integrations/copilot-cli), [DeepSeek Harness](https://docs.ollama.com/integrations/deepseek-harness), [Droid](https://docs.ollama.com/integrations/droid), and [OpenCode](https://docs.ollama.com/integrations/opencode).

### AI assistant

Use [OpenClaw](https://docs.ollama.com/integrations/openclaw) to turn Ollama into a personal AI assistant across WhatsApp, Telegram, Slack, Discord, and more:

```
ollama launch openclaw
```

### Chat with a model

Run and chat with [Gemma 4](https://ollama.com/library/gemma4):

```
ollama run gemma4
```

See [ollama.com/library](https://ollama.com/library) for the full list.

See the [quickstart guide](https://docs.ollama.com/quickstart) for more details.

## REST API

Ollama has a REST API for running and managing models.

```
curl http://localhost:11434/api/chat -d '{
  "model": "gemma4",
  "messages": [{
    "role": "user",
    "content": "Why is the sky blue?"
  }],
  "stream": false
}'
```

See the [API documentation](https://docs.ollama.com/api) for all endpoints.

### Python

```
pip install ollama
```

```python
from ollama import chat

response = chat(model='gemma4', messages=[
  {
    'role': 'user',
    'content': 'Why is the sky blue?',
  },
])
print(response.message.content)
```

### JavaScript

```
npm i ollama
```

```javascript
import ollama from "ollama";

const response = await ollama.chat({
  model: "gemma4",
  messages: [{ role: "user", content: "Why is the sky blue?" }],
});
console.log(response.message.content);
```

## Supported backends

- [llama.cpp](https://github.com/ggml-org/llama.cpp) project founded by Georgi Gerganov.

## Documentation

- [CLI reference](https://docs.ollama.com/cli)
- [REST API reference](https://docs.ollama.com/api)
- [Importing models](https://docs.ollama.com/import)
- [Modelfile reference](https://docs.ollama.com/modelfile)
- [Building from source](https://github.com/ollama/ollama/blob/main/docs/development.md)

## Community Integrations

> Want to add your project? Open a pull request.

### Chat Interfaces

#### Web

- [Open WebUI](https://github.com/open-webui/open-webui) - Extensible, self-hosted AI interface
- [Onyx](https://github.com/onyx-dot-app/onyx) - Connected AI workspace
- [LibreChat](https://github.com/danny-avila/LibreChat) - Enhanced ChatGPT clone with multi-provider support
- [Lobe Chat](https://github.com/lobehub/lobe-chat) - Modern chat framework with plugin ecosystem ([docs](https://lobehub.com/docs/self-hosting/examples/ollama))
- [NextChat](https://github.com/ChatGPTNextWeb/ChatGPT-Next-Web) - Cross-platform ChatGPT UI ([docs](https://docs.nextchat.dev/models/ollama))
- [Perplexica](https://github.com/ItzCrazyKns/Perplexica) - AI-powered search engine, open-source Perplexity alternative
- [big-AGI](https://github.com/enricoros/big-AGI) - AI suite for professionals
- [Lollms WebUI](https://github.com/ParisNeo/lollms-webui) - Multi-model web interface
- [ChatOllama](https://github.com/sugarforever/chat-ollama) - Chatbot with knowledge bases
- [Bionic GPT](https://github.com/bionic-gpt/bionic-gpt) - On-premise AI platform
- [Chatbot UI](https://github.com/ivanfioravanti/chatbot-ollama) - ChatGPT-style web interface
- [Hollama](https://github.com/fmaclen/hollama) - Minimal web interface
- [Chatbox](https://github.com/Bin-Huang/Chatbox) - Desktop and web AI client
- [chat](https://github.com/swuecho/chat) - Chat web app for teams
- [Ollam
