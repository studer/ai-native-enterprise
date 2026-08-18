# Identity and Access Architecture

## Principle

AI reachability must not collapse enterprise authorisation boundaries.

The architecture therefore treats an AI agent as an actor with an identity context, not as an all-powerful integration account.

## Identity modes

### Delegated interactive identity

Use when a user is present and the agent acts on that user's behalf.

Properties:

- user authentication is required;
- the target resource should preserve the user's authorisation boundary;
- the agent may add its own identity or application context;
- elevation should be explicit and separately approved.

### Agent or workload identity

Use for scheduled, event-driven, or unattended work.

Properties:

- unique non-human identity;
- named sponsor/owner;
- explicit purpose metadata;
- separate identities for materially different privilege sets;
- no shared human credentials;
- credentialless or managed authentication where available;
- time-bounded privilege where supported.

## Authorisation dimensions

A mature policy decision may consider:

| Dimension | Example |
|---|---|
| Actor | `bcp-review-agent` |
| Human context | assigned BCP manager |
| Resource | BCP submission 2026-004 |
| Action | read, create finding |
| Purpose | annual continuity review |
| Data classification | internal |
| Skill | `business-continuity.review-bcp@0.1.0` |
| Environment | production |
| Risk | medium |
| Approval | not required for finding creation |

## Avoid the confused deputy problem

An agent with broad service permissions can accidentally perform a privileged operation for a user who would not be allowed to do it directly.

Mitigations:

- prefer delegated authorisation for user-driven actions;
- pass user identity and purpose context to tools;
- re-authorise at the tool boundary;
- separate read and write identities;
- require explicit approval for privilege elevation;
- do not trust the model's statement that a user is authorised.

## Just-in-time access

Background agents should not retain broad permanent privilege merely because some execution might need it later.

Where practical:

1. agent requests a bounded capability;
2. policy evaluates the request;
3. temporary access is issued;
4. action is executed;
5. access expires;
6. action is logged.

## Identity inventory

Maintain an inventory containing at least:

- agent identity ID;
- human owner/sponsor;
- business purpose;
- runtime;
- allowed tools;
- privilege scope;
- data classifications;
- production status;
- creation date;
- expiry/review date;
- last activity;
- kill switch.

## Emergency disable

Every production agent should have a practical disable path that does not depend on asking the agent to stop.

Examples:

- disable identity;
- revoke tokens;
- disable workflow;
- remove tool binding;
- deny via policy;
- disable deployment.
