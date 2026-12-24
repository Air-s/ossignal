# thom-heinrich/piratecontextprotocol

来源: https://github.com/thom-heinrich/piratecontextprotocol

---

A link is all you need to connect your LLM to anything you control. That's the premise behind PCP (Pirate Context Protocol). No plugin, SDK, or vendor approval. PCP writes over GET (we know it's evil) because opening a link is the one thing almost every AI agent can do. Created by Thom Heinrich.

## README 摘录

[![Pirate Context Protocol — As long as the internet works, PCP works. (Somehow.)](assets/PCP-README-Banner.png)](https://pcp.cx/)

<h1 align="center">All you need is a link to connect any internet-enabled LLM to anything you control.</h1>

<p align="center">
  <a href="https://pcp.cx/"><img src="assets/website.svg" alt="Visit pcp.cx"></a>
  <a href="https://pcp.cx/try"><img src="assets/quickstart.svg" alt="Run a PCP server"></a>
  <a href="https://pcp.cx/try/spec.html"><img src="assets/specification.svg" alt="Read the specification"></a>
  <a href="#contributing"><img src="assets/contribute.svg" alt="Contribute"></a>
</p>

**Pirate Context Protocol (PCP)** is an open protocol that lets AI agents use applications through ordinary HTTPS links. You decide what each link lets an agent read or change. The first page shows the available data and actions.

The agent needs a browser or web tool that can open the link. Its permissions determine which follow-up requests it can make.

## Quickstart

[Start a free 60-minute workspace](https://pcp.cx/#demo) without registration. Start empty or choose **Try with sample data**. Pick a permission level, copy the prompt into your chat and watch for a link open or a saved reply. Use test data only. You can delete the workspace early to stop both links. [Verify that an agent's first write actually happened](experiments/temporary-workspaces/README.md#verify-an-agents-first-write).

To keep workspaces on your own machine, give a coding agent with terminal access this prompt.

```text
Open https://pcp.cx/try and set up a PCP server on localhost.
Verify that it works and show me how to access it.
```

[Installation guide](https://pcp.cx/try#install) · [Docker](docs/deployment/docker.md) · [Server source](https://pcp.cx/try/pcp_server-0.5.10.tar.gz) · [Temporary workspace source](https://pcp.cx/try/pcp-temporary-workspace.zip)

<details>
<summary>Run the dashboard and MCP editor from this checkout (Python 3.11+)</summary>

From the repository root on Linux, macOS or WSL, run

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
pcp cockpit
```

Open `http://127.0.0.1:8766/`. Create a workspace if you need one. To run the standalone agent listener, use `pcp serve --host 127.0.0.1` on port 8765. See the [owner guide](docs/deployment/owner.md) for remote access.

</details>

### Your server. Your rules.

Run `pcp cockpit` to manage applications, create agent links and control access from one [dashboard](docs/deployment/owner.md).

[![PCP server dashboard in dark mode showing sample activity, connectivity and applications](assets/PCP-Dashboard.png)](docs/deployment/owner.md)

### Connect an MCP server

Choose **Applications → PCP → MCP**, run a trusted read once and select fields or whole columns such as `items[*].title`. **Save mapping** lets you repeat the read later. Each link keeps its original snapshot. [Try the offline examples](docs/applications/mcp.md) · [Backlog field test](docs/field-studies/mcp-backlog-2026-12-22.md)

### Share files from your device

[Open PCP Link](https://pcp.cx/share) or choose **Applications → Share files** in the dashboard. Review the selected text and copy a read-only link for your agent. Keep the tab open. The relay sees the files on request and the link expires within ten minutes. [How sharing works](docs/applications/sharing.md).

### Connect your own API

Choose **Applications → PCP → Anything** and select fields from a read-only JSON endpoint. The adapter fetches the source again on each read. [Connect your first endpoint](docs/applications/anything.md).

## How PCP works

<p align="center">
<a href="assets/PCP-Architecture.svg">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/PCP-Architecture-mobile.svg" />
    <img src="assets/PCP-Architecture.svg" width="100%" alt="An owner shares a scoped URL. The agent sends a GET request to the PCP server, which checks permissions, calls the application and returns the result with available actions. The dashed path shows the proposed MCP relay.">
  </picture>
</a>
</p>

The owner decides what a link permits and can revoke it at any time. The agent opens the link, reads the current state and follows a `NEXT` action or uses `HELP` to build a request. The server checks the grant on every call.

**Share links carefully.** Anyone with the URL can use its permissions. PCP uses GET for writes, which conflicts with [HTTP’s safe-method semantics](https://httpwg.org/specs/rfc9110.html#safe.methods). A prefetch can trigger the first write even when replay protection prevents a duplicate.

## PCP vs MCP

**PCP** is for application owners who want to share access with a web-enabled agent. **Model Context Protocol (MCP)** is for developers who want to integrate tools and data sources into an AI application. Both can read and change data. They can also work together.

| Area | PCP | MCP |
| --- | --- | --- |
| Client | A browser or web tool with URL access. No PCP plugin required. |
