"""Validate signal records against ``docs/schema/signal-record.schema.json`` (stdlib only).

Supports only the keywords the schema uses; ``ENFORCED`` lists them, and a test fails when the
schema starts using one the validator would ignore.
"""
from __future__ import annotations

import re
from datetime import date

ENFORCED = {"type", "minLength", "format", "pattern", "enum"}


def _is_date(value: str) -> bool:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _check(key: str, value: object, spec: dict) -> list[str]:
    if "enum" in spec:
        return [] if value in spec["enum"] else [f"{key}: {value!r} not in {spec['enum']}"]
    if spec.get("type") == "string" and not isinstance(value, str):
        return [f"{key}: not a string"]
    problems = []
    if len(value) < spec.get("minLength", 0):
        problems.append(f"{key}: empty")
    if spec.get("format") == "date" and not _is_date(value):
        problems.append(f"{key}: not a YYYY-MM-DD date: {value!r}")
    # Reason: Python's $ also matches before a final "\n"; ECMA-262's $, which JSON Schema uses, does not.
    if "pattern" in spec and (value.endswith("\n") or not re.search(spec["pattern"], value)):
        problems.append(f"{key}: does not match {spec['pattern']}: {value!r}")
    return problems


def validate(record: object, schema: dict) -> list[str]:
    """Problems in one record; empty when it is valid."""
    if not isinstance(record, dict):
        return ["record: not an object"]
    props = schema["properties"]
    problems = [f"{k}: missing" for k in schema["required"] if k not in record]
    problems += [f"{k}: unknown key" for k in record if k not in props]
    for key, value in record.items():
        if key in props:
            problems += _check(key, value, props[key])
    return problems
