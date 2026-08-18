# Document Generation and Analytics

## Word / SharePoint

Use a controlled Word template with named content controls.

Recommended pattern:

```text
approved Dataverse record
 -> generate-bcp skill
 -> validated content JSON
 -> Word template population
 -> SharePoint document library
 -> optional PDF conversion
 -> BCP Artefact record
```

The template controls:

- branding;
- headings;
- standard legal/records text;
- stable field placement.

The AI controls approved narrative content blocks.

Do not ask the AI to invent document structure on every run.

## Power BI

Build the initial report directly from Dataverse.

Useful pilot metrics:

- assignments by status;
- completion percentage;
- overdue assignments;
- findings by severity/category;
- average findings per submission;
- RTO distribution;
- applications with supplier dependencies;
- applications without compatible supplier recovery;
- time from assignment to approval;
- last test date;
- unresolved test actions.

The dashboard demonstrates the benefit of structured data: no AI extraction step is required to calculate these metrics.
