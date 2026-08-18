---
id: business-continuity.generate-bcp
version: 0.1.0
owner: business-continuity
risk: medium
outputs:
  schema: ../../data/generated-bcp.schema.json
side_effects: none
human_approval: true
allowed_tools:
  - read_approved_submission
  - read_resolved_findings
  - read_assignment
tags:
  - business-continuity
  - document-generation
---

# Generate Business Continuity Plan Content

## Purpose

Transform an approved structured BCP record into controlled narrative content blocks for a document renderer.

This skill generates content, not a `.docx` file.

## Preconditions

- assessment is complete;
- required findings are resolved or explicitly accepted;
- a human approval gate has authorised generation/publication as required by the implementation.

## Procedure

1. Load the approved structured data.
2. Preserve authoritative values exactly for identifiers, owners, RTO, RPO, application names, and dependency names.
3. Generate concise narrative for:
   - executive summary;
   - scope;
   - recovery strategy;
   - assumptions.
4. Generate ordered recovery procedure steps only from supplied facts and approved methodology.
5. List dependencies explicitly.
6. Return contact roles and names from authoritative data.
7. Do not invent telephone numbers, email addresses, suppliers, systems, or recovery steps.

## Output

Return JSON conforming to `generated-bcp.schema.json`.

A deterministic renderer maps those fields into the controlled Word/PDF template.

## Constraints

- No direct file write.
- No direct publication.
- No invented facts.
- If required information is missing, fail with a structured blocker rather than filling the gap with plausible prose.
