# Dataverse Model

The low-code pilot can use the following tables.

## `BCP Campaign`

| Column | Type | Notes |
|---|---|---|
| Campaign ID | text / alternate key | stable identifier |
| Name | text | human-readable |
| Questionnaire Version | text | approved version |
| Start Date | date | |
| Deadline | date | |
| Status | choice | draft, approved, active, closed |
| Skill Release | text | release/tag/commit |

## `BCP Assignment`

| Column | Type | Notes |
|---|---|---|
| Assignment ID | text / alternate key | stable identifier |
| Campaign | lookup | BCP Campaign |
| Unit | text or lookup | centrally selected |
| Application | text or lookup | centrally selected |
| SME | user / lookup | assigned person |
| Status | choice | assigned, in progress, submitted, review, approved |
| Due Date | date | |
| Current Review Version | integer | |

## `BCP Question`

| Column | Type |
|---|---|
| Question ID | text |
| Questionnaire Version | text |
| Section | text |
| Label | text |
| Type | choice |
| Required | yes/no |
| Help Text | multiline |
| Choices JSON | multiline |
| Show If JSON | multiline |
| Validation JSON | multiline |
| Sort Order | integer |

For a production design, consider normalising complex metadata rather than storing arbitrary JSON if Power Apps needs to query it frequently.

## `BCP Response`

| Column | Type |
|---|---|
| Assignment | lookup |
| Question | lookup |
| Value Text | multiline |
| Value Number | decimal |
| Value Boolean | yes/no |
| Value JSON | multiline |
| Confirmed | yes/no |
| Source | choice: master data, SME, AI-derived |
| Updated By | user |
| Updated At | datetime |

Use one canonical representation per question type.

## `BCP Finding`

| Column | Type |
|---|---|
| Finding ID | text |
| Assignment | lookup |
| Review Version | integer |
| Category | text |
| Severity | choice |
| Title | text |
| Rationale | multiline |
| Related Questions | multiline/relationship |
| Requires Response | yes/no |
| Suggested Question | multiline |
| SME Response | multiline |
| Status | choice |
| Accepted By | user |
| Accepted At | datetime |

## `BCP Artefact`

| Column | Type |
|---|---|
| Artefact ID | text |
| Assignment | lookup |
| Artefact Version | integer |
| Skill Version | text |
| Template Version | text |
| Document URL | URL |
| Generated At | datetime |
| Approval Status | choice |
| Approved By | user |
| Approved At | datetime |

## `AI Skill Release` (optional adapter table)

| Column | Type |
|---|---|
| Skill ID | text |
| Version | text |
| Git Commit | text |
| Content Hash | text |
| Content | multiline |
| Status | choice |
| Released At | datetime |

## Security model

Suggested roles:

### BCP SME

- read assigned campaign metadata;
- read questions;
- read/write responses for own assignments;
- read/respond to findings for own assignments;
- no approval privilege.

### BCP Manager

- read all campaign records;
- manage assignments;
- review findings;
- approve/return plans;
- generate final artefacts.

### BCP Automation

- only permissions required by flows;
- separate identity from human makers;
- no interactive login.

### BCP Agent

- read only the data required for the relevant skill;
- create findings if the tool contract allows it;
- no ability to approve its own plan.
