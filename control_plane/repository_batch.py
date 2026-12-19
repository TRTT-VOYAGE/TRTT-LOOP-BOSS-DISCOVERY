"""Fail-closed validation for T-41 public repository batches (stdlib only)."""
from __future__ import annotations
import re
from typing import Any

REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
SHA = re.compile(r"^[0-9a-f]{40}$")
ALLOWED_LANES = {"FIRST_PARTY", "FORK", "OTHER_UNRESOLVED"}
ALLOWED_TARGET = {"PLANNED", "INSPECTED", "ADMITTED", "IN_PROGRESS", "PASS", "PARTIAL", "BLOCKED", "FAIL"}


def validate_batch(batch: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if not isinstance(batch, dict):
        return ["batch must be an object"]
    if batch.get("schema_version") != "1.0.0":
        errors.append("schema_version must be 1.0.0")
    batch_id = batch.get("batch_id")
    if not isinstance(batch_id, str) or not re.fullmatch(r"TRTT-BATCH-[A-Z0-9-]+", batch_id):
        errors.append("batch_id must use TRTT-BATCH-* format")
    if not isinstance(batch.get("batch_sequence"), int) or batch["batch_sequence"] < 1:
        errors.append("batch_sequence must be a positive integer")
    targets = batch.get("targets")
    if not isinstance(targets, list) or not 1 <= len(targets) <= 10:
        return errors + ["targets must contain 1 to 10 repositories"]
    if batch.get("batch_size") != len(targets):
        errors.append("batch_size must equal the number of targets")
    if not isinstance(batch.get("inventory_snapshot"), str) or not batch["inventory_snapshot"].strip():
        errors.append("inventory_snapshot is required")
    if batch.get("status") not in {"PLANNED", "PARTIAL", "BLOCKED", "PASS", "FAIL"}:
        errors.append("invalid batch status")
    seen: set[str] = set()
    for index, target in enumerate(targets):
        prefix = f"targets[{index}]"
        if not isinstance(target, dict):
            errors.append(f"{prefix} must be an object")
            continue
        name = target.get("repository")
        if not isinstance(name, str) or not REPO.fullmatch(name):
            errors.append(f"{prefix}.repository must be canonical owner/name")
        elif name.casefold() in seen:
            errors.append(f"duplicate repository: {name}")
        else:
            seen.add(name.casefold())
        if target.get("visibility") != "PUBLIC":
            errors.append(f"{prefix} must be PUBLIC; private targets are excluded")
        if not isinstance(target.get("repository_id"), int) or target["repository_id"] < 1:
            errors.append(f"{prefix}.repository_id must be a positive integer")
        if not isinstance(target.get("default_branch"), str) or not target["default_branch"].strip():
            errors.append(f"{prefix}.default_branch is required")
        if not isinstance(target.get("head_sha"), str) or not SHA.fullmatch(target["head_sha"]):
            errors.append(f"{prefix}.head_sha must be a full lowercase commit SHA")
        lane = target.get("portfolio_lane")
        if lane not in ALLOWED_LANES:
            errors.append(f"{prefix}.portfolio_lane is invalid")
        if lane == "FORK" and not target.get("fork_parent"):
            errors.append(f"{prefix}.fork_parent is required for forks")
        if lane != "FORK" and target.get("fork_parent") not in (None, ""):
            errors.append(f"{prefix}.fork_parent is only valid for forks")
        if target.get("license") in (None, "", "UNKNOWN"):
            errors.append(f"{prefix}.license must be verified; UNKNOWN blocks admission")
        if not isinstance(target.get("dependencies"), list):
            errors.append(f"{prefix}.dependencies must be a list")
        if target.get("status") not in ALLOWED_TARGET:
            errors.append(f"{prefix}.status is invalid")
        if target.get("status") in {"ADMITTED", "IN_PROGRESS", "PASS"}:
            if target.get("checks_status") != "PASS":
                errors.append(f"{prefix} cannot advance without passing checks")
        if target.get("status") == "PASS":
            if not target.get("pr_url") or not target.get("owner_review_ref") or not target.get("merge_delegation_ref") or not target.get("merge_sha") or target.get("readback_status") != "PASS":
                errors.append(f"{prefix} PASS requires PR, Owner review, exact delegation, merge SHA, and read-back")
    return errors


def batch_status(batch: dict[str, Any]) -> str:
    errors = validate_batch(batch)
    if errors:
        return "BLOCKED"
    states = [target["status"] for target in batch["targets"]]
    if all(state == "PASS" for state in states):
        return "PASS"
    if any(state in {"FAIL", "BLOCKED"} for state in states):
        return "BLOCKED"
    if any(state in {"PARTIAL", "IN_PROGRESS", "ADMITTED"} for state in states):
        return "PARTIAL"
    return "PLANNED"
