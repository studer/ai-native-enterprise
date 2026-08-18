---
id: business-continuity.remind-owner
version: 0.1.0
owner: business-continuity
risk: low
side_effects: requested
human_approval: false
allowed_tools:
  - read_assignment
  - read_campaign
  - read_reminder_history
tags:
  - business-continuity
  - communication
---

# Prepare BCP Reminder

## Purpose

Prepare a concise reminder for an assigned SME when a deterministic workflow determines that a reminder condition has been met.

## Inputs

- assignment;
- campaign deadline;
- current status;
- prior reminder history;
- outstanding items.

## Procedure

1. Confirm the assignment is still active.
2. Confirm the assessment is not already approved or closed.
3. Summarise only the outstanding work relevant to the recipient.
4. Use a professional, concise tone.
5. Return the reminder text and the reason for sending it.

## Constraints

- Do not invent the recipient address.
- Do not change the deadline.
- Do not threaten escalation unless the campaign policy explicitly supplies it.
- Do not send the message directly.

## Side effects

The deterministic workflow resolves the recipient from authoritative identity data, applies idempotency checks, sends the message, and records delivery.
