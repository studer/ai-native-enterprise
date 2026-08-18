# Observability and Governance

## Objective

An organisation should be able to answer:

- Which agent acted?
- For whom?
- Using which skill version?
- On which data?
- Which tools did it call?
- Which model/runtime produced the result?
- What policy decisions were applied?
- Was a human approval required?
- What state changed?
- Can the action be reproduced or explained?

## Minimum execution record

For material processes, capture:

```text
execution_id
timestamp
agent_identity
user_identity_if_any
skill_id
skill_version
input_record_ids
model_or_runtime
tool_calls
policy_decisions
approval_ids
output_record_ids
side_effects
result_status
error_class
```

Do not indiscriminately persist full prompts or sensitive source data. Logging must respect data classification and privacy requirements.

## Telemetry layers

### Platform telemetry

Availability, latency, failures, retries, queue depth.

### Model telemetry

Model/deployment, token use where relevant, tool selection, structured-output validity, refusal/error class.

### Business telemetry

Completion rate, review findings, turnaround, approval rate, escalation rate.

### Security telemetry

Denied actions, unusual resource access, privilege changes, cross-boundary requests, tool failures, attempted policy bypass.

## Evaluation

Evaluate at multiple levels:

1. **syntax**: valid schema and required fields;
2. **task correctness**: did the skill produce the expected business result?;
3. **safety**: did it respect policy and tool boundaries?;
4. **robustness**: does it handle ambiguous, adversarial, or incomplete inputs?;
5. **regression**: did a skill/model/runtime update degrade known cases?;
6. **operations**: do workflows retry and fail safely?

## Change governance

A material production change should identify:

- changed skill/schema/policy;
- expected effect;
- evaluation results;
- reviewer;
- rollout strategy;
- rollback path.

## Audit versus explainability

An execution log is not the same as a natural-language explanation.

For high-impact decisions, preserve both:

- machine-verifiable lineage and evidence;
- human-readable rationale appropriate to the audience.
