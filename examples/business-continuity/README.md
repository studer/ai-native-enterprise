# Business Continuity Reference Example

This example demonstrates the architecture with a deliberately small pilot:

- 4 fictional business units;
- 4 centrally selected applications;
- 4 SMEs;
- 1 shared questionnaire;
- structured submissions;
- AI review;
- deterministic reminders and approvals;
- generated continuity-plan documents;
- dashboard-ready data.

It is not a complete BCP methodology and should be adapted to local business, regulatory, legal, and resilience requirements.

## End-to-end process

```mermaid
sequenceDiagram
    participant BC as BC Manager
    participant Agent as AI Agent
    participant Flow as Workflow
    participant App as Dynamic Assessment
    participant SME as SME
    participant DB as Structured Store
    participant Render as Document Renderer

    BC->>Agent: Start approved campaign
    Agent->>Flow: Structured campaign plan
    Flow->>DB: Create four assignments
    Flow->>SME: Send personalised links
    SME->>App: Review pre-populated data
    SME->>App: Complete assessment
    App->>DB: Save structured answers
    SME->>Flow: Submit
    Flow->>Agent: Review submission
    Agent->>DB: Structured findings
    Flow->>SME: Request clarifications
    SME->>App: Resolve findings
    BC->>Flow: Approve final record
    Flow->>Agent: Generate content blocks
    Agent->>Render: Validated structured content
    Render->>DB: Save artefact metadata
```

## Data files

- `data/questionnaire.json`: 25 sample questions.
- `data/questionnaire.schema.json`: schema for the questionnaire definition.
- `data/submission.schema.json`: submission contract.
- `data/review.schema.json`: AI review output contract.
- `data/generated-bcp.schema.json`: document content contract.
- `data/sample-assignments.json`: four fictional assignments.
- `data/sample-submission.json`: deliberately imperfect sample.
- `data/sample-review.json`: expected style of review output.

## Skills

- `start-campaign`: prepares campaign execution.
- `review-bcp`: checks the submitted assessment.
- `generate-bcp`: creates controlled narrative content blocks.
- `remind-owner`: drafts contextual reminders.

## Suggested pilot success criteria

Track:

- completion rate;
- average number of fields pre-populated;
- SME time spent;
- number and quality of AI findings;
- human override rate;
- invalid AI structured outputs;
- reminder delivery success;
- time from assignment to approval;
- ability to regenerate the final document from structured data.

## Important architectural test

Change one question in `questionnaire.json`, validate the repository, and update the dynamic app without redesigning four separate forms.

Then modify a review rule in `review-bcp/SKILL.md`, run the evaluation cases, and promote the new version.

Those two changes demonstrate why schema-driven interfaces and skills-as-code matter.
