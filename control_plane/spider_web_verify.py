"""Read-only CLI for independently verifying Spider Web artifact evidence."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Sequence

from control_plane.spider_web_build import SpiderWebBuildError, verify_artifact_evidence


def verify_evidence_file(
    evidence_path: str | Path,
    *,
    source_registry: str | Path,
    json_snapshot: str | Path,
    html_snapshot: str | Path,
) -> dict:
    """Load a local evidence document and verify only caller-selected artifacts."""
    path = Path(evidence_path)
    try:
        evidence = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SpiderWebBuildError(f"could not read evidence JSON: {exc}") from exc
    if not isinstance(evidence, dict):
        raise SpiderWebBuildError("evidence JSON root must be an object")
    if "artifact_evidence" in evidence:
        evidence = evidence["artifact_evidence"]
    if not isinstance(evidence, dict):
        raise SpiderWebBuildError("artifact_evidence must be an object")
    return verify_artifact_evidence(
        evidence,
        source_registry=source_registry,
        json_snapshot=json_snapshot,
        html_snapshot=html_snapshot,
    )


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", required=True, help="Local exporter summary or artifact_evidence JSON")
    parser.add_argument("--registry", required=True, help="Expected source registry file")
    parser.add_argument("--json-snapshot", required=True, help="Expected exported JSON snapshot")
    parser.add_argument("--html-snapshot", required=True, help="Expected exported HTML snapshot")
    args = parser.parse_args(argv)
    try:
        result = verify_evidence_file(
            args.evidence,
            source_registry=args.registry,
            json_snapshot=args.json_snapshot,
            html_snapshot=args.html_snapshot,
        )
    except SpiderWebBuildError as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, sort_keys=True), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
