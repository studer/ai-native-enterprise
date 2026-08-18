# Contributing

Contributions are welcome.

## Principles

Changes should preserve the separation between:

- vendor-neutral architecture;
- product-specific implementation;
- skills;
- triggers and workflows;
- structured source data;
- generated artefacts.

## Proposing a new principle

Explain:

1. the architectural problem;
2. the proposed principle;
3. how it can be tested;
4. trade-offs;
5. whether it changes existing decisions.

## Proposing or changing a skill

Include:

- updated `SKILL.md`;
- updated schemas if needed;
- at least one evaluation or example case for material behaviour changes;
- rationale for risk/approval changes.

## Validation

Run:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_repository.py
```

## Product-specific contributions

Place vendor-specific content under `implementations/`.

Do not change the core principles merely to match a limitation of one product.
