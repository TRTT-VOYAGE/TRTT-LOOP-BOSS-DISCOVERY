"""Strict offline validation for the KING-NPU public pilot manifest."""
from __future__ import annotations

import re
from typing import Any

_SCOPE = "public_pilot_only"
_NAME = re.compile(r"^[A-Za-z0-9_.-]+$")
_RESERVED = {".", ".."}


def validate_public_pilot_manifest(manifest: Any) -> list[str]:
    """Return deterministic validation errors; an empty list means valid."""
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["manifest must be an object"]
    if manifest.get("scope") != _SCOPE:
        errors.append("manifest scope must be public_pilot_only")
    repositories = manifest.get("repositories")
    if not isinstance(repositories, list) or not repositories:
        errors.append("manifest repositories must be a non-empty array")
        return errors

    seen: set[str] = set()
    for index, record in enumerate(repositories):
        prefix = f"repositories[{index}]"
        if not isinstance(record, dict):
            errors.append(f"{prefix} must be an object")
            continue
        name = record.get("full_name")
        valid_name = (
            isinstance(name, str)
            and name.count("/") == 1
            and all(part and part not in _RESERVED and _NAME.fullmatch(part)
                    for part in name.split("/"))
        )
        if not valid_name:
            errors.append(f"{prefix}.full_name must be a valid owner/repository name")
        else:
            canonical = name.casefold()
            if canonical in seen:
                errors.append(f"{prefix}.full_name duplicates an earlier repository")
            seen.add(canonical)
        if record.get("visibility") != "public":
            errors.append(f"{prefix}.visibility must be public")
        if record.get("archived") is not False:
            errors.append(f"{prefix}.archived must be false")
    return errors
