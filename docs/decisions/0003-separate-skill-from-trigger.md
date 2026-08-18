# ADR-0003: Separate Skills from Triggers

**Status:** Accepted

## Context

If business logic is embedded inside a scheduled flow, chat agent, or UI event, it becomes difficult to reuse through another channel.

## Decision

Skills describe how work is performed. Triggers and workflows decide when the work starts and manage durable execution.

## Consequences

The same skill can be called from:

- human conversation;
- schedule;
- event;
- API;
- batch process.

This creates an extra abstraction layer, but materially improves reuse and portability.
