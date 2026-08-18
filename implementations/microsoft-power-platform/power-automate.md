# Power Automate Flows

Keep durable process state and side effects in workflows.

## Flow 1: Start campaign

**Trigger:** manager starts approved campaign.

Steps:

1. verify campaign status is `approved`;
2. call `business-continuity.start-campaign`;
3. validate returned execution plan;
4. create assessment/response shell records;
5. resolve SME contact from authoritative identity data;
6. send personalised notification;
7. record notification event;
8. update assignment status.

Use idempotency so restarting the flow does not create duplicate assignments or send duplicate initial messages.

## Flow 2: Reminder

**Trigger:** schedule or explicit manager request.

Steps:

1. query active assignments;
2. apply deterministic reminder conditions;
3. check reminder history;
4. call `business-continuity.remind-owner` for message content;
5. resolve recipient from assignment identity;
6. send through approved channel;
7. record delivery.

The AI does not choose an arbitrary recipient.

## Flow 3: Review submission

**Trigger:** assignment changes to `submitted`.

Steps:

1. read submission and questionnaire version;
2. load the approved `review-bcp` skill version;
3. invoke the model/runtime through the skill adapter;
4. validate output against `review.schema.json`;
5. persist findings;
6. set assignment status:
   - `review_required` if findings need SME response;
   - `manager_review` if no material finding remains;
7. notify the SME or manager as appropriate.

On invalid model output, do not write partial findings. Route the execution to an error state.

## Flow 4: Approve and generate

**Trigger:** manager approval.

Steps:

1. verify approver authorisation;
2. verify required findings are resolved or accepted;
3. record approval;
4. call `business-continuity.generate-bcp`;
5. validate generated content;
6. populate the controlled Word template;
7. optionally convert to PDF;
8. save to the approved SharePoint library;
9. create `BCP Artefact` record;
10. update assignment to `approved`.

## Side-effect rule

For every send/create/update action:

- use authoritative IDs;
- log the result;
- handle retries;
- avoid duplicate execution;
- fail closed when authorisation is unclear.
