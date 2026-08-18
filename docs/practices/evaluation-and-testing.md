# Practice: Evaluation and Testing

## Intent

Treat agent behaviour as something that can regress.

## Test layers

### Repository validation

Check:

- front matter;
- referenced schemas;
- duplicate skill IDs;
- malformed example data;
- prohibited secrets or organisation-specific strings.

### Contract tests

Verify that structured inputs and outputs satisfy JSON Schema.

### Golden cases

Maintain representative cases with expected outcomes.

For a BCP reviewer:

- complete and consistent plan -> no material finding;
- impossible RTO dependency -> high finding;
- missing manual workaround -> finding;
- incomplete ownership -> finding;
- ambiguous free text -> clarification request.

### Adversarial cases

Include:

- prompt injection embedded in user text;
- contradictory evidence;
- deliberately malformed values;
- attempts to make the agent ignore policy;
- unexpected extra fields.

### Model/runtime regression

Run the same cases against a candidate model/runtime before promotion.

Do not require exact prose matches unless wording itself matters. Evaluate structured outcomes and required rules.

## Production monitoring

Useful quality signals:

- invalid structured outputs;
- escalations;
- human overrides;
- reopened findings;
- false-positive rate;
- false-negative samples;
- completion time;
- automation failure rate.
