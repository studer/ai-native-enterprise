# Microsoft Power Platform Reference Implementation

This implementation maps the vendor-neutral architecture to a Microsoft-centric enterprise stack.

It is intentionally separated from the core architecture.

## Component mapping

| Architecture capability | Microsoft reference component |
|---|---|
| Skill source of truth | GitHub Enterprise |
| Identity | Microsoft Entra ID / Entra Agent ID where appropriate |
| Structured operational data | Microsoft Dataverse |
| SME interface | Power Apps |
| Durable workflows | Power Automate / Copilot Studio workflows |
| Conversational agent | Microsoft Copilot Studio |
| Tool integration | Power Platform connectors, APIs, MCP, Azure Functions |
| Document store | SharePoint |
| Controlled Word generation | Word Online (Business) connector / approved renderer |
| Analytics | Power BI |
| Approval | Power Automate approvals or equivalent governed approval flow |

## Important implementation rule

**GitHub is the source of truth for skill logic and schema artefacts. Power Platform is the runtime and business application layer.**

Do not silently duplicate the authoritative skill text across many Copilot prompts and flow actions.

## Two practical skill-adapter patterns

### Pattern A: synchronised skill catalogue

On approved skill release:

```text
GitHub main/tag
 -> CI or controlled sync
 -> Dataverse AI Skill table
 -> Copilot / flow loads approved skill version
```

Store:

- skill ID;
- version;
- content hash;
- Markdown content or approved compiled form;
- status;
- release commit/tag.

This is simple for a low-code pilot.

### Pattern B: runtime skill service

```text
Agent / workflow
 -> Skill service (Azure Function or API)
 -> approved GitHub ref
 -> load SKILL.md + declared references
 -> validate input
 -> call configured model/runtime
 -> validate output
 -> return structured result
```

This is cleaner for larger-scale production because skill loading, model invocation, schema validation, and telemetry can be centralised.

## Pilot topology

```mermaid
flowchart LR
    GH[GitHub Enterprise<br/>skills + schemas] --> Sync[Skill adapter]
    Sync --> CS[Copilot Studio]
    Sync --> PA[Power Automate]

    SME[SME] --> APP[Power Apps]
    APP --> DV[Dataverse]

    CS --> PA
    PA --> DV
    PA --> OUT[Outlook / Teams]
    PA --> SP[SharePoint / Word]
    DV --> PBI[Power BI]

    ENTRA[Microsoft Entra] --- CS
    ENTRA --- PA
    ENTRA --- APP
```

## Build order

1. Create a dedicated development Power Platform environment.
2. Create the Dataverse tables in [`dataverse.md`](dataverse.md).
3. Import the fictional four assignments.
4. Create the assessment app from [`power-apps.md`](power-apps.md).
5. Create the four flows in [`power-automate.md`](power-automate.md).
6. Create the Copilot Studio agent and skill adapter described in [`copilot-studio.md`](copilot-studio.md).
7. Configure Word/SharePoint generation.
8. Create a simple Power BI report.
9. Run the sample review cases.
10. Only then replace fictional data with approved internal pilot data.

## AI-assisted bootstrap

[`plan-designer-prompt.md`](plan-designer-prompt.md) contains a prompt suitable for bootstrapping a Power Platform solution using Power Apps Plans or a comparable AI-assisted maker experience.

Treat generated components as starter material. Review table security, flows, connectors, environment variables, and agent permissions before use.
