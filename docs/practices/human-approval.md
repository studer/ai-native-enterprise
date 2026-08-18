# Practice: Risk-Based Human Approval

## Intent

Place humans where judgement, accountability, or irreversible impact warrants them.

## Example decision matrix

| Action | Default mode |
|---|---|
| Read authorised reference data | autonomous |
| Draft an email | autonomous |
| Save AI review finding | autonomous if reversible |
| Send routine reminder to assigned SME | autonomous after policy validation |
| Change approved RTO | human approval |
| Publish final continuity plan | human approval |
| Grant new system privilege | human approval / external control |
| Delete authoritative record | human approval or tightly controlled retention workflow |

## Approval design

Approval requests should contain:

- requested action;
- affected record/resource;
- AI recommendation;
- evidence or relevant facts;
- uncertainty;
- consequence;
- who initiated the action;
- skill version;
- expiry.

Approvers should not need to reconstruct the entire agent conversation.

## No self-approval

An agent must not satisfy its own approval requirement by generating an "approved" field.

Approval must come from an independent system or authorised human identity.
