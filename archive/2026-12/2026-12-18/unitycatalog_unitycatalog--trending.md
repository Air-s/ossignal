# unitycatalog/unitycatalog

来源: https://github.com/unitycatalog/unitycatalog

---

Open, Multi-modal Catalog for Data & AI

## README 摘录

<img src="./docs/assets/images/uc-logo.png" width="600px" />

# Unity Catalog: Open, Multimodal Catalog for Data, AI & Context

Unity Catalog is the industry’s only universal governance and ontology platform for data, AI, and agents.

- **Unified catalog** for data and AI - Govern, audit and secure tabular data, unstructured assets, agents, MCPs and AI assets with a single interface.
- **Unity Ontology ([prototype](https://github.com/unitycatalog/unitycatalog/blob/ontology/docs/usage/ontology.md), coming in 1.0)** - An open, governed context layer for AI agents and people—combining curated business definitions (Pages), synced external knowledge (Snippets), Domains, RDF/OWL interchange, and a built-in MCP endpoint.
- **Open source API and implementation** - OpenAPI spec and OSS implementation (Apache 2.0 license). It is also compatible with Apache Hive's metastore API and Apache Iceberg's REST catalog API. Unity Catalog is currently a sandbox project with LF AI and Data Foundation (part of the Linux Foundation).
- **Multimodal interface supports any format, engine, and asset**
  - Multi-format support: It is extensible and supports Delta Lake, Apache Iceberg and Apache Hudi via UniForm, Apache Parquet, JSON, CSV, and many others.
  - Multi-engine support: With its open APIs, data cataloged in Unity can be read by many leading compute engines.
  - Multimodal: It supports all your data and AI assets, including tables, files, functions, AI models.

The current roadmap is available at [Unity Catalog Roadmap](roadmap.md).

![UC Hero Image](./docs/assets/images/uc-hero-with-ontology.png)

### Vibrant ecosystem

This is a community effort. Unity Catalog is supported by

- [Amazon Web Services](https://aws.amazon.com/)
- [Confluent](https://www.confluent.io/)
- [Daft (Eventual)](https://github.com/Eventual-Inc/Daft)
- [dbt Labs](https://www.getdbt.com/)
- [DuckDB](https://duckdblabs.com/)
- [Fivetran](https://www.fivetran.com/)
- [Google Cloud](https://cloud.google.com/)
- [Granica](https://granica.ai/)
- [Immuta](https://www.immuta.com/)
- [Informatica](https://www.informatica.com/)
- [Kuzu](https://www.kuzudb.com/)
- [LanceDB](https://lancedb.com/)
- [LangChain](https://www.langchain.com/)
- [LlamaIndex](https://www.llamaindex.ai/)
- [Microsoft Azure](https://azure.microsoft.com)
- [NVIDIA](https://www.nvidia.com/)
- [Onehouse](https://www.onehouse.ai/)
- [PuppyGraph](https://www.puppygraph.com/)
- [RisingWave](https://risingwave.com/)
- [Salesforce](https://www.salesforce.com/)
- [Starburst](https://www.starburst.io/)
- [StarRocks (CelerData)](https://celerdata.com/)
- [Spice AI](https://github.com/spiceai/spiceai)
- [Tecton](https://www.tecton.ai/)
- [Unstructured](https://unstructured.io/)

Unity Catalog is proud to be hosted by the LF AI & Data Foundation.

<a href="https://lfaidata.foundation/projects">
  <img src="./docs/assets/images/lfaidata-project-badge-sandbox-color.png" width="200px" />
</a>

## Unity Ontology

Unity Ontology is an open, governed context layer for every AI agent and data consumer—whether or not the underlying data lives in Unity Catalog. A prototype is available on the [`ontology` branch](https://github.com/unitycatalog/unitycatalog/tree/ontology), and Unity Ontology is coming in Unity Catalog 1.0.

- **Modeled knowledge (Pages & Typed Pages):** Curated, governed definitions of business concepts with a draft/publish review workflow. Typed pages model *Classes*, *Properties*, and *Relationships* mapped to tables and columns, with *RDF/OWL* import (Turtle, N-Triples, RDF/XML, JSON-LD) and Turtle/OWL export (Apache Ossie and OKF planned).
- **Learned knowledge (Snippets & Connectors):** Bite-sized knowledge synced from wikis, glossaries, and Markdown folders via extensible Python connectors (`ai/knowledge`), replaceable on each sync and promotable into curated Pages.
- **Domains & Access Control:** Tag-backed business domains with an interactive graph UI. Every page link and snippet returned to an agent is filtered to the Unity Catalog tables the caller is permitted to read.
- **Agent-ready via MCP:** Built-in Streamable HTTP MCP endpoint (`/api/2.1/unity-catalog/mcp/ontology`) exposing `ontology_search`, `ontology_get_asset_info`, `ontology_list_domains`, `ontology_create_page`, and `ontology_submit_feedback`.

<img src="https://raw.githubusercontent.com/unitycatalog/unitycatalog/ontology/docs/assets/images/ontology/ontology-tour.gif" width="600" alt="Browsing the demo's ontology-demo domain graph and a class page, opening the domain's pages, and viewing a snippet" />

See the [Unity Ontology guide](https://github.com/unitycatalog/unitycatalog/blob/ontology/docs/usage/ontology.md) for concepts, MCP setup, and API details, or run the [interactive demo](https://github.com/unitycatalog/unitycatalog/tree/ontology/examples/knowledge-demo) from the `ontology` branch.

## Quickstart - Hello UC!

Let's take Unity Catalog for spin. In this guide, we are going to do the following:

- In one termin
