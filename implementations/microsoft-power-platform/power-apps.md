# Power Apps Assessment

## Design goal

Build **one** reusable application, not one form per business unit.

The app should render the assessment from the `BCP Question` table and store answers in `BCP Response`.

## Core screens

### My assignments

Show only assignments visible to the signed-in user.

Fields:

- campaign;
- unit;
- application;
- due date;
- status;
- progress.

### Assessment

For the selected assignment:

1. load the approved questionnaire version;
2. load existing responses;
3. render sections/questions;
4. evaluate `show_if` conditions;
5. validate required values;
6. show source/pre-population indicator;
7. save incrementally.

### Review findings

Show:

- finding severity;
- title;
- rationale;
- related questions;
- requested clarification;
- SME response;
- resolution status.

### Submit

Before submission:

- validate required visible questions;
- show unresolved validation errors;
- require explicit SME confirmation;
- update assignment state;
- trigger deterministic review workflow.

## Pre-population

Populate known fields from master data or assignment data.

Display clearly:

```text
Application: LedgerCore
Source: central assignment
[Confirm]
```

Do not make the SME type the value again.

## Conditional question example

Pseudo-logic:

```text
DEP-004 visible when DEP-003 == true
DEP-005 visible when DEP-003 == true
REC-004 visible when REC-003 == true
```

In a scalable implementation, parse the condition metadata rather than hard-coding each question ID in the app.

## UX principle

The app should feel like a guided assessment, not a database editor.

Use:

- clear section progress;
- contextual help;
- autosave;
- inline validation;
- concise AI findings;
- clear distinction between source facts and SME-entered assertions.
