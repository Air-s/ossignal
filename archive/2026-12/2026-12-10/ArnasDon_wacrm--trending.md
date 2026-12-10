# ArnasDon/wacrm

来源: https://github.com/ArnasDon/wacrm

---

Self-hostable CRM template for WhatsApp — shared inbox, contacts, sales pipelines, broadcasts, and no-code automations. Fork it, brand it, host it.

## README 摘录

# wacrm — open-source WhatsApp CRM

> Free, MIT-licensed, self-hosted CRM for WhatsApp® — shared inbox,
> contacts, sales pipelines, broadcasts, and no-code automations on the
> official WhatsApp Business API. Fork it, brand it, host it.

**Website and docs: [wacrm.tech](https://wacrm.tech)** ·
[Docs](https://wacrm.tech/docs) ·
[Compare with Kommo, Trengo, Chatwoot and others](https://wacrm.tech/alternatives) ·
[Guides](https://wacrm.tech/blog)

<p align="center">
  <a href="https://www.hostinger.com/web-apps-hosting?REFERRALCODE=WACRMHOST">
    <img src="./.github/assets/hostinger-deploy.png" alt="Ship your Node.js app in one click — Deploy to Hostinger" width="900">
  </a>
</p>

[![License: MIT](https://img.shields.io/badge/License-MIT-violet.svg)](./LICENSE)
[![CI](https://github.com/ArnasDon/wacrm/actions/workflows/ci.yml/badge.svg)](https://github.com/ArnasDon/wacrm/actions/workflows/ci.yml)
[![Next.js 16](https://img.shields.io/badge/Next.js-16-black?logo=nextdotjs)](https://nextjs.org)
[![Supabase](https://img.shields.io/badge/Supabase-Postgres%20%2B%20Auth-3ecf8e?logo=supabase)](https://supabase.com)
[![Stars](https://img.shields.io/github/stars/ArnasDon/wacrm?style=social)](https://github.com/ArnasDon/wacrm/stargazers)

This repo is the product — clone or fork it to run your own CRM. The
website, self-host docs and comparison guides are at
[wacrm.tech](https://wacrm.tech).

> **Not to be confused with** the WACRM Chrome extension, the WACRM
> Shopify app or wacrm.net. Those are separate products with a similar
> name; this project is the open-source one at wacrm.tech.

## How wacrm compares

| | wacrm | Hosted WhatsApp CRMs (Kommo, Trengo, respond.io, WATI) |
|---|---|---|
| Licence | MIT, free | Proprietary subscription |
| Where your data lives | Your own Supabase project | The vendor's cloud |
| Per-seat fees | None | Usually per seat or per plan tier |
| WhatsApp connection | Official Business API (Cloud API) | Official Business API |
| Public API | Included | Often limited to higher plans |

Detailed, sourced head-to-heads, including where each competitor is
the better pick: [wacrm vs Kommo](https://wacrm.tech/blog/wacrm-vs-kommo) ·
[vs Trengo](https://wacrm.tech/blog/wacrm-vs-trengo) ·
[vs Chatwoot](https://wacrm.tech/blog/wacrm-vs-chatwoot) ·
[vs respond.io](https://wacrm.tech/blog/wacrm-vs-respond-io) ·
[vs WATI](https://wacrm.tech/blog/wacrm-vs-wati) ·
[vs Interakt](https://wacrm.tech/blog/wacrm-vs-interakt) ·
[best open-source WhatsApp CRMs](https://wacrm.tech/blog/best-open-source-whatsapp-crm)

## What you get out of the box

- **Shared inbox** on the official WhatsApp Business API — multiple
  agents working one number, per-conversation assignment, status, and
  notes.
- **Contacts + tags + custom fields**, CSV import, deduplication.
- **Sales pipelines** (Kanban) with deals linked to conversations.
- **Broadcasts** with Meta-approved templates, delivery + read
  tracking, per-recipient variable substitution.
- **No-code automations** — triggers on inbound messages, new
  contacts, keywords, or schedule; conditional branches, waits,
  tags, webhooks. Visual builder.
- **AI reply assistant** — bring your own OpenAI or Anthropic key
  (stored encrypted; no per-seat AI fee, your data stays yours).
  One-click AI-drafted replies in the inbox, plus an optional
  auto-reply bot with a per-conversation cap and clean human handoff.
  Add a **knowledge base** (FAQs, policies, product docs) and it
  answers from your own content — hybrid retrieval (Postgres full-text,
  or semantic pgvector when an embeddings key is set).
- **Real-time dashboard** — response times, daily volume, pipeline
  value, cross-module activity feed.
- **Team accounts** — invite teammates by link, role-based access
  (owner / admin / agent / viewer), ownership transfer. Every install
  is account-scoped, so one shared inbox can be staffed by a whole
  team. Solo use stays single-user with zero setup.
- **Account management** — email, password, avatar, global sign-out.
- **Public REST API** (`/api/v1`) with scoped, revocable API keys —
  build your own automations on top of your CRM. See
  [docs/public-api.md](./docs/public-api.md).
- **MCP server** — drive your CRM from Claude, Cursor, and other AI
  assistants over the [Model Context Protocol](https://modelcontextprotocol.io).
  Read-only by default, opt-in writes. See [docs/mcp.md](./docs/mcp.md)
  (server in [`mcp-server/`](./mcp-server)).

## Why fork this?

This is a **template**, not a product. Forking means you get:

- **Full ownership** — your code, your Supabase project, your domain,
  your data. No SaaS lock-in, no seat pricing, no trust dance.
- **Full customisation** — add the fields your team needs, remove the
  modules you don't, redesign anything. The stack is boring on
  purpose (Next.js + Supabase + Tailwind) so the learning curve is
  short.
- **Zero ops to start** — [Hostinger](https://www.hostinger.com/web-apps-hosting?REFERRALCODE=WACRMHOST)
  Managed
