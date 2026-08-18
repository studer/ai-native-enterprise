# Threat Model

This is a starting threat model for the architecture, not a replacement for a deployment-specific assessment.

## Assets

- enterprise data;
- privileged actions;
- agent identities;
- user delegated tokens;
- skill repository;
- schemas and policies;
- tool credentials;
- workflow state;
- generated decisions and artefacts;
- audit telemetry.

## Major threats and mitigations

| Threat | Example | Primary mitigations |
|---|---|---|
| Prompt injection | malicious document instructs agent to exfiltrate data | treat retrieved content as data, bounded tools, authorise at tool layer, output validation |
| Confused deputy | low-privilege user induces privileged agent to act | delegated identity, re-authorisation, separate privileged workflows |
| Over-privileged agent | background agent can access unrelated systems | least privilege, separate identities, purpose binding, periodic access review |
| Malicious skill change | contributor weakens review rules | pull requests, CODEOWNERS, CI, signed/reviewed releases |
| Reference poisoning | corrupted example or policy changes model behaviour | controlled source repositories, provenance, integrity monitoring |
| Tool abuse | model invokes broad write capability | narrow tools, typed contracts, allowlists, risk-based approval |
| Schema bypass | model returns prose instead of required data | server-side JSON Schema validation, reject invalid output |
| Data exfiltration in logs | prompts containing sensitive data are stored centrally | content-minimising telemetry, classification-aware logging |
| Shadow databases | generated Word/Excel copies diverge from source | structured source of truth, controlled projections |
| Autonomous escalation | agent chains tools to gain more authority | policy checks per tool call, no self-approval, privilege boundaries |
| Replay/duplicate action | retry sends email twice or creates duplicate record | idempotency keys, durable workflow state |
| Model/runtime drift | new model behaves differently | pinned deployments where needed, regression evaluations |
| Vendor lock-in | skills exist only inside one proprietary UI | portable skill files, schemas, standard APIs/MCP where appropriate |

## Trust boundaries

At minimum, treat these as separate trust boundaries:

1. user to agent;
2. agent runtime to skill registry;
3. agent to policy/IAM;
4. agent/workflow to tool;
5. tool to target system;
6. model provider boundary;
7. structured data store;
8. document/evidence store;
9. telemetry pipeline.

Each boundary should define authentication, authorisation, input validation, output validation, and logging expectations.

## Untrusted content rule

Documents, web pages, emails, ticket text, chat messages, and tool responses may contain attacker-controlled instructions.

The runtime should preserve the distinction between:

- trusted system/developer/skill instructions;
- authoritative business data;
- untrusted content retrieved for analysis.

Do not promote retrieved text into instructions merely because it looks imperative.
