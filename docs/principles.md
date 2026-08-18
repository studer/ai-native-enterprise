# Architecture Principles

These principles are normative. Implementations may use different products, models, or integration patterns while preserving the intent.

## P01. Make enterprise capabilities AI-addressable

Important enterprise data and systems should expose governed machine interfaces such as APIs, connectors, event streams, query interfaces, or MCP servers.

The goal is not universal read access. The goal is to avoid important business capabilities being accessible only through a human GUI.

**Test:** Can an authorised agent perform the same digital task as an authorised human without screen scraping?

## P02. Bind every AI action to an identity

No agent acts anonymously.

Interactive agents should use delegated user context where possible. Background agents should use dedicated agent or workload identities with explicit ownership, lifecycle, permissions, and auditability.

**Test:** Can every tool invocation be attributed to a human, agent, workload, or approved automation identity?

## P03. Everything addressable, nothing implicitly authorised

Reachability and entitlement are separate concerns.

A system may be technically reachable by an agent platform while authorisation is still decided per identity, resource, action, purpose, and context.

**Test:** Does exposing a new tool automatically grant access? If yes, the architecture violates this principle.

## P04. Treat repeatable organisational knowledge as code

Repeatable work should be representable as version-controlled skills containing instructions, assumptions, inputs, outputs, policies, examples, and evaluations.

Skills should be reviewable and testable like software.

**Test:** Can a subject-matter expert propose a change to how an agent performs a process through a pull request?

## P05. Separate skills from triggers

A skill describes **how** to perform work. A trigger describes **when** to invoke it.

The same skill may be invoked by a person, an agent conversation, a schedule, an API, or an enterprise event.

**Test:** Can the trigger change without rewriting the skill?

## P06. Make structured data authoritative

Where information has stable semantics, capture it in structured form and validate it at ingestion.

AI may help collect, normalise, explain, or enrich the data, but the authoritative record should not depend on re-extracting facts from generated prose.

**Test:** Can a dashboard or downstream process use the data without asking an LLM to reconstruct it from a document?

## P07. Treat documents as projections

Word, PDF, PowerPoint, spreadsheets, emails, and reports are views, exports, communications, or records generated from authoritative data.

They should not silently become parallel databases.

**Test:** If a generated document is lost, can it be regenerated from the authoritative record?

## P08. Prefer schema-driven interfaces

Forms, questionnaires, and task interfaces should be generated or configured from schemas and metadata where practical.

Conditional questions, validation, evidence requirements, and help text should be data-driven rather than buried in UI code.

**Test:** Can a questionnaire change materially without redesigning the application?

## P09. Use deterministic systems for consequential side effects

LLMs are useful for judgement, classification, drafting, synthesis, and exception handling. Transactional actions such as sending, approving, provisioning, updating records, or closing cases should be executed by deterministic and auditable tools or workflows.

**Test:** Is there a reliable system of record for whether the action happened?

## P10. Make human approval risk-based

Human approval should be required where impact, uncertainty, regulation, or irreversible consequences justify it.

Do not force human approval onto every low-risk step merely to create the appearance of control.

**Test:** Can the organisation explain why a given action is autonomous, supervised, or approval-gated?

## P11. Observe, evaluate, and reproduce

Agent activity should produce sufficient telemetry to reconstruct what happened: identity, skill version, model/runtime version, relevant inputs, tool calls, outputs, policy decisions, approvals, and resulting state changes.

Sensitive content should not be logged indiscriminately.

**Test:** Can an auditor reproduce the decision path without relying on a screenshot of a chat?

## P12. Version and evaluate behaviour

Skills, schemas, prompts, policies, and workflow contracts should be versioned. Material changes should be tested against representative cases before promotion.

**Test:** Can the organisation detect when a skill update materially worsens outcomes?

## P13. Keep models and runtimes replaceable

Business semantics should not be unnecessarily coupled to one model vendor or agent harness.

Use stable contracts, schemas, and tool interfaces so that models and runtimes can be changed without rebuilding the process.

**Test:** Is the organisational knowledge stored independently from the model configuration?

## P14. Ask humans only for information the enterprise does not already know

Before requesting data from a person, retrieve and pre-populate information that authoritative systems already contain.

Humans should confirm, correct, and supply missing context rather than retype enterprise data.

**Test:** Does the workflow make people manually reproduce data already available elsewhere?
