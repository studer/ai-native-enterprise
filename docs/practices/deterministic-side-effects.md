# Practice: Deterministic Side Effects

## Intent

Use AI to determine and draft, but use reliable automation to execute consequential state changes.

## Pattern

```text
AI result
  -> validated action request
  -> policy check
  -> optional human approval
  -> deterministic workflow
  -> target system
  -> confirmed result
  -> audit event
```

## Good AI outputs

```json
{
  "action": "send_reminder",
  "assignment_id": "BCP-2026-002",
  "recipient_role": "assigned_sme",
  "reason": "deadline_within_5_days",
  "message_draft": "..."
}
```

The workflow resolves the actual recipient from authoritative data and sends the message.

## Avoid

Do not let the model invent:

- recipient addresses;
- record IDs;
- authorisation status;
- approval status;
- whether a previous action succeeded.

Retrieve those from systems.

## Idempotency

Every consequential workflow should consider retries.

Use identifiers such as:

```text
campaign_id + assignment_id + action_type + due_date
```

to prevent duplicate reminders, approvals, or generated records.
