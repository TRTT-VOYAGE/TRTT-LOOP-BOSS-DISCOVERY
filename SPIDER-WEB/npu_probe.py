#!/usr/bin/env python3
"""Read-only KING-NPU repository and latest-commit metadata probe."""
from __future__ import annotations

import argparse
import importlib.util
from datetime import datetime
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

DEFAULT_MANIFEST = Path(__file__).with_name("pilot-manifest.json")
API_HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "TRTT-VOYAGE-KING-NPU-Probe",
    "X-GitHub-Api-Version": "2022-11-28",
}


def _get_json(url: str) -> tuple[Any, int]:
    request = urllib.request.Request(url, headers=API_HEADERS, method="GET")
    with urllib.request.urlopen(request, timeout=15) as response:
        payload = json.loads(response.read().decode("utf-8"))
        return payload, response.status


def _api_error(full_name: str, exc: Exception, *, commit: bool = False) -> dict[str, Any]:
    prefix = "COMMIT_API" if commit else "API"
    if isinstance(exc, urllib.error.HTTPError):
        return {
            "repository": full_name,
            "status": f"{prefix}_HTTP_ERROR",
            "http_status": exc.code,
        }
    return {
        "repository": full_name,
        "status": f"{prefix}_READ_ERROR",
        "error_type": type(exc).__name__,
    }


def _is_timezone_aware_timestamp(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def probe(full_name: str) -> dict[str, Any]:
    if (
        not isinstance(full_name, str)
        or full_name.count("/") != 1
        or any(ch.isspace() for ch in full_name)
        or any(not part for part in full_name.split("/"))
    ):
        return {"repository": full_name, "status": "INVALID_INPUT"}

    try:
        repository, repository_http_status = _get_json(
            f"https://api.github.com/repos/{full_name}"
        )
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError,
            UnicodeError, json.JSONDecodeError) as exc:
        return _api_error(full_name, exc)

    if repository_http_status != 200:
        return {
            "repository": full_name,
            "status": "REPOSITORY_UNEXPECTED_HTTP_STATUS",
            "http_status": repository_http_status,
        }
    if not isinstance(repository, dict):
        return {"repository": full_name, "status": "MALFORMED_REPOSITORY_RESPONSE"}
    actual_name = repository.get("full_name")
    if not isinstance(actual_name, str) or actual_name.casefold() != full_name.casefold():
        return {"repository": full_name, "status": "IDENTITY_MISMATCH"}
    if repository.get("private") is not False:
        return {"repository": full_name, "status": "NOT_PUBLIC"}
    if repository.get("archived") is not False:
        return {"repository": full_name, "status": "ARCHIVED"}
    repository_id = repository.get("id")
    default_branch = repository.get("default_branch")
    if (
        not isinstance(repository_id, int)
        or isinstance(repository_id, bool)
        or repository_id <= 0
        or not isinstance(default_branch, str)
        or not default_branch.strip()
        or "language" not in repository
    ):
        return {"repository": full_name, "status": "INCOMPLETE_METADATA"}

    try:
        commits, commits_http_status = _get_json(
            f"https://api.github.com/repos/{full_name}/commits?per_page=1"
        )
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError,
            UnicodeError, json.JSONDecodeError) as exc:
        return _api_error(full_name, exc, commit=True)

    if commits_http_status != 200:
        return {
            "repository": full_name,
            "status": "COMMIT_UNEXPECTED_HTTP_STATUS",
            "http_status": commits_http_status,
        }
    if not isinstance(commits, list) or not commits:
        return {"repository": full_name, "status": "LATEST_COMMIT_MISSING"}
    latest = commits[0]
    if not isinstance(latest, dict):
        return {"repository": full_name, "status": "MALFORMED_COMMIT_RESPONSE"}
    sha = latest.get("sha")
    commit = latest.get("commit")
    if (
        not isinstance(sha, str)
        or re.fullmatch(r"[0-9a-fA-F]{40}", sha) is None
        or not isinstance(commit, dict)
    ):
        return {"repository": full_name, "status": "INCOMPLETE_COMMIT_METADATA"}
    author = commit.get("author")
    committer = commit.get("committer")
    if (
        not isinstance(author, dict)
        or not isinstance(committer, dict)
        or not _is_timezone_aware_timestamp(author.get("date"))
        or not _is_timezone_aware_timestamp(committer.get("date"))
    ):
        return {"repository": full_name, "status": "INCOMPLETE_COMMIT_METADATA"}

    return {
        "repository": full_name,
        "repository_id": repository_id,
        "visibility": "public",
        "default_branch": default_branch,
        "archived": False,
        "language": repository.get("language"),
        "pushed_at": repository.get("pushed_at"),
        "latest_commit_sha": sha,
        "latest_commit_author": author.get("name"),
        "latest_commit_committer": committer.get("name"),
        "latest_commit_authored_at": author["date"],
        "latest_commit_committed_at": committer["date"],
        "status": "CONNECTED_METADATA_ONLY",
        "repository_http_status": repository_http_status,
        "commits_http_status": commits_http_status,
    }


def _load_evidence_module():
    """Load the sibling pure-Python evidence module without package installation."""
    scorer_path = Path(__file__).with_name("npu_evidence.py")
    spec = importlib.util.spec_from_file_location("npu_evidence", scorer_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("KING-NPU evidence scorer could not be loaded")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _load_manifest_validator():
    """Load the sibling pure-Python public-pilot manifest validator."""
    validator_path = Path(__file__).with_name("npu_manifest.py")
    spec = importlib.util.spec_from_file_location("npu_manifest", validator_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("KING-NPU manifest validator could not be loaded")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.validate_public_pilot_manifest


def _emit_json_report(payload: dict[str, Any], output_path: Path | None) -> int:
    """Emit JSON to stdout or write it to an explicitly selected local path."""
    serialized = json.dumps(payload, indent=2, sort_keys=True)
    if output_path is None:
        print(serialized)
        return 0
    try:
        output_path.write_text(serialized + "\n", encoding="utf-8")
    except OSError as exc:
        print(json.dumps({
            "status": "REPORT_WRITE_ERROR",
            "error_type": type(exc).__name__,
        }), file=sys.stderr)
        return 3
    print(json.dumps({
        "status": "REPORT_WRITTEN",
        "output_path": str(output_path),
        "runtime_health": "NOT_TESTED",
    }, sort_keys=True))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--output",
        type=Path,
        help="write the JSON report to this local file instead of stdout",
    )
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="validate the public pilot manifest without making network requests",
    )
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        validate_manifest = _load_manifest_validator()
        validation_errors = validate_manifest(manifest)
        if validation_errors:
            raise ValueError("; ".join(validation_errors))
        repositories = manifest["repositories"]
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(json.dumps({"status": "INVALID_MANIFEST", "error": str(exc)}), file=sys.stderr)
        return 2

    if args.validate_only:
        return _emit_json_report({
            "probe": "KING-NPU",
            "status": "VALID_MANIFEST",
            "mode": "VALIDATE_ONLY_NO_NETWORK",
            "repositories_checked": len(repositories),
            "scope": "PUBLIC_PILOT_ONLY",
            "runtime_health": "NOT_TESTED",
        }, args.output)

    results = [probe(item["full_name"]) for item in repositories]
    evidence_module = _load_evidence_module()
    score_probe_result = evidence_module.score_probe_result
    results = [
        {**item, "evidence": score_probe_result(item)}
        for item in results
    ]
    evidence_summary = evidence_module.summarize_evidence_assessments(
        [item["evidence"] for item in results]
    )
    passed = sum(item.get("status") == "CONNECTED_METADATA_ONLY" for item in results)
    report = {
        "probe": "KING-NPU",
        "mode": "READ_ONLY_PUBLIC_REPOSITORY_AND_COMMIT_METADATA",
        "repositories_checked": len(results),
        "connected_metadata_only": passed,
        "failed": len(results) - passed,
        "evidence_summary": evidence_summary,
        "runtime_health": "NOT_TESTED",
        "results": results,
    }
    write_status = _emit_json_report(report, args.output)
    if write_status != 0:
        return write_status
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
