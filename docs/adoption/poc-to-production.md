# From Pilot to Production

## Start with one complete process

A useful pilot proves the entire loop:

```text
trigger
-> skill
-> authorised data access
-> human interaction
-> structured record
-> AI review
-> deterministic action
-> approval
-> generated artefact
-> dashboard
-> audit trail
```

A small complete process is more informative than a large collection of disconnected AI demos.

## Pilot success criteria

Measure whether the approach improves:

- data completeness;
- data reuse;
- SME effort;
- review quality;
- review consistency;
- turnaround;
- auditability;
- changeability of the methodology;
- ability to swap models/runtimes.

## Production hardening

Before broader deployment:

- formalise identity inventory;
- define data classification rules;
- validate authorisation per tool;
- introduce environment separation;
- add secret management;
- add evaluation gates;
- implement incident response / kill switch;
- establish retention;
- define operational ownership;
- add reliability SLOs;
- review licensing and capacity;
- conduct threat modelling and penetration testing where appropriate.

## Scale patterns

Once the first process works:

1. reuse the identity and policy model;
2. reuse the skill contract;
3. reuse schema-driven UI components;
4. reuse workflow patterns;
5. reuse telemetry;
6. add new domains as skills and schemas.

The platform should become more reusable with each process rather than more bespoke.
