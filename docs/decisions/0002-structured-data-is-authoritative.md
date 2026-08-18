# ADR-0002: Structured Operational Data Is Authoritative

**Status:** Accepted

## Context

Document-centric processes often require humans or AI to repeatedly extract the same facts from Word, PDF, email, or spreadsheets.

## Decision

Where information has stable semantics, store it as validated structured data. Generate formal documents from that data.

Documents may remain evidence or records, but they are not the primary operational database.

## Consequences

Positive:

- direct analytics;
- easier automation;
- cleaner validation;
- reduced re-entry;
- artefacts can be regenerated.

Trade-offs:

- requires schema design;
- legacy documents need migration or extraction;
- free-form narrative still needs a place alongside structured fields.
