# huizhi-ai/AI-IAM

来源: https://github.com/huizhi-ai/AI-IAM

---

Enterprise Identity, RBAC & Gateway Governance for Humans and AI Agents (OIDC/JWT, Token Exchange, sk_live Keys, APISIX & MCP Gateway)

## README 摘录

<div align="center">

# AI IAM

**Enterprise Identity, RBAC & Gateway Governance for Humans and AI Agents**

English | [简体中文](README.zh-CN.md)

[![CI](https://github.com/huizhi-ai/AI-IAM/actions/workflows/ci.yml/badge.svg)](https://github.com/huizhi-ai/AI-IAM/actions/workflows/ci.yml)
[![CodeQL](https://github.com/huizhi-ai/AI-IAM/actions/workflows/codeql.yml/badge.svg)](https://github.com/huizhi-ai/AI-IAM/actions/workflows/codeql.yml)
[![Release](https://img.shields.io/github/v/release/huizhi-ai/AI-IAM?display_name=tag)](https://github.com/huizhi-ai/AI-IAM/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Java 17](https://img.shields.io/badge/Java-17-orange.svg)](pom.xml)
[![Spring Boot 3.5](https://img.shields.io/badge/Spring%20Boot-3.5-6DB33F.svg)](pom.xml)
[![Vue 3](https://img.shields.io/badge/Vue-3-4FC08D.svg)](web/package.json)

[![GitHub Stars](https://img.shields.io/github/stars/huizhi-ai/AI-IAM?style=social)](https://github.com/huizhi-ai/AI-IAM/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/huizhi-ai/AI-IAM?style=social)](https://github.com/huizhi-ai/AI-IAM/forks)
[![Contributors](https://img.shields.io/github/contributors/huizhi-ai/AI-IAM)](https://github.com/huizhi-ai/AI-IAM/graphs/contributors)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Self-hosted, multi-tenant IAM platform built with **Java 17**, **Spring Boot 3.5**, **PostgreSQL + Flyway**, **Vue 3**, **Apache APISIX**, and an auditable **MCP Gateway** (`2025-03-26` Streamable HTTP + `2024-11-05` SSE).

</div>

---

<p align="center">
  <img src="docs/images/overview.png" alt="AI-IAM Admin Console Overview" width="100%" />
</p>

<details>
<summary><b>📑 Table of Contents</b></summary>

- [Why AI-IAM?](#why-ai-iam)
- [Architecture](#architecture)
- [Core Capabilities](#core-capabilities)
- [Key Concepts](#key-concepts)
- [Quick Start](#quick-start)
- [Roadmap](#roadmap)
- [Repository Structure](#repository-structure)
- [Gateway Audiences & Seeded Scopes](#gateway-audiences--seeded-scopes)
- [FAQ](#faq)
- [Documentation & Community](#documentation--community)
- [Contributing](#contributing)
- [Star History](#star-history)
- [Contributors](#contributors)
- [License](#license)

</details>

**AI-IAM is an OAuth 2.0 (authorization code + PKCE) + multi-tenant isolation auth center built for AI agents.** Agents multiply faster than your permission model: sync a DingTalk org, create an AI IAM org, set agent permissions, compose permission bundles freely, manage users and access roles, and issue API keys — all in one place instead of scattering checks across menus, APIs and data.

*One auth center, every agent.*

## Why AI-IAM?


Traditional IAM systems stop at human login (`aud=portal`). When teams connect LLMs, workflow orchestrators, or Model Context Protocol (MCP) tool servers, they often leak broad user sessions or hardcode static shared API keys.

**AI IAM enforces strict audience isolation and least privilege across human sessions and autonomous AI agents:**

| Capability | Traditional Human IAM | **AI-IAM** |
| --- | --- | --- |
| **Audience Isolation** | Single session token reused everywhere | `aud=portal` is rejected at AI & MCP gateways; requires explicit exchange |
| **AI Agent Principals** | Treated as service accounts without delegation | First-class Agent entities with delegator attribution and `maxScopes` caps |
| **Machine Credentials** | Long-lived wildcard bearer tokens | Single-audience `sk_live_...` keys (`ai` or `mcp` only), SHA-256 hashed at rest |
| **Token Exchange** | Limited or manual custom glue | `POST /api/v1/auth/token/exchange` intersects requested scopes with live RBAC |
| **MCP Governance** | Application-specific ad-hoc wrappers | Built-in `mcp-gateway` with scope-filtered `tools/list` and tool-call auditing |
| **Edge Integration** | Manual JWT verification per service | Zero-trust APISIX `forward-auth` (`/api/v1/internal/forward-auth`) out of the box |


---

## Architecture

```mermaid
flowchart LR
    H["Human User<br/>Browser / CLI"] -->|"POST /api/v1/auth/login"| IAM["AI-IAM Core (:8010)<br/>Multi-Tenant RBAC · RS256 JWKS · Audit"]
    H -->|"1. aud=portal JWT"| EX["Token Exchange<br/>POST /api/v1/auth/token/exchange"]
    EX -->|"2. Scoped aud=ai / aud=mcp"| APISIX["Apache APISIX Edge<br/>forward-auth + rate limits"]
    A["Autonomous Agent / Script<br/>sk_live_... (single audience)"] --> APISIX
    WEB["Vue 3 Admin Console (:8011)"] --> IAM

    APISIX -->|"Verify JWT / sk_live_ + scope"| FA["/api/v1/internal/forward-auth"]
    FA --> IAM

    APISIX -->|"aud=ai, scope=ai.chat"| LLM["LiteLLM / Model Upstream"]
    APISIX -->|"aud=mcp, scope=agent.*"| MCP["MCP Gateway (:8092)<br/>POST /mcp · GET /sse"]
    MCP -->|"Resolve acting employee external ID"| IAM
    MCP -->|"Query tool audit trail"| IAM
```

---

## Core Capabilities

- **Multi-Tenant Identity & Fine-Grained RBAC**: Tenant isolation, or
