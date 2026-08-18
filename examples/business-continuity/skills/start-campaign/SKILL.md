---
id: business-continuity.start-campaign
version: 0.1.0
owner: business-continuity
risk: medium
side_effects: requested
human_approval: true
allowed_tools:
  - read_campaign
  - read_assignments
  - read_master_data
tags:
  - business-continuity
  - campaign
---

# Start Business Continuity Campaign

## Purpose

Prepare a business continuity campaign from centrally approved assignments and return a structured execution plan for a deterministic workflow.

The skill does **not** directly send messages or create production records.

## Preconditions

- Campaign exists and is approved.
- Each assignment has a unit, application/service, and SME.
- A questionnaire version is approved.
- Caller is authorised to start the campaign.

## Procedure

1. Load the campaign and assignments.
2. Validate that every assignment has a unique ID.
3. Confirm that the scope/application is centrally assigned.
4. Retrieve known master data that can pre-populate the assessment.
5. Identify missing mandatory assignment metadata.
6. For valid assignments, prepare:
   - assessment creation request;
   - pre-populated fields;
   - personalised notification draft;
   - deadline metadata.
7. For invalid assignments, return blockers. Do not guess missing identities or applications.

## Decision rules

- Never allow the SME to silently replace the centrally assigned application.
- Do not request information from the SME if authoritative master data already provides it; pre-populate and request confirmation.
- Do not invent email addresses. Resolve recipients in the deterministic workflow from authoritative identity data.

## Output

Return a structured plan containing:

- valid assignments;
- blocked assignments;
- assessment creation requests;
- notification drafts;
- recommended next action.

## Side effects

Side effects are **requested**, not executed.

A workflow performs record creation and messaging after policy and approval checks.
