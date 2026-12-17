# xsser/agx

来源: https://github.com/xsser/agx

---

2x your Antigravity & Gemini quota — Bridge Gemini Web Agent (4 Carbon Deep Think) into Antigravity Subagents, Tailscale HTTPS MCP, Vertex AI SDK & Terminal TUI.

## README 摘录

<div align="center">
  <img src="assets/logo.svg" width="84" height="84" alt="agx logo" />
  <br/>
  <strong>agx</strong> · <strong>2× Your Antigravity &amp; Gemini Quota</strong>
  <p>Bridge your independent Gemini Web Agent pool (<code>4 Carbon · Deep Think</code>) into IDE/CLI <code>/model</code> selectors (OpenAI / Anthropic / Vertex), Antigravity Subagents, Tailscale HTTPS MCP &amp; Terminal TUI.</p>
  <p>
    <a href="README.md"><strong>English</strong></a> ·
    <a href="docs/README.zh-CN.md">简体中文</a> ·
    <a href="docs/README.zh-TW.md">繁體中文</a> ·
    <a href="docs/README.ja.md">日本語</a> ·
    <a href="docs/README.ko.md">한국어</a> ·
    <a href="docs/README.es.md">Español</a> ·
    <a href="docs/README.fr.md">Français</a> ·
    <a href="docs/README.de.md">Deutsch</a>
  </p>
</div>

---

> [!TIP]
> **1-Click AI Setup** — Copy and paste this prompt into **Antigravity, Claude Code, Cursor, or Codex** to install, login, mount the MCP server, and set up Tailscale HTTPS automatically:

```text
Install and configure agx on my machine so I can 2x my Antigravity / Gemini quota. Pause only if macOS Keychain prompts for permission, if I need to paste a fallback browser cURL, or click a Tailscale link:

1. Run `./install.sh` in the agx repo and verify `agx --help`.
2. Run `agx login` — on macOS/Linux it automatically scans local Chromium browsers (Chrome / Arc / Brave / Edge / BrowserOS) for `.google.com` sessions; on Windows run `agx login --cdp-login` once for headless CDP auto-renewal (add extra Google accounts anytime via `agx account add` for mixed-tier routing & 429 auto-failover).
3. Run `agx mcp-agent install` to install the `agx-relay` plugin (generates `/gemini-web*` dropdown model items tailored to my account's live models + `flash_lite` Subagent quota-saving forwarder) and register `"agx": {"command": "agx", "args": ["mcp-serve"]}` into `~/.gemini/config/mcp_config.json` safely.
4. If I also need remote HTTPS MCP access via Tailscale: run `agx mcp-http start --daemon --idle-timeout 60`, run `agx mcp-http funnel on` (show me any Tailscale auth URL if prompted), mint a test token with `agx mcp-http token --ttl 30m`, and print the URL + `tailscale funnel off` teardown command.
```

---

<img src="assets/gemini.svg" width="16" height="16" align="absmiddle" /> **How It Doubles (2×) Your Quota**

Your Google account has **two separate quota pools**: your IDE/CLI quota (Antigravity / API) and your **Gemini Web Agent sandbox (`gemini.google.com/agent`)**. `agx` turns the Web Agent pool into a local & remote MCP server (`4 Carbon`, `effort=high`) so Antigravity can offload heavy architecture, deep research, and code audits to lightweight subagents without burning your primary quota.

<img src="assets/mcp.svg" width="16" height="16" align="absmiddle" /> **Dropdown Model Selection + `flash_lite` Subagent Relay in Antigravity &amp; Claude Code**

1. **1-Command Subagent Selector (`agx mcp-agent install`)** — Generates `/` dropdown entries directly from the real models on your Google account (Ultra / Pro / Free) and offloads all MCP polling into a tiny ~2K `flash_lite` / `haiku` Subagent so your primary model quota is never burned on polling loops:

```bash
agx mcp-agent install                            # Generates `/gemini-web*` dropdown items + `gemini-web*` flash_lite Subagents
agx config                                       # Optional: configure proxy, multi-account authuser, browser/profile, or tier mapping
```

Type `/gemini-web` in any chat input box and pick directly from the dropdown menu (continuous remote `c_xxx` context is preserved across model switches):
- `/gemini-web` — Interactive single-select popup listing your account's Gemini Web models &amp; Off switch
- `/gemini-web-carbon` / `/gemini-web-neon` / `/gemini-web-hydrogen` — 1-click dropdown items dynamically tailored to your account's live models (`flash_lite` Subagent relay)
- `/gemini-web-off` — Exit Subagent forwarding and return to the host model

2. **Or Mount Raw MCP + Delegate via Subagent** (`~/.gemini/config/mcp_config.json`):

```json
{
  "mcpServers": {
    "agx": { "command": "agx", "args": ["mcp-serve"] }
  }
}
```

3. **Subagent Offload Rule** — Paste into Antigravity chat (or save to `.agents/rules/agx-offload.md`):

```markdown
For deep architecture analysis, second-opinion code reviews, or long research tasks:
1. Define a subagent with `define_subagent(Name="carbon-web", EnableMCPTools=True, ...)`.
2. Invoke it with `invoke_subagent(TypeName="carbon-web", Model="flash", ...)` to dispatch the task asynchronously via `agx_task_start` and poll `agx_task_status` (if status is `needs_approval`, ask the user before calling `agx_task_reply(user_confirmed=True)`).
```

<img src="assets/tailscale.svg" width="16" height="16" align="absmiddle" /> **Public HTTPS MCP via Tailscale Funnel (4 Commands)**

```bash
./install.sh && agx login                       # Auto-connects local browser + adapts to your account's best model tier!
agx mcp
