#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_STRINGS = ["price" + "waterhouse", "p" + "wc"]
REQUIRED_SKILL_SECTIONS = [r"^# [^\s].*$", r"^## Purpose[ \t]*$"]
errors = 0

def fail(message: str) -> None:
    global errors
    print(f"ERROR: {message}")
    errors += 1

def load_json(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)

def parse_skill(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"{path.relative_to(ROOT)}: missing YAML front matter")
        return None, text
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        fail(f"{path.relative_to(ROOT)}: invalid YAML front matter delimiter")
        return None, text
    try:
        front = yaml.safe_load(parts[0][4:])
    except yaml.YAMLError as exc:
        fail(f"{path.relative_to(ROOT)}: invalid YAML front matter ({exc.problem})")
        return None, parts[1]
    if not isinstance(front, dict):
        fail(f"{path.relative_to(ROOT)}: expected a mapping in YAML front matter")
        return None, parts[1]
    return front, parts[1]

def validate_skill_files():
    validator = Draft202012Validator(load_json(ROOT / "schemas/skill-frontmatter.schema.json"))
    seen = {}
    for path in sorted(ROOT.rglob("SKILL.md")):
        front, body = parse_skill(path)
        if front is None:
            continue
        problems = sorted(validator.iter_errors(front), key=lambda e: list(e.path))
        for err in problems:
            fail(f"{path.relative_to(ROOT)} front matter: {err.message}")
        if problems:
            continue
        skill_id = front.get("id")
        if skill_id:
            if skill_id in seen:
                fail(f"duplicate skill id {skill_id}: {seen[skill_id]} and {path.relative_to(ROOT)}")
            seen[skill_id] = path.relative_to(ROOT)
        for section in REQUIRED_SKILL_SECTIONS:
            if not re.search(section, body, re.MULTILINE):
                fail(f"{path.relative_to(ROOT)}: missing required section marker {section!r}")
        for contract in ("inputs", "outputs"):
            cfg = front.get(contract) or {}
            schema_ref = cfg.get("schema")
            if schema_ref and not (path.parent / schema_ref).resolve().is_file():
                fail(f"{path.relative_to(ROOT)}: missing {contract} schema {schema_ref}")

def validate_example_json():
    checks = [
        (ROOT / "examples/business-continuity/data/questionnaire.json", ROOT / "examples/business-continuity/data/questionnaire.schema.json"),
        (ROOT / "examples/business-continuity/data/sample-submission.json", ROOT / "examples/business-continuity/data/submission.schema.json"),
        (ROOT / "examples/business-continuity/data/sample-review.json", ROOT / "examples/business-continuity/data/review.schema.json"),
    ]
    for data_path, schema_path in checks:
        validator = Draft202012Validator(load_json(schema_path), format_checker=FormatChecker())
        for err in sorted(validator.iter_errors(load_json(data_path)), key=lambda e: list(e.path)):
            fail(f"{data_path.relative_to(ROOT)}: {err.message}")

def validate_forbidden_strings():
    text_suffixes = {".md", ".json", ".yaml", ".yml", ".py", ".txt"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in text_suffixes or ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        for forbidden in FORBIDDEN_STRINGS:
            hit = re.search(rf"(?<![a-z0-9]){re.escape(forbidden)}(?![a-z0-9])", text) if len(forbidden) <= 4 else forbidden in text
            if hit:
                fail(f"{path.relative_to(ROOT)} contains forbidden organisation-specific string: {forbidden}")

def main() -> int:
    global errors
    errors = 0
    validate_skill_files()
    validate_example_json()
    validate_forbidden_strings()
    if errors:
        print(f"\nValidation failed with {errors} error(s).")
        return 1
    print("Repository validation passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
