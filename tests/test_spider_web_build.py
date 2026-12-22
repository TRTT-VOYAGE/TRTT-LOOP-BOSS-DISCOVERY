import hashlib
import json
import tempfile
from unittest.mock import patch
import unittest
from datetime import datetime, timezone
from pathlib import Path

from control_plane.spider_web_build import (
    SpiderWebBuildError,
    build_and_export_snapshot,
    verify_artifact_evidence,
)

NOW = datetime(2026, 12, 19, 3, 0, tzinfo=timezone.utc)


def registry():
    return {
        "registry_id": "T23-CLI-SYNTHETIC",
        "owner": "TRTT-VOYAGE",
        "observed_on": "2026-12-19",
        "scope": "public_repositories_only",
        "mode": "registry_only",
        "governance": {"public_scope_only": True, "live_claims_from_configuration": False},
        "summary": {"public_repositories_registered": 1},
        "nodes": [{
            "repository": "TRTT-VOYAGE/Alpha",
            "repository_id": 1001,
            "default_branch": "main",
            "visibility": "public",
            "archived": False,
            "fork_status": "NOT_FORK",
            "repository_origin_status": "NON_FORK_REPOSITORY",
        }],
    }


class SpiderWebBuildTests(unittest.TestCase):
    def test_exports_json_audit_and_static_html(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "registry.json"
            json_out = root / "snapshot.json"
            html_out = root / "index.html"
            source.write_text(json.dumps(registry()), encoding="utf-8")

            result = build_and_export_snapshot(source, json_out, html_out, now=NOW)

            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["repositories"], 1)
            self.assertEqual(result["live_status"], "NOT_TESTED")
            report = json.loads(json_out.read_text(encoding="utf-8"))
            self.assertEqual(report["mode"], "OFFLINE_PLAN_ONLY")
            evidence = result["artifact_evidence"]
            self.assertEqual(evidence["algorithm"], "sha256")
            self.assertEqual(evidence["source_registry"]["sha256"], hashlib.sha256(source.read_bytes()).hexdigest())
            self.assertEqual(evidence["json_snapshot"]["sha256"], hashlib.sha256(json_out.read_bytes()).hexdigest())
            self.assertEqual(evidence["html_snapshot"]["sha256"], hashlib.sha256(html_out.read_bytes()).hexdigest())
            self.assertEqual(evidence["generated_at"], NOW.isoformat())
            self.assertIn("Static public metadata snapshot only", html_out.read_text(encoding="utf-8"))
            verified = verify_artifact_evidence(
                evidence, source_registry=source, json_snapshot=json_out, html_snapshot=html_out
            )
            self.assertTrue(verified["valid"])
            self.assertEqual(len(verified["checks"]), 3)

    def test_verifier_detects_modified_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, json_out, html_out = root / "registry.json", root / "snapshot.json", root / "view.html"
            source.write_text(json.dumps(registry()), encoding="utf-8")
            result = build_and_export_snapshot(source, json_out, html_out, now=NOW)
            json_out.write_text("tampered", encoding="utf-8")
            with self.assertRaisesRegex(SpiderWebBuildError, "byte length mismatch|SHA-256 mismatch"):
                verify_artifact_evidence(
                    result["artifact_evidence"],
                    source_registry=source, json_snapshot=json_out, html_snapshot=html_out,
                )

    def test_verifier_does_not_open_evidence_supplied_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, json_out, html_out = root / "registry.json", root / "snapshot.json", root / "view.html"
            source.write_text(json.dumps(registry()), encoding="utf-8")
            result = build_and_export_snapshot(source, json_out, html_out, now=NOW)
            evidence = dict(result["artifact_evidence"])
            evidence["json_snapshot"] = {**evidence["json_snapshot"], "path": str(root / "untrusted.json")}
            with self.assertRaisesRegex(SpiderWebBuildError, "path does not match"):
                verify_artifact_evidence(
                    evidence, source_registry=source, json_snapshot=json_out, html_snapshot=html_out
                )

    def test_atomic_write_preserves_existing_output_when_replace_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "snapshot.json"
            target.write_text("previous-complete-report", encoding="utf-8")
            with patch("control_plane.spider_web_build.os.replace", side_effect=OSError("simulated replace failure")):
                from control_plane.spider_web_build import _atomic_write_text
                with self.assertRaisesRegex(SpiderWebBuildError, "atomically write"):
                    _atomic_write_text(target, "new-report")
            self.assertEqual(target.read_text(encoding="utf-8"), "previous-complete-report")
            self.assertEqual(list(Path(directory).glob("*.tmp")), [])

    def test_rejects_output_overwriting_source(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "registry.json"
            source.write_text(json.dumps(registry()), encoding="utf-8")
            with self.assertRaisesRegex(SpiderWebBuildError, "different paths"):
                build_and_export_snapshot(source, source, root / "view.html", now=NOW)

    def test_rejects_private_registry_without_exporting(self):
        private = registry()
        private["nodes"][0]["visibility"] = "private"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, json_out, html_out = root / "registry.json", root / "snapshot.json", root / "view.html"
            source.write_text(json.dumps(private), encoding="utf-8")
            with self.assertRaises(ValueError):
                build_and_export_snapshot(source, json_out, html_out, now=NOW)
            self.assertFalse(json_out.exists())
            self.assertFalse(html_out.exists())


if __name__ == "__main__":
    unittest.main()
