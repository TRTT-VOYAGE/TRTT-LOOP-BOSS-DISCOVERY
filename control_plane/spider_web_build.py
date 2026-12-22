"""Offline CLI to export the public Spider Web validator snapshot."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

from control_plane.spider_web_validator import validate_spider_web_snapshot
from control_plane.control_view import render_control_view_html


class SpiderWebBuildError(ValueError):
    """Raised when local snapshot export paths or inputs are invalid."""


def _atomic_write_text(path: Path, content: str) -> None:
    """Replace one output atomically so readers never observe a partial file."""
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="", dir=path.parent,
            prefix=f".{path.name}.", suffix=".tmp", delete=False,
        ) as stream:
            temporary_path = Path(stream.name)
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_path, path)
        temporary_path = None
    except OSError as exc:
        raise SpiderWebBuildError(f"could not atomically write {path}: {exc}") from exc
    finally:
        if temporary_path is not None:
            try:
                temporary_path.unlink(missing_ok=True)
            except OSError:
                pass


def verify_artifact_evidence(
    evidence: Mapping[str, Any],
    *,
    source_registry: str | Path,
    json_snapshot: str | Path,
    html_snapshot: str | Path,
) -> dict[str, Any]:
    """Independently verify exported file bytes against caller-supplied evidence.

    Paths are supplied by the caller; evidence-provided paths are compared but
    never opened. This is a local integrity check, not producer authentication.
    """
    if not isinstance(evidence, Mapping) or evidence.get("algorithm") != "sha256":
        raise SpiderWebBuildError("artifact evidence must declare sha256")
    generated_at = evidence.get("generated_at")
    if not isinstance(generated_at, str):
        raise SpiderWebBuildError("generated_at must be a timezone-aware ISO-8601 string")
    try:
        timestamp = datetime.fromisoformat(generated_at.replace("Z", "+00:00"))
    except ValueError as exc:
        raise SpiderWebBuildError("generated_at must be a timezone-aware ISO-8601 string") from exc
    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        raise SpiderWebBuildError("generated_at must be a timezone-aware ISO-8601 string")

    expected = {
        "source_registry": Path(source_registry),
        "json_snapshot": Path(json_snapshot),
        "html_snapshot": Path(html_snapshot),
    }
    checks: dict[str, Any] = {}
    for key, path in expected.items():
        record = evidence.get(key)
        if not isinstance(record, Mapping):
            raise SpiderWebBuildError(f"missing {key} evidence")
        if record.get("path") != str(path):
            raise SpiderWebBuildError(f"{key} evidence path does not match caller path")
        try:
            content = path.read_bytes()
        except OSError as exc:
            raise SpiderWebBuildError(f"could not read {key}: {exc}") from exc
        actual_digest = hashlib.sha256(content).hexdigest()
        if record.get("bytes") != len(content):
            raise SpiderWebBuildError(f"{key} byte length mismatch")
        if record.get("sha256") != actual_digest:
            raise SpiderWebBuildError(f"{key} SHA-256 mismatch")
        checks[key] = {"bytes": len(content), "sha256": actual_digest, "valid": True}
    return {"valid": True, "algorithm": "sha256", "checks": checks}


def build_and_export_snapshot(
    registry_path: str | Path,
    json_output: str | Path,
    html_output: str | Path,
    *,
    now: datetime | None = None,
    max_age_days: int = 30,
) -> dict[str, Any]:
    """Read one local public registry and export its offline audit + HTML view."""
    source = Path(registry_path)
    json_path = Path(json_output)
    html_path = Path(html_output)
    resolved = [path.resolve() for path in (source, json_path, html_path)]
    if len(set(resolved)) != 3:
        raise SpiderWebBuildError("registry, JSON output and HTML output must be different paths")
    if not source.is_file():
        raise SpiderWebBuildError("registry_path must point to an existing file")
    if not json_path.parent.is_dir() or not html_path.parent.is_dir():
        raise SpiderWebBuildError("output parent directories must already exist")

    try:
        source_bytes = source.read_bytes()
        registry = json.loads(source_bytes.decode("utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SpiderWebBuildError(f"could not read registry JSON: {exc}") from exc
    if not isinstance(registry, dict):
        raise SpiderWebBuildError("registry JSON root must be an object")

    evaluation_time = now or datetime.now(timezone.utc)
    result = validate_spider_web_snapshot(registry, now=evaluation_time, max_age_days=max_age_days)
    html = render_control_view_html(result["components"]["control_view"])
    json_text = json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n"

    _atomic_write_text(json_path, json_text)
    _atomic_write_text(html_path, html)

    json_bytes = json_path.read_bytes()
    html_bytes = html_path.read_bytes()
    return {
        "status": result["status"],
        "artifact_evidence": {
            "algorithm": "sha256",
            "source_registry": {"path": str(source), "bytes": len(source_bytes), "sha256": hashlib.sha256(source_bytes).hexdigest()},
            "json_snapshot": {"path": str(json_path), "bytes": len(json_bytes), "sha256": hashlib.sha256(json_bytes).hexdigest()},
            "html_snapshot": {"path": str(html_path), "bytes": len(html_bytes), "sha256": hashlib.sha256(html_bytes).hexdigest()},
            "generated_at": evaluation_time.astimezone(timezone.utc).isoformat(),
        },
        "json_output": str(json_path),
        "html_output": str(html_path),
        "repositories": result["summary"]["repositories"],
        "checks_passed": result["summary"]["checks_passed"],
        "checks_failed": result["summary"]["checks_failed"],
        "live_status": result["components"]["control_view"]["live_status"],
        "mode": result["mode"],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", required=True, help="Local public fleet registry JSON")
    parser.add_argument("--json-out", required=True, help="Output path for the audit JSON")
    parser.add_argument("--html-out", required=True, help="Output path for the static HTML view")
    parser.add_argument("--max-age-days", type=int, default=30)
    args = parser.parse_args(argv)
    try:
        result = build_and_export_snapshot(
            args.registry, args.json_out, args.html_out, max_age_days=args.max_age_days
        )
    except (SpiderWebBuildError, ValueError) as exc:
        parser.exit(2, f"Spider Web build failed: {exc}\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
