# ADR-0004: Use Deterministic Workflows for Consequential Side Effects

**Status:** Accepted

## Context

Language models are probabilistic and should not be the sole system of record for whether a transactional action occurred.

## Decision

Agents may propose or request consequential actions. Deterministic workflows execute, confirm, retry, and audit those actions.

## Consequences

Examples:

- AI drafts reminder, workflow resolves recipient and sends;
- AI recommends approval, approval service records decision;
- AI generates content blocks, document workflow renders and stores artefact.

This adds orchestration components but improves reliability and accountability.
