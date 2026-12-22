"""Fail-closed admission contract for newly authorized, bounded PR batches.

This module validates data only. It does not access GitHub, create branches,
dispatch workflows, write statuses, merge pull requests or deploy artifacts.
"""
from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any

SCHEMA_VERSION = "1.0.0"
REQUIRED_WORKFLOWS = (
    "GUP Spider Web Quality Gates",
    "Master Trigger Partitioner",
    "Child PR SHA Integrity",
)
_SHA = re.compile(r"^[0-9a-f]{40}$")
_REPOSITORY = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
_BATCH_ID = re.compile(r"^FRESH-[A-Z0-9][A-Z0-9-]{2,47}$")
_BRANCH = re.compile(r"^[A-Za-z0-9._/-]{1,120}$")
_GITHUB_AUTH_REF = re.compile(
    r"^https://github\\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/(pull|issues)/[1-9][0-9]*$"
)


def _timestamp(value: Any, label: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be an ISO-8601 timestamp")
    try:
        parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{label} must be an ISO-8601 timestamp") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"{label} must include a timezone")
    return parsed.astimezone(timezone.utc)


def validate_fresh_batch(
    manifest: dict[str, Any],
    runtime_repository: str,
    *,
    now: datetime | None = None,
) -> bool:
    """Validate a new Owner-authorized batch without performing any I/O.

    The caller must supply the actual runtime repository identity. An old
    repository name, expired authorization, retired state, private-data flag,
    duplicate PR, malformed SHA, or unsafe execution policy is rejected.
    """
    if not isinstance(manifest, dict):
        raise ValueError("manifest must be an object")
    if manifest.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("unsupported batch schema version")
    batch_id = manifest.get("batch_id")
    if not isinstance(batch_id, str) or not _BATCH_ID.fullmatch(batch_id):
        raise ValueError("batch_id must use the FRESH-... namespace")
    if manifest.get("status") != "ACTIVE":
        raise ValueError("batch must be ACTIVE")
    if manifest.get("owner_batch_authorized") is not True:
        raise ValueError("explicit Owner authorization is required")
    if manifest.get("authorized_by") != "ABU TAHER":
        raise ValueError("authorized_by must identify the Human Owner")
    auth_ref = manifest.get("authorization_ref")
    if not isinstance(auth_ref, str) or not _GITHUB_AUTH_REF.fullmatch(auth_ref):
        raise ValueError("authorization_ref must point to a public GitHub PR or issue")

    repository = manifest.get("repository")
    if not isinstance(repository, str) or not _REPOSITORY.fullmatch(repository):
        raise ValueError("repository must be canonical owner/name")
    if not isinstance(runtime_repository, str) or repository != runtime_repository:
        raise ValueError("manifest repository does not match the runtime repository")

    authorized_at = _timestamp(manifest.get("authorized_at"), "authorized_at")
    expires_at = _timestamp(manifest.get("expires_at"), "expires_at")
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None or current.utcoffset() is None:
        raise ValueError("now must be timezone-aware")
    current = current.astimezone(timezone.utc)
    if expires_at <= authorized_at:
        raise ValueError("expires_at must be later than authorized_at")
    if expires_at <= current:
        raise ValueError("Owner authorization has expired")
    if authorized_at > current:
        raise ValueError("authorized_at cannot be in the future")

    if manifest.get("target_base") != "main":
        raise ValueError("only main is an allowed target base")
    if manifest.get("merge_method") != "squash":
        raise ValueError("only squash merge is allowed")
    if manifest.get("private_repository_data_included") is not False:
        raise ValueError("private repository data must remain excluded")
    if manifest.get("required_workflows") != list(REQUIRED_WORKFLOWS):
        raise ValueError("required workflow set mismatch")

    policy = manifest.get("execution_policy")
    if not isinstance(policy, dict):
        raise ValueError("execution_policy must be an object")
    if policy.get("merge_authorized") is not True:
        raise ValueError("batch must explicitly authorize PR merges")
    for key in ("force_push", "branch_deletion", "cross_repository_writes", "deployment"):
        if policy.get(key) is not False:
            raise ValueError(f"execution_policy.{key} must be false")

    entries = manifest.get("prs")
    if not isinstance(entries, list) or not 1 <= len(entries) <= 25:
        raise ValueError("prs must contain between 1 and 25 bounded entries")
    numbers: set[int] = set()
    branches: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("each PR entry must be an object")
        number = entry.get("number")
        branch = entry.get("branch")
        sha = entry.get("head_sha")
        if isinstance(number, bool) or not isinstance(number, int) or number <= 0 or number in numbers:
            raise ValueError("PR numbers must be positive and unique")
        if not isinstance(branch, str) or not _BRANCH.fullmatch(branch) or branch == "main":
            raise ValueError("PR branch must be a valid non-main branch")
        if branch in branches:
            raise ValueError("PR branches must be unique")
        if not isinstance(sha, str) or not _SHA.fullmatch(sha):
            raise ValueError("each PR requires an exact 40-character lowercase head SHA")
        numbers.add(number)
        branches.add(branch)
    return True
