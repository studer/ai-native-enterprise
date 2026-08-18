# AI-Native Enterprise

A vendor-neutral reference architecture for building organisations in which authorised AI agents can use enterprise data, systems, and repeatable organisational knowledge safely.

The core idea is simple:

> **Everything should be addressable by AI. Nothing should be implicitly authorised.**

An AI-native enterprise does not bolt a chatbot onto existing processes. It makes business capabilities machine-operable: data is available through governed interfaces, repeatable work is captured as version-controlled skills, deterministic workflows execute side effects, and structured data remains the source of truth.

This repository formalises that approach as architecture principles, engineering practices, decision records, and a worked Business Continuity Planning (BCP) reference implementation.

## What this repository contains

```text
.
├── docs/
│   ├── architecture/
│   ├── practices/
│   ├── decisions/
│   └── adoption/
├── schemas/
├── scripts/
├── examples/
│   └── business-continuity/
├── implementations/
│   └── microsoft-power-platform/
└── .github/
```

### Vendor-neutral core

The material under `docs/` describes the target architecture independently of any model provider, cloud, agent framework, or workflow platform.

### Skills as organisational code

Repeatable organisational knowledge is represented as `SKILL.md` files with machine-readable front matter, explicit inputs and outputs, risk metadata, evaluation guidance, and tool boundaries.

### Structured data first

Operational facts should be captured as structured data where practical. Documents, spreadsheets, dashboards, emails, and presentations are generated views or delivery mechanisms, not the authoritative database.

### Reference implementation

`examples/business-continuity/` demonstrates the concepts with a small four-unit BCP pilot:

- four fictional business units
- one application and one SME per unit
- a schema-driven assessment
- AI-assisted review
- deterministic reminder and approval workflows
- generated Word/PDF artefacts
- structured data suitable for dashboards

`implementations/microsoft-power-platform/` maps the example to:

- GitHub Enterprise
- Microsoft Entra
- Microsoft Dataverse
- Power Apps
- Power Automate
- Microsoft Copilot Studio
- SharePoint / Word
- Power BI

The Microsoft implementation is an example, not a dependency of the architecture.

## Architecture at a glance

```mermaid
flowchart TB
    U[People and systems] --> I[Interaction and trigger layer]
    I --> A[Agent runtime]
    A --> S[Skill registry]
    A --> P[Policy and authorisation]
    A --> O[Orchestration]
    O --> T[Tools / APIs / MCP / connectors]
    T --> E[Enterprise systems]
    E --> D[Authoritative data]

    G[Identity, governance, audit, evaluation and observability]
    G --- I
    G --- A
    G --- S
    G --- O
    G --- T
    G --- D
```

The architecture distinguishes between:

1. **interactive agents**, acting in a delegated user context;
2. **background agents**, acting with governed non-human identities;
3. **skills**, which describe how work should be performed;
4. **triggers**, which decide when a skill should run;
5. **workflows**, which perform deterministic and auditable side effects;
6. **authoritative data**, which remains separate from generated artefacts.

## Start here

1. Read [`docs/principles.md`](docs/principles.md).
2. Read [`docs/architecture/reference-architecture.md`](docs/architecture/reference-architecture.md).
3. Review [`docs/practices/skills-as-code.md`](docs/practices/skills-as-code.md).
4. Explore the [`business-continuity` example](examples/business-continuity/README.md).
5. If using Microsoft tooling, follow the [`Power Platform implementation`](implementations/microsoft-power-platform/README.md).

## Design goals

This project optimises for:

- broad AI reachability without broad AI entitlement;
- identity-aware access to enterprise systems;
- portable organisational skills;
- structured, reusable operational data;
- deterministic execution of consequential actions;
- human approval proportional to impact;
- auditability and reproducibility;
- model and vendor replaceability;
- simple pilots that can grow into governed production systems.

## Non-goals

This repository is not:

- a claim that every process should be fully autonomous;
- a recommendation to give one agent unrestricted enterprise access;
- a replacement for IAM, data governance, records management, or security architecture;
- a universal `SKILL.md` industry standard;
- a production-ready BCP product.

It is a reference architecture and implementation pattern.

## Repository validation

The repository includes a lightweight validator for:

- required `SKILL.md` front matter;
- skill ID uniqueness;
- declared schema references;
- example JSON documents against JSON Schema;
- forbidden organisation-specific strings.

Run:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_repository.py
```

## Licence

BSD 3-Clause. See [`LICENSE`](LICENSE).
