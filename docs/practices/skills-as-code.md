# Practice: Skills as Code

## Intent

Capture repeatable organisational know-how in a form that can be reviewed, versioned, evaluated, and reused by different agents and runtimes.

## Minimum skill quality bar

A production skill should answer:

- What capability does this perform?
- Who owns it?
- What are the valid inputs?
- What output is expected?
- Which rules are mandatory?
- Which tools may be used?
- Does it request side effects?
- Which cases require escalation?
- How is the skill tested?
- What changed from the previous version?

## Repository workflow

Recommended:

```text
issue/change request
    -> branch
    -> edit SKILL.md/schema/tests
    -> automated validation
    -> domain review
    -> security/technical review where needed
    -> merge
    -> release/promotion
```

## Skill versioning

Use semantic versioning as a practical convention:

- PATCH: wording or examples that should not change intended behaviour;
- MINOR: new compatible capability or rule;
- MAJOR: contract or decision logic changes that can alter downstream behaviour materially.

The runtime should record the exact skill version used.

## Skill ownership

Use CODEOWNERS or equivalent controls for high-impact skills.

Ownership should map to domain accountability, not merely whoever knows how the repository works.

## Avoid giant skills

Prefer composable capabilities.

Better:

```text
business-continuity.start-campaign
business-continuity.review-bcp
business-continuity.generate-bcp
business-continuity.remind-owner
```

Worse:

```text
business-continuity.do-everything
```

Smaller skills are easier to test, authorise, and reuse.
