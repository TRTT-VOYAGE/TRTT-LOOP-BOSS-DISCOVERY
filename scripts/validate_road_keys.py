#!/usr/bin/env python3
"""Offline structural validator for the 104-public-repository road-key index."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INDEX = ROOT / "SPIDER-WEB" / "T-38-104-REPOSITORY-ROAD-KEYS-20261223.json"
CONTROL_PLANE = "TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY"
CONTROL_PLANE_URL = f"https://github.com/{CONTROL_PLANE}"
REPOSITORY_PATTERN = re.compile(r"\ATRTT-VOYAGE/[A-Za-z0-9_.-]+\Z")
PR_URL_PATTERN = re.compile(r"\Ahttps://github\.com/(TRTT-VOYAGE/[A-Za-z0-9_.-]+)/pull/([1-9][0-9]*)\Z")


def validate(payload: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if payload.get("schema_version") != "1.0.0":
        errors.append("schema_version must be 1.0.0")
    if payload.get("control_plane") != CONTROL_PLANE_URL:
        errors.append("control_plane URL does not match the canonical control plane")
    if payload.get("route_model") != "DOCUMENTED_GITHUB_REPOSITORY_REFERENCE":
        errors.append("unsupported route_model")
    if not isinstance(payload.get("repositories"), list):
        return errors + ["repositories must be an array"]

    rows = payload["repositories"]
    if len(rows) != 104:
        errors.append(f"expected 104 repository records, found {len(rows)}")

    names: list[str] = []
    keys: list[str] = []
    open_count = merged_count = documented_count = default_merged = 0
    root_count = spoke_count = 0
    for index, row in enumerate(rows):
        prefix = f"repositories[{index}]"
        if not isinstance(row, dict):
            errors.append(f"{prefix} must be an object")
            continue
        name = row.get("repository")
        if not isinstance(name, str) or not REPOSITORY_PATTERN.fullmatch(name):
            errors.append(f"{prefix}.repository is invalid")
            continue
        names.append(name)
        expected_repo_url = f"https://github.com/{name}"
        if row.get("repository_url") != expected_repo_url:
            errors.append(f"{prefix}.repository_url does not match repository")
        expected_key = f"repo:{name}"
        if row.get("route_key") != expected_key:
            errors.append(f"{prefix}.route_key does not match repository")
        keys.append(str(row.get("route_key")))
        if name == CONTROL_PLANE:
            root_count += 1
            if row.get("route_role") != "CONTROL_PLANE_ROOT" or row.get("route_target") is not None:
                errors.append(f"{prefix} control-plane root route is invalid")
            if row.get("registration_pr_number") != 603:
                errors.append(f"{prefix} must reference central registry PR #603")
        else:
            spoke_count += 1
            if row.get("route_role") != "SPOKE" or row.get("route_target") != CONTROL_PLANE_URL:
                errors.append(f"{prefix} spoke route target is invalid")

        pr_url = row.get("registration_pr_url")
        match = PR_URL_PATTERN.fullmatch(pr_url) if isinstance(pr_url, str) else None
        if not match or match.group(1) != name or int(match.group(2)) != row.get("registration_pr_number"):
            errors.append(f"{prefix} registration PR URL/repository/number mismatch")

        state = row.get("registration_pr_state")
        if state not in {"OPEN", "MERGED"}:
            errors.append(f"{prefix} registration PR state must be OPEN or MERGED")
        elif state == "OPEN":
            open_count += 1
        else:
            merged_count += 1

        expected_manifest_state = "MERGED" if state == "MERGED" else "PROPOSED_IN_OPEN_PR"
        if row.get("node_manifest_default_branch_status") != expected_manifest_state:
            errors.append(f"{prefix} default-branch manifest status contradicts PR state")
        if row.get("route_documentation_status") == "DOCUMENTED" and row.get("route_link_evidence") == "GITHUB_SEARCH_RESULT":
            documented_count += 1
        else:
            errors.append(f"{prefix} route documentation lacks search evidence")
        if row.get("runtime_connectivity") != "NOT_TESTED":
            errors.append(f"{prefix} runtime connectivity must remain NOT_TESTED")
        if row.get("build_status") != "NOT_STARTED_BY_OWNER_GATE":
            errors.append(f"{prefix} build status must remain gated")
        if row.get("secret_material_present") is not False:
            errors.append(f"{prefix} secret_material_present must be false")

    if len(set(names)) != len(names):
        errors.append("duplicate repository identities detected")
    if len(set(keys)) != len(keys):
        errors.append("duplicate route keys detected")
    if root_count != 1 or spoke_count != 103:
        errors.append(f"expected one control-plane root and 103 spokes; found {root_count}/{spoke_count}")

    counts = payload.get("counts", {})
    expected_counts = {
        "public_repositories": len(rows),
        "unique_repository_keys": len(set(keys)),
        "registration_pr_refs": len(rows),
        "open_registration_prs": open_count,
        "merged_registration_prs": merged_count,
        "unconfirmed_registration_prs": 0,
        "route_documented": documented_count,
        "default_branch_manifests_merged": default_merged,
        "runtime_connectivity_tested": 0,
    }
    default_merged = sum(row.get("node_manifest_default_branch_status") == "MERGED" for row in rows if isinstance(row, dict))
    expected_counts["default_branch_manifests_merged"] = default_merged
    if counts != expected_counts:
        errors.append(f"summary counts do not match records: expected {expected_counts}, got {counts}")
    if documented_count != 104:
        errors.append(f"expected 104 documented routes, found {documented_count}")
    readiness = payload.get("readiness_contract", {})
    if readiness.get("build_gate", "").find("BLOCKED") < 0:
        errors.append("build gate must remain BLOCKED")
    if readiness.get("runtime_route") != "NOT_TESTED until a separately authorized integration/build phase.":
        errors.append("runtime route must remain NOT_TESTED")
    return errors


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_INDEX
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read road-key JSON: {exc}", file=sys.stderr)
        return 1
    errors = validate(payload)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("PASS: 104 unique public repository road keys; 104 PR references; 103 spoke routes; build gate remains BLOCKED; runtime connectivity NOT TESTED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
