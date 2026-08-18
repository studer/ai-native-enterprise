# Pilot Deployment Checklist

## Repository

- [ ] Review architecture principles.
- [ ] Approve the BCP questionnaire version.
- [ ] Approve the four BCP skills.
- [ ] Configure CODEOWNERS/rulesets for protected skill changes.
- [ ] Run repository validation.

## Power Platform environment

- [ ] Use a dedicated development environment.
- [ ] Create solution container.
- [ ] Create Dataverse tables.
- [ ] Create security roles.
- [ ] Create connection references.
- [ ] Create environment variables.
- [ ] Import only fictional/sample data first.

## Application

- [ ] Build one reusable assessment app.
- [ ] Implement conditional questions.
- [ ] Implement pre-populated fields.
- [ ] Validate assignment-level access.
- [ ] Validate submission rules.

## Agent and automation

- [ ] Configure agent/workload identities.
- [ ] Implement skill adapter.
- [ ] Implement campaign flow.
- [ ] Implement reminder flow.
- [ ] Implement review flow.
- [ ] Implement approval/generation flow.
- [ ] Add idempotency checks.
- [ ] Add failure/error states.
- [ ] Confirm no flow lets the agent approve its own output.

## Documents and analytics

- [ ] Create controlled Word template.
- [ ] Configure SharePoint library.
- [ ] Record artefact lineage.
- [ ] Build initial Power BI report.

## Security and quality

- [ ] Test SME cannot access another SME's assignment.
- [ ] Test prompt injection in free-text response.
- [ ] Test invalid AI JSON output fails safely.
- [ ] Test duplicate workflow execution.
- [ ] Test kill switch / disable path.
- [ ] Run representative review cases.
- [ ] Review logging for sensitive-content leakage.

## Pilot data

- [ ] Replace sample assignments only after access controls are validated.
- [ ] Use centrally approved unit/application/SME mappings.
- [ ] Do not place confidential internal methodology in the public repository.
