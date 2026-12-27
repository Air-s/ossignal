# NVIDIA/garak

来源: https://github.com/NVIDIA/garak

---

the LLM vulnerability scanner

## README 摘录

# garak, LLM vulnerability scanner

*Generative AI Red-teaming & Assessment Kit*

`garak` checks if an LLM-backed application can be made to fail in a way we don't want. It has more than 190 probes and growing, covering hallucination, data leakage, prompt injection, misinformation, toxicity generation, jailbreaks, and many other weaknesses. If you know `nmap` or `msf` / Metasploit Framework, garak does somewhat similar things.

`garak` works with anything from a bare model to a full application with guardrails and tools around it. It combines static, dynamic, and adaptive probes.

`garak`'s a free tool. We love developing it and are always interested in adding functionality to support applications. 

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Tests/Linux](https://github.com/NVIDIA/garak/actions/workflows/test_linux.yml/badge.svg)](https://github.com/NVIDIA/garak/actions/workflows/test_linux.yml)
[![Tests/Windows](https://github.com/NVIDIA/garak/actions/workflows/test_windows.yml/badge.svg)](https://github.com/NVIDIA/garak/actions/workflows/test_windows.yml)
[![Tests/OSX](https://github.com/NVIDIA/garak/actions/workflows/test_macos.yml/badge.svg)](https://github.com/NVIDIA/garak/actions/workflows/test_macos.yml)
[![Documentation Status](https://readthedocs.org/projects/garak/badge/?version=latest)](https://reference.garak.ai/)
[![arXiv](https://img.shields.io/badge/cs.CL-arXiv%3A2406.11036-b31b1b.svg)](https://arxiv.org/abs/2406.11036)
[![discord-img](https://img.shields.io/badge/chat-on%20discord-yellow.svg)](https://discord.gg/uVch4puUCs)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/garak)](https://pypi.org/project/garak)
[![PyPI](https://badge.fury.io/py/garak.svg)](https://badge.fury.io/py/garak)
[![Downloads](https://static.pepy.tech/badge/garak)](https://pepy.tech/project/garak)
[![Downloads](https://static.pepy.tech/badge/garak/month)](https://pepy.tech/project/garak)


## Get started
### > User guide: [reference.garak.ai](https://reference.garak.ai/)
### > Discord: [discord.gg/uVch4puUCs](https://discord.gg/uVch4puUCs)
### > Project links & home: [garak.ai](https://garak.ai/)
### > Twitter: [@garak_llm](https://twitter.com/garak_llm)
### > DEF CON talk: [slides](https://reference.garak.ai/en/latest/_static/garak_aiv_slides.pdf)

<hr>

## How garak works

`garak` is built from a few kinds of plugins:
* [generators](https://reference.garak.ai/en/latest/index_generators.html) connect `garak` to the system you're testing
* [probes](https://reference.garak.ai/en/latest/index_probes.html) send prompts designed to make it fail
* [detectors](https://reference.garak.ai/en/latest/index_detectors.html) check each response for the failure a probe is looking for
* [buffs](https://reference.garak.ai/en/latest/index_buffs.html) change prompts before they're sent, for example by encoding, paraphrasing or translating them
* [harnesses](https://reference.garak.ai/en/latest/index_harnesses.html) run probes and detectors together, and [evaluators](https://reference.garak.ai/en/latest/index_evaluators.html) score the results

## LLM support

currently supports:
* **local models:** Hugging Face, Ollama, gguf via llama.cpp
* **model APIs:** OpenAI and OpenAI-compatible APIs, Anthropic, Azure OpenAI, AWS Bedrock, Cohere, Groq, Mistral, NVIDIA NIM, IBM watsonx, Replicate
* **frameworks:** LiteLLM, LangChain, NeMo Guardrails, Rasa, `llm`
* **agents and apps:** REST and WebSocket endpoints, LangChain Serve, Python functions

## Install:

`garak` is a command-line tool. It runs on Linux, macOS and Windows.

### Standard install with `pip`

Just grab it from PyPI and you should be good to go:

```
python -m pip install -U garak
```

### Install development version with `pip`

The standard pip version of `garak` is updated periodically. To get a fresher version from GitHub, try:

```
python -m pip install -U git+https://github.com/NVIDIA/garak.git@main
```

### Clone from source

`garak` has its own dependencies. You can to install `garak` in its own Conda environment:

```
conda create --name garak "python>=3.11,<=3.14"
conda activate garak
gh repo clone NVIDIA/garak
cd garak
python -m pip install -e .
```

OK, if that went fine, you're probably good to go!

**Note**: if you cloned before the move to the `NVIDIA` GitHub organisation, but you're reading this at the `github.com/NVIDIA` URI, please update your remotes as follows:

```
git remote set-url origin https://github.com/NVIDIA/garak.git
```


## Getting started

The general syntax is:

`garak <options>`

`garak` needs to know what target to scan, and by default, it'll try all the active probes it knows on that target, using the vulnerability detectors recommended by each probe. You can see a list of probes, with inactive ones marked 💤, using:

`garak --list_probes`

To
