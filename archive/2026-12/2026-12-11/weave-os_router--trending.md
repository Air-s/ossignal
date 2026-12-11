# weave-os/router

来源: https://github.com/weave-os/router

---

Model router for agentic systems. Routes every prompt to the right model in <50ms. Cut costs 40-70% with just an endpoint change.

## README 摘录

<div align="center">
<img width="7559" height="1200" alt="Weave Router" src="docs/router-banner.png" />

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Managed deployment](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Frouter.weaveos.com%2Fv1%2Fversion&query=%24.display&label=managed%20deployment&color=EC6341&cacheSeconds=1800)](https://github.com/weave-os/router/deployments)

![Built with Weave Router](docs/badges/router-badge-dark.svg)
</div>

# Weave Router

Weave Router is a proxy that selects a model for each API request. It works with
Anthropic, OpenAI, and Gemini APIs, so you can use it with coding tools or your
own application. You can use the hosted router or run it yourself with your own
provider keys. For the best experience, use the managed router hosted by Weave.

> [!TIP]
> Want to use the router to get the most out of open source models for $10/month? Try [Weave Max](https://weavemax.com), first month free!

The router uses an HMM classifier policy to choose from enabled models.
It supports streaming, tool calls, and vision.

## Get started

For the hosted router, run the installer and follow the setup prompts:

```bash
npx @weave-os/router
```

You'll need Node 18 or later. The hosted setup page can help you get a router
key; you can also create one in the [Weave dashboard](https://app.weaveos.com/)
under Settings → API keys. To choose a tool directly, use one of these commands:

```bash
npx @weave-os/router --claude
npx @weave-os/router --codex
npx @weave-os/router --copilot
npx @weave-os/router --opencode
npx @weave-os/router --pi
```

The installer configures your selected tool to use Weave. For Copilot, it adds
Weave Router to the model picker; you can also start it with
`copilot --model weave/auto`.

For example, to switch Codex back to its previous provider, run
`npx @weave-os/router off --codex`. Use `on --codex` to switch back to Weave,
or `--uninstall --codex` to remove the configuration. See the [installation guide](install/README.md) for
what changes for each tool, project-level setup, and all available options.

For client-specific setup, connection checks, switching back, and uninstall, see the
[Router quickstart](https://weaveos.com/router/quickstart), [Claude Code guide](https://weaveos.com/router/claude-code),
and [Codex CLI guide](https://weaveos.com/router/codex).

### FreeHand (bring your own harness)

Set `WEAVE_ROUTER_API_KEY` to a Weave Router routing key (`rk_…`) and use
FreeHand's OpenAI Responses provider. No separate FreeHand login is required.

```bash
freehand --provider openai-responses \
  --api-base https://router.weaveos.com/v1 \
  --api-key-env WEAVE_ROUTER_API_KEY \
  --model weave-auto
```

For self-hosted setups, use your router's URL ending in `/v1`. FreeHand can
run shell commands without confirmation; use a sandbox with no unrelated
credentials for untrusted workspaces or prompts.

## Run it yourself

You'll need Docker, Go 1.26 or later, a provider API key, and a local checkout.
For example, with an OpenRouter key:

```bash
git clone https://github.com/weave-os/router.git
cd router
echo 'OPENROUTER_API_KEY=sk-or-v1-...' >> .env.local
echo 'ROUTER_ADMIN_PASSWORD=replace-with-a-strong-password' >> .env.local
make full-setup
```

This starts the router and Postgres, creates a router key, and offers to set up
Claude Code. The router listens at <http://localhost:8080> and the dashboard is
at <http://localhost:8080/ui/>. The router key (`rk_...`) is printed during
setup; use it to authenticate clients. Your provider key is separate and stays in
`.env.local`. Without an admin password, inference still works but dashboard
administration is disabled.

To connect another supported tool to the local router, add `--local` to its
installer command, for example:

```bash
npx @weave-os/router --codex --local
```

Cursor routes its Agent and Ask chats through the router. Cursor calls the base
URL from its own servers, not from your machine, so a `localhost` router is
unreachable: use the hosted router or a publicly reachable self-hosted URL. In
Cursor, open Settings → Models, turn on *OpenAI API Key* with your `rk_...`
router key, set *Override OpenAI Base URL* to `<base-url>/v1`, and add a custom
model named `Weave Auto` (the router also accepts `weave-auto` and rejects other
`weave-` names). Tab
completion and Apply stay on Cursor's own models, and BYOK needs a paid Cursor
seat.

The self-hosted router sends prompts to your configured provider. It also
supports OpenTelemetry for tracing. For configuration, deployment details, and
other provider options, see the [configuration reference](docs/CONFIGURATION.md).

### Self-hosted HMM

The optional self-hosted HMM is a barebones, frozen version of the policy. It
doesn't include the managed service's training, online learning, or registry.
For the best experience, use the [Weave-managed router](#get-started). The
self-hosted stack defaults to it (`hmm_embedding
