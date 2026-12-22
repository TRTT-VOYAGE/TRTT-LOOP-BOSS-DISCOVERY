"""Offline append-only event ledger for Discovery's first self-build loop.

This module validates caller-supplied events and an optional local JSONL ledger.
It performs no network, GitHub API, workflow, cross-repository, or production
operations. SHA-256 chaining is tamper-evident when independently re-verified;
it is not cryptographic immutability or authenticated provenance.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable, Mapping

OUTCOMES = {"SUCCESS", "PARTIAL", "FAILED", "BLOCKED", "NO_CHANGE", "RECOVERY"}
EVIDENCE = {"PASS", "FAIL", "NOT TESTED", "NOT VERIFIED", "TODO", "BLOCKED"}
REQUIRED = {
    "event_id", "event_type", "schema_version", "observed_at",
    "source_repository", "source_ref", "work_item_id", "attempt_id",
    "idempotency_key", "parent_event_id", "previous_record_digest",
    "outcome", "evidence_status", "stair_id", "parent_stair_id",
    "node_refs", "edge_refs", "blocker", "next_action",
}
OPTIONAL = {"progress_delta", "progress_metric", "owner_approval_ref"}
HEX = set("0123456789abcdef")


class EventLedgerError(ValueError):
    """Raised when an event or existing ledger violates the append contract."""


def _canonical(value: Mapping[str, Any]) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def _digest(value: Mapping[str, Any]) -> str:
    return hashlib.sha256(_canonical(value)).hexdigest()


def _is_digest(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 64 and set(value) <= HEX


def _timestamp(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def validate_event(event: Mapping[str, Any]) -> None:
    if not isinstance(event, Mapping):
        raise EventLedgerError("event must be an object")
    keys = set(event)
    missing = REQUIRED - keys
    extra = keys - REQUIRED - OPTIONAL - {"record_digest"}
    if missing:
        raise EventLedgerError(f"missing fields: {', '.join(sorted(missing))}")
    if extra:
        raise EventLedgerError(f"unsupported fields: {', '.join(sorted(extra))}")
    for field in ("event_id", "event_type", "work_item_id", "attempt_id", "idempotency_key", "stair_id", "next_action"):
        if not isinstance(event[field], str) or not event[field].strip():
            raise EventLedgerError(f"{field} must be a non-empty string")
    if event["schema_version"] != "1.0.0":
        raise EventLedgerError("unsupported schema_version")
    if not _timestamp(event["observed_at"]):
        raise EventLedgerError("observed_at must be timezone-aware ISO-8601")
    repository = event["source_repository"]
    if not isinstance(repository, str) or repository.count("/") != 1 or any(not part for part in repository.split("/")):
        raise EventLedgerError("source_repository must be a public owner/repository identity")
    if not isinstance(event["source_ref"], str) or not event["source_ref"].strip():
        raise EventLedgerError("source_ref must identify the source evidence")
    if event["outcome"] not in OUTCOMES:
        raise EventLedgerError("unsupported outcome")
    if event["evidence_status"] not in EVIDENCE:
        raise EventLedgerError("unsupported evidence_status")
    if event["previous_record_digest"] is not None and not _is_digest(event["previous_record_digest"]):
        raise EventLedgerError("previous_record_digest must be null or lowercase SHA-256")
    for field in ("parent_event_id", "parent_stair_id", "blocker", "owner_approval_ref"):
        if field in event and event[field] is not None and not isinstance(event[field], str):
            raise EventLedgerError(f"{field} must be a string or null")
    for field in ("node_refs", "edge_refs"):
        if not isinstance(event[field], list) or any(not isinstance(item, str) or not item for item in event[field]):
            raise EventLedgerError(f"{field} must be an array of non-empty strings")
    if "progress_delta" in event or "progress_metric" in event:
        if "progress_delta" not in event or "progress_metric" not in event:
            raise EventLedgerError("progress_delta and progress_metric must be supplied together")
        if not isinstance(event["progress_delta"], (int, float)) or isinstance(event["progress_delta"], bool):
            raise EventLedgerError("progress_delta must be numeric")
        if not isinstance(event["progress_metric"], str) or not event["progress_metric"].strip():
            raise EventLedgerError("progress_metric must explain the measurement")


def seal_event(event: Mapping[str, Any], previous_digest: str | None) -> dict[str, Any]:
    """Validate and seal a new event against the preceding record digest."""
    candidate = dict(event)
    candidate["previous_record_digest"] = previous_digest
    candidate.pop("record_digest", None)
    validate_event(candidate)
    candidate["record_digest"] = _digest(candidate)
    return candidate


def verify_chain(records: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Verify record digests, predecessor links, and unique idempotency keys."""
    previous = None
    ids: set[str] = set()
    keys: set[str] = set()
    count = 0
    for index, record in enumerate(records):
        validate_event(record)
        if record.get("previous_record_digest") != previous:
            raise EventLedgerError(f"record {index} has an invalid predecessor link")
        declared = record.get("record_digest")
        unsigned = dict(record)
        unsigned.pop("record_digest", None)
        if not _is_digest(declared) or declared != _digest(unsigned):
            raise EventLedgerError(f"record {index} digest mismatch")
        if record["event_id"] in ids:
            raise EventLedgerError(f"duplicate event_id at record {index}")
        if record["idempotency_key"] in keys:
            raise EventLedgerError(f"duplicate idempotency_key at record {index}")
        ids.add(record["event_id"])
        keys.add(record["idempotency_key"])
        previous = declared
        count += 1
    return {"valid": True, "record_count": count, "head_digest": previous}


def append_event(records: Iterable[Mapping[str, Any]], event: Mapping[str, Any]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Return a new ledger snapshot; duplicate delivery is a no-op."""
    current = [dict(record) for record in records]
    state = verify_chain(current)
    validate_event({**dict(event), "previous_record_digest": state["head_digest"]})
    key = event["idempotency_key"]
    if any(record["idempotency_key"] == key for record in current):
        return current, {"result": "DUPLICATE_NO_APPEND", "record_count": len(current), "head_digest": state["head_digest"]}
    sealed = seal_event(event, state["head_digest"])
    if any(record["event_id"] == sealed["event_id"] for record in current):
        raise EventLedgerError("event_id already exists with a different idempotency key")
    updated = current + [sealed]
    return updated, {"result": "APPENDED", "record_count": len(updated), "head_digest": sealed["record_digest"]}


def append_jsonl(path: str | Path, event: Mapping[str, Any]) -> dict[str, Any]:
    """Append one event to a local JSONL file without rewriting prior bytes.

    The caller must serialize concurrent writers. Existing content is fully
    verified before append. This is a local file operation, not a remote sync.
    """
    target = Path(path)
    if target.exists():
        raw = target.read_text(encoding="utf-8")
        if raw and not raw.endswith("\n"):
            raise EventLedgerError("existing JSONL ledger must end with a newline")
        records = [json.loads(line) for line in raw.splitlines() if line.strip()]
    else:
        records = []
    updated, result = append_event(records, event)
    if result["result"] == "DUPLICATE_NO_APPEND":
        return result
    line = _canonical(updated[-1]).decode("utf-8") + "\n"
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8", newline="") as stream:
        stream.write(line)
        stream.flush()
    return result
