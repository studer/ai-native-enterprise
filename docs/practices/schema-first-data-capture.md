# Practice: Schema-First Data Capture

## Intent

Define stable data semantics before building forms, documents, or prompts.

## Workflow

1. Identify the decisions and downstream uses.
2. Define the authoritative fields.
3. Define types, constraints, relationships, and evidence.
4. Define conditional questions.
5. Create the user interface from the schema.
6. Validate on submission.
7. Store structured values.
8. Generate documents and dashboards from the stored data.

## AI's role

AI is useful for:

- proposing a schema;
- generating help text;
- personalising wording;
- asking follow-up questions;
- detecting inconsistencies;
- mapping legacy free text into structured fields;
- generating narrative outputs.

AI should not silently change the meaning of fields at runtime.

Material schema changes should follow normal change control.

## Dynamic forms

Dynamic behaviour belongs in metadata where possible.

Examples:

```text
show question if supplier_required == true
require evidence if criticality == "critical"
show cyber recovery section if technology_dependency == true
```

This makes the UI disposable and the business semantics durable.

## Migration from documents

For a document-heavy existing process:

1. identify repeated fields;
2. create structured schema;
3. use AI to extract old documents;
4. validate extracted values;
5. make structured records authoritative;
6. retain old files as historical evidence.
