# warpdotdev/open-factory-spec

来源: https://github.com/warpdotdev/open-factory-spec

---

Open Factory Spec is an open, declarative specification for building software factories.

## README 摘录

# Open Factory Spec

An open specification for defining software factories as code.

## What is the Open Factory Spec?

The **Open Factory Spec** is a declarative, version-controlled specification for describing the architecture and behavior of a **software factory**, independent of the infrastructure that runs it.

A software factory centralizes a system of agents into one shared configuration to build high-quality software. This means progressing from localized agent setups on each contributor's machine to a single definition, so that a team can build, measure, and improve agent outputs together.

The Open Factory Spec defines the infrastructure to make this possible. It is a coordinated system of agents, workflows, triggers, execution environments, governance controls, and evaluation loops, defined as structured Markdown and YAML files:

```text
my-factory/
├── factory.yaml                                # Required definition for repositories, defaults, governance, and an optional factory blueprint
├── stages/<name>.md                            # Stage prompt files referenced by blueprint
├── automations/<name>/automation.md            # Triggers to bring work into the factory using event-, webhook-, or cron- events
├── workers/                                    # Agent definitions to complete work sent to the factory
│   ├── foreman/
│   │   └── worker.md                           # Primary orchestrator for factory tasks (workerRole: foreman)
│   └── <name>/
│       ├── worker.md                           # Optional specialist workers (triage, spec, implement, review, ...)
│       └── skills/                             # Optional skills scoped to a single worker
├── runners/<name>.yaml                         # Linux, macOS, or Windows sandboxes where each worker runs
├── webhooks/<name>.yaml                        # Third-party webhook sources that can be tied to automations
├── skills/                                     # Agent Skills (SKILL.md) shared across all workers
├── scorers/<slug>/scorer.md                    # LLM-as-a-judge evaluators for runs, stages, or tasks
└── benchmarks/<suite-slug>/                    # Benchmarks to replay past factory runs to compare different factory configurations
    ├── suite.yaml                              # model/harness comparison matrix
    └── tasks/<task-slug>.yaml                  # reproducible tasks pinned to exact Git commit SHAs
```

Together, these files encode how an engineering organization builds software:

- **Blueprints:** How work moves between agents, humans, and systems.
- **Workers & Skills:** Agent responsibilities, instructions, reusable playbooks, and model or harness configurations.
- **Automations & Webhooks:** Events, schedules, and integrations that initiate work automatically.
- **Governance & Runners:** Repositories, execution sandboxes, network policies, cloud identity federation, and secret references.
- **Evaluation:** How factory performance is scored in production and benchmarked across changes.

## Why software factories as code?

The systems that build software should be engineered with the same rigor as the software they produce.

As teams move from individual coding agents to multi-agent software factories, two challenges surface quickly:

1. **Prompts and skills alone are hard to coordinate and measure.** Guiding a single agent with prompts and `SKILL.md` files works well in isolation. Once multiple specialist agents, repositories, triggers, and review loops interact, scattering orchestration logic across prose blocks makes it difficult to see how parts fit together. Plus, it's risky to adjust one step without breaking another, and impossible to tell whether a model or prompt change improved throughput or caused a quality regression.
2. **Every team shouldn't have to invent its own ad-hoc config format.** Grounding software factories in an explicit specification gives engineering teams a shared architecture to discuss, version, template, and build tooling around.

Just as infrastructure as code changed how teams provision and manage cloud infrastructure, defining a software factory declaratively lets teams govern their system of agents. This architecture serves three goals:

1. **Versioning:** The factory should be tracked in version control. This allows the team to review changes to the factory, compare different configurations as branches, and either commit or roll back changes after measuring performance.
- **Reproducibility:** Factory specs should be reproducible to share proven factory architectures across projects and across teams.
- **Improvability:** A factory spec should include tools to measure and improve its performance using your own data. Here, this is accomplished with [LLM-as-a-judge scoring](./docs/scorers.md) and [benchmarking](./docs/benchmarks.md) to measure performance against your own factory's tasks.

## How does the Open Factory Spec work?

An Open Factory Spec repository connects three piece
