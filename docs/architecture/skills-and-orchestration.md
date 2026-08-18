# Skills and Orchestration

## Skills encode organisational knowledge

A skill is a versioned description of how to perform a repeatable capability.

It is intentionally distinct from:

- the model;
- the agent runtime;
- the trigger;
- credentials;
- environment-specific endpoints;
- durable workflow state.

This separation lets the organisation improve its operating knowledge without embedding it permanently in one vendor's agent configuration.

## Recommended `SKILL.md` contract

Each skill in this repository uses YAML front matter followed by Markdown.

```yaml
---
id: business-continuity.review-bcp
version: 0.1.0
owner: business-continuity
risk: medium
inputs:
  schema: ../../data/submission.schema.json
outputs:
  schema: ../../data/review.schema.json
side_effects: none
human_approval: false
---
```

The Markdown body should contain:

- Purpose
- Preconditions
- Inputs
- Procedure
- Decision rules
- Output requirements
- Constraints
- Failure handling
- Evaluation guidance

## Skill IDs

Use stable dotted identifiers:

```text
domain.capability
business-continuity.review-bcp
risk-management.review-risk
incident-response.create-sitrep
```

Do not put model names or product names in stable skill IDs.

## Trigger separation

```mermaid
flowchart LR
    H[Human request] --> S[Skill]
    E[Event] --> S
    C[Schedule] --> S
    A[API] --> S
    S --> R[Agent runtime]
    R --> W[Workflow]
```

A reminder skill might be invoked:

- every weekday at 09:00;
- manually by a programme manager;
- when a deadline is five days away;
- after a user asks an agent to chase outstanding responses.

The reminder logic remains reusable.

## Skill execution pattern

A robust execution can be:

1. Resolve skill ID and approved version.
2. Load skill and declared references.
3. Validate inputs.
4. Assemble authorised context.
5. Invoke model/runtime.
6. Validate structured output.
7. Evaluate policy.
8. If side effects are requested, hand them to deterministic workflow.
9. Persist result, lineage, and telemetry.
10. Escalate failures or ambiguous cases.

## Environment configuration

Do not store secrets or environment-specific credentials in `SKILL.md`.

Keep these separate:

- endpoints;
- secrets;
- tenant IDs;
- environment IDs;
- model deployment names;
- notification addresses;
- retry settings.

A skill should be promotable from development to production without rewriting its business logic.

## Change management

For material skills:

- use pull requests;
- use CODEOWNERS;
- require tests;
- review changes by both domain and technical owners where practical;
- tag or record released versions;
- retain previous versions long enough to reproduce historical decisions.
