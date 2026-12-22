# google/skills

来源: https://github.com/google/skills

---

Agent Skills for Google products and technologies

## README 摘录

# Agent Skills

[![Install via skills.sh](https://img.shields.io/badge/skills.sh-install-green)](https://skills.sh/google/skills)

This repository contains [Agent Skills](https://agentskills.io/home) for Google
products and technologies, including [Google Cloud](https://cloud.google.com).

## Installation

```bash
npx skills add google/skills
```

When prompted, select specific skills or all skills, the target agents to
configure, and the installation scope (project or global).

If `npx` is not available in your environment, install
[Node.js](https://nodejs.org/en/download), which includes `npm` and `npx`.

## Updating Skills

To update previously installed skills to the latest versions, run the following
command.

```bash
npx skills update
```

This command gives you an option to also remove obsolete skills.

## Available Skills

<!-- BEGIN SKILLS -->
- **Getting started with Google Cloud**
  - [**Authenticating and Authorizing to Google Cloud (IAM)**](./skills/cloud/google-cloud-recipe-auth)
  - [**Google Cloud Recipe: Foundation Builder**](./skills/cloud/google-cloud-recipe-foundation-builder)
  - [**Onboarding to Google Cloud**](./skills/cloud/google-cloud-recipe-onboarding)
- **Multi-product solution skills**
  - [**Google Cloud solution-architecture workflow**](./skills/cloud/google-cloud-solution-architecture)
  - [**Agent Gateway multi-agent security**](./skills/cloud/google-cloud-solution-multi-agent-security)
  - [**Agentic analytics across cloud providers and data types**](./skills/cloud/google-cloud-solution-agentic-analytics-spark-knowledge-catalog)
  - [**Borderless open data lakehouse agentic AI system**](./skills/cloud/google-cloud-solution-agentic-ai-borderless-data-lakehouse)
  - [**Build and deploy AI agents on Google Cloud**](./skills/cloud/google-cloud-solution-build-deploy-agents)
  - [**Dynamic Hybrid Search using AlloyDB**](./skills/cloud/google-cloud-solution-hybrid-search-alloydb)
  - [**Event-driven decoupling with Pub/Sub**](./skills/cloud/google-cloud-solution-event-driven-decoupling)
  - [**Google Skill Finder**](./skills/developers/finding-google-skills)
  - [**Graph machine learning (GNN) on Google Cloud**](./skills/cloud/google-cloud-solution-graph-ml)
  - [**Live bidirectional multimodal streaming agentic AI solution**](./skills/cloud/google-cloud-solution-agentic-ai-bidirectional-streaming)
  - [**Migrate AI Workloads to GKE Inference**](./skills/cloud/google-cloud-solution-guided-gke-ai-migration)
  - [**RAG for enterprise search using GKE and AlloyDB**](./skills/cloud/google-cloud-solution-rag-enterprise-search-gke-sqldb)
  - [**Secure n-tier serverless web application with strict private application tiers**](./skills/cloud/google-cloud-solution-n-tier-serverless-web-app)
  - [**Telco Network Digital Twin Data Readiness**](./skills/cloud/google-cloud-solution-telco-dtwin-readiness)
- **AI/ML**
  - [**Agent Access Audit**](./skills/cloud/agent-platform-access-audit)
  - [**Agent Platform Alert Configuration**](./skills/cloud/agent-platform-alert-configuration)
  - [**Agent Platform Autorater Customization**](./skills/cloud/agent-platform-autorater-customization)
  - [**Agent Platform Endpoint Management**](./skills/cloud/agent-platform-endpoint-management)
  - [**Agent Platform Eval Flywheel Skill**](./skills/cloud/agent-platform-eval-flywheel)
  - [**Agent Platform GenAI Inference Skill**](./skills/cloud/agent-platform-inference)
  - [**Agent Platform Model Garden Deploy Skill**](./skills/cloud/agent-platform-deploy)
  - [**Agent Platform Model Registry Management**](./skills/cloud/agent-platform-model-registry)
  - [**Agent Platform Model Tuning**](./skills/cloud/agent-platform-tuning)
  - [**Agent Platform Prompt Management**](./skills/cloud/agent-platform-prompt-management)
  - [**Agent Platform RAG Engine Management**](./skills/cloud/agent-platform-rag-engine-management)
  - [**Agent Platform Troubleshooting**](./skills/cloud/agent-platform-troubleshooting)
  - [**Agent Platform Tuning Management**](./skills/cloud/agent-platform-tuning-management)
  - [**Analyze Google Cloud ML Diagnostics Runs**](./skills/cloud/mldiagnostics-run-analysis)
  - [**API Gateway Remote MCP Server (Public Preview)**](./skills/cloud/api-gateway-mcp-server)
  - [**Apigee as an Agent Gateway Service Extension**](./skills/cloud/apigee-agent-gateway-governance)
  - [**BigQuery AI & ML**](./skills/cloud/bigquery-ai-ml)
  - [**Capture Live Google Cloud ML Diagnostics Profiles**](./skills/cloud/mldiagnostics-profile-capture)
  - [**Discover Google Cloud ML Diagnostics Runs**](./skills/cloud/mldiagnostics-mlrun-discovery)
  - [**Gemini API in Gemini platform**](./skills/cloud/gemini-api)
  - [**Gemini Enterprise Agent Platform - Managed Agents API Skill**](./skills/cloud/gemini-agents-api)
  - [**Gemini Interactions API Skill**](./skills/cloud/gemini-interactions-api)
  - [**Gemini platform Architecture and Engineering Guide**](./skills/cloud/agent-platform-architecture)
  - [**Genkit Dart**](./sk
