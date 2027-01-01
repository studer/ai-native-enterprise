<div align="center">

<img src="docs/cover.svg" alt="AI-Native Enterprise" width="100%">

**Design how AI agents read enterprise data, request actions and hand decisions to people.**

[Architecture](docs/architecture/reference-architecture.md) · [Worked example](examples/business-continuity/README.md) · [Validation](#repository-validation) · [Contribute](CONTRIBUTING.md) · [BSD 3-Clause](#licence)

</div>

A finance team needs its ledger back online within two hours. Its last failover took four. In this business continuity example, an agent flags the gap, the owner responds, a manager approves the record and a workflow generates the document. Each step needs a different permission.

The [worked example](examples/business-continuity/README.md) follows four fictional business units through that process. Compare a [sample submission](examples/business-continuity/data/sample-submission.json) with its [review](examples/business-continuity/data/sample-review.json), then inspect the [review skill](examples/business-continuity/skills/review-bcp/SKILL.md) to see which tools it can use.

| Decision | Where to look |
| --- | --- |
| Who can act, and under which identity? | [Identity and access](docs/architecture/identity-and-access.md) |
| Which steps need a human decision? | [Approval rules](docs/practices/human-approval.md) |
| What happens when the model changes? | [Evaluation and testing](docs/practices/evaluation-and-testing.md) |
| How do I run a pilot? | [Adoption guide](docs/adoption/poc-to-production.md) · [Power Platform implementation](implementations/microsoft-power-platform/README.md) |

The core architecture is independent of any model or vendor. The Microsoft implementation illustrates one deployment option.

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

A skill specifies the task and its input and output schemas. A trigger decides when it runs. A workflow checks authorisation and carries out approved changes. Store the structured record so that documents and dashboards can be regenerated from it.

## Using the reference

Start with the [principles](docs/principles.md) and [threat model](docs/architecture/threat-model.md). Before changing a model, rerun representative submissions and compare the proposed actions, approval requests and schema validation results. Keep the same permissions during the comparison.

The example is a design for a pilot. Adapt the controls and recovery requirements to your organisation before using it with real records.

## Repository validation

The validator checks skill metadata, unique IDs, schema references, example JSON and organisation-specific strings. Run it from the project root with Python 3.12.

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_repository.py
```

## Licence

BSD 3-Clause. See [`LICENSE`](LICENSE).

---

[Théo Studer](https://studer.github.io/) · [All projects](https://studer.github.io/#projects)
