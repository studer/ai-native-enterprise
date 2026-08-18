# ADR-0001: Store Repeatable Organisational Knowledge as Version-Controlled Skills

**Status:** Accepted

## Context

Agent instructions are often embedded directly in proprietary agent builders, workflow actions, or individual prompts. This makes organisational knowledge difficult to review, reuse, test, and migrate.

## Decision

Represent repeatable organisational capabilities as version-controlled `SKILL.md` files plus referenced schemas, examples, policies, and evaluations.

Runtime-specific adapters may transform these files into the format required by a particular agent platform.

## Consequences

Positive:

- reviewable change history;
- domain ownership;
- portability;
- testability;
- reproducibility.

Trade-offs:

- requires skill lifecycle governance;
- runtimes may need adapters;
- not all execution state belongs in Git.
