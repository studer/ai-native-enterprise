# Practice: Tool Design

## Intent

Expose business capabilities to agents without giving them unnecessarily broad technical power.

## Prefer narrow tools

Prefer:

```text
get_bcp_assignment(assignment_id)
create_bcp_finding(assignment_id, category, severity, rationale)
request_bcp_approval(assignment_id)
```

over:

```text
execute_sql(query)
send_http_request(url, method, body)
run_shell(command)
```

Broad tools may still be appropriate in constrained engineering environments, but they create much larger policy and prompt-injection blast radii.

## Tool contract

Each tool should define:

- purpose;
- caller identity requirements;
- input schema;
- output schema;
- read/write classification;
- idempotency behaviour;
- expected errors;
- audit event;
- data classification;
- approval requirement.

## Re-authorise at the tool

A tool should not assume that because the agent called it, the action is permitted.

Validate:

- caller;
- user context;
- resource;
- action;
- scope;
- current state;
- relevant policy.

## MCP

MCP can provide a useful standard interface for exposing tools and resources to multiple agent runtimes.

Treat MCP as an integration protocol, not an authorisation system. The server and target systems still need appropriate identity, policy, and audit controls.
