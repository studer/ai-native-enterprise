# Power Apps Plans Bootstrap Prompt

Use this as a starting prompt for Power Apps Plans or an equivalent AI-assisted Power Platform maker experience.

> Build a business continuity planning pilot for four business units. Each unit has one centrally assigned application or service and one assigned subject-matter expert.
>
> Use Microsoft Dataverse as the authoritative operational data store.
>
> Create tables for Campaign, Assignment, Question, Response, Finding, Artefact, and optionally AI Skill Release. The Assignment must contain the centrally selected unit, application, SME, status, due date, and campaign. SMEs must not be able to change the centrally assigned application.
>
> Create one reusable Power Apps assessment application. It must show the signed-in SME only the assignments they are authorised to access. It must render questions dynamically from the Question table, save answers to the Response table, support required questions and conditional visibility, show pre-populated values for confirmation, show progress, and display AI review findings requiring clarification.
>
> Create deterministic workflows for:
>
> 1. starting an approved campaign and notifying assigned SMEs;
> 2. sending reminders for incomplete assignments based on due date and reminder history;
> 3. reviewing a submitted assessment by calling an AI skill adapter and saving validated structured findings;
> 4. human approval and generation of a controlled Word/PDF continuity-plan artefact.
>
> Do not make the language model the system of record for whether an email was sent, an approval occurred, or a record changed. Power Automate must execute and record those side effects.
>
> Create a Copilot Studio agent that can start an approved campaign, report campaign status, request a review, prepare reminders, and generate final content through bounded tools/workflows.
>
> The business-continuity methodology and AI skill instructions are version-controlled outside Power Platform. The runtime must load or synchronise approved skill releases rather than duplicating business logic across many prompts.
>
> Use role-based security so SMEs can access only their own assignments and responses, BCP managers can manage all pilot records and approvals, and automation identities receive only the permissions required by their flows.
>
> Create a Power BI report over Dataverse showing assignment status, completion, overdue items, findings by severity/category, RTO, supplier dependencies, last test dates, and time to approval.
>
> Keep the solution small, reusable, and suitable for a four-assignment pilot. Use environment variables and connection references rather than hard-coded environment-specific values.
