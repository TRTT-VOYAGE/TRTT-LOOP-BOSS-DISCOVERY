import contextlib
import io
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from control_plane.spider_web_build import SpiderWebBuildError, build_and_export_snapshot
from control_plane.spider_web_verify import main, verify_evidence_file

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


class SpiderWebVerifyCliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.registry = self.root / "registry.json"
        self.snapshot = self.root / "snapshot.json"
        self.html = self.root / "index.html"
        self.evidence = self.root / "evidence.json"
        self.registry.write_text(json.dumps(registry()), encoding="utf-8")
        summary = build_and_export_snapshot(
            self.registry, self.snapshot, self.html, now=NOW
        )
        self.evidence.write_text(json.dumps(summary), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def args(self):
        return [
            "--evidence", str(self.evidence),
            "--registry", str(self.registry),
            "--json-snapshot", str(self.snapshot),
            "--html-snapshot", str(self.html),
        ]

    def test_verifies_exporter_summary_document(self):
        result = verify_evidence_file(
            self.evidence, source_registry=self.registry,
            json_snapshot=self.snapshot, html_snapshot=self.html,
        )
        self.assertTrue(result["valid"])
        self.assertEqual(set(result["checks"]), {
            "source_registry", "json_snapshot", "html_snapshot"
        })

    def test_cli_returns_zero_and_prints_machine_readable_success(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = main(self.args())
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(output.getvalue())["valid"])

    def test_cli_returns_two_for_tampered_snapshot(self):
        self.snapshot.write_text("changed", encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stderr(output):
            code = main(self.args())
        self.assertEqual(code, 2)
        self.assertFalse(json.loads(output.getvalue())["valid"])

    def test_rejects_non_object_evidence_json(self):
        self.evidence.write_text("[]", encoding="utf-8")
        with self.assertRaisesRegex(SpiderWebBuildError, "root must be an object"):
            verify_evidence_file(
                self.evidence, source_registry=self.registry,
                json_snapshot=self.snapshot, html_snapshot=self.html,
            )

    def test_rejects_invalid_json_without_touching_artifacts(self):
        self.evidence.write_text("{", encoding="utf-8")
        before = (self.registry.read_bytes(), self.snapshot.read_bytes(), self.html.read_bytes())
        output = io.StringIO()
        with contextlib.redirect_stderr(output):
            code = main(self.args())
        self.assertEqual(code, 2)
        self.assertEqual(before, (self.registry.read_bytes(), self.snapshot.read_bytes(), self.html.read_bytes()))


    def test_verifies_nested_artifact_evidence_document(self):
        summary = json.loads(self.evidence.read_text(encoding="utf-8"))
        self.evidence.write_text(
            json.dumps({"artifact_evidence": summary["artifact_evidence"]}),
            encoding="utf-8",
        )
        result = verify_evidence_file(
            self.evidence, source_registry=self.registry,
            json_snapshot=self.snapshot, html_snapshot=self.html,
        )
        self.assertTrue(result["valid"])
        self.assertEqual(result["algorithm"], "sha256")

    def test_rejects_non_object_nested_artifact_evidence(self):
        self.evidence.write_text(json.dumps({"artifact_evidence": []}), encoding="utf-8")
        with self.assertRaisesRegex(SpiderWebBuildError, "artifact_evidence must be an object"):
            verify_evidence_file(
                self.evidence, source_registry=self.registry,
                json_snapshot=self.snapshot, html_snapshot=self.html,
            )

    def test_rejects_unsupported_evidence_algorithm(self):
        summary = json.loads(self.evidence.read_text(encoding="utf-8"))
        evidence = summary["artifact_evidence"]
        evidence["algorithm"] = "md5"
        with self.assertRaisesRegex(SpiderWebBuildError, "must declare sha256"):
            from control_plane.spider_web_build import verify_artifact_evidence
            verify_artifact_evidence(
                evidence, source_registry=self.registry,
                json_snapshot=self.snapshot, html_snapshot=self.html,
            )

    def test_rejects_naive_generated_at_timestamp(self):
        summary = json.loads(self.evidence.read_text(encoding="utf-8"))
        evidence = summary["artifact_evidence"]
        evidence["generated_at"] = "2026-12-19T03:00:00"
        with self.assertRaisesRegex(SpiderWebBuildError, "timezone-aware ISO-8601"):
            from control_plane.spider_web_build import verify_artifact_evidence
            verify_artifact_evidence(
                evidence, source_registry=self.registry,
                json_snapshot=self.snapshot, html_snapshot=self.html,
            )

    def test_rejects_malformed_generated_at_timestamp(self):
        summary = json.loads(self.evidence.read_text(encoding="utf-8"))
        evidence = summary["artifact_evidence"]
        evidence["generated_at"] = "not-a-timestamp"
        with self.assertRaisesRegex(SpiderWebBuildError, "timezone-aware ISO-8601"):
            from control_plane.spider_web_build import verify_artifact_evidence
            verify_artifact_evidence(
                evidence, source_registry=self.registry,
                json_snapshot=self.snapshot, html_snapshot=self.html,
            )

    def test_rejects_missing_artifact_record(self):
        summary = json.loads(self.evidence.read_text(encoding="utf-8"))
        evidence = summary["artifact_evidence"]
        del evidence["source_registry"]
        with self.assertRaisesRegex(SpiderWebBuildError, "missing source_registry evidence"):
            from control_plane.spider_web_build import verify_artifact_evidence
            verify_artifact_evidence(
                evidence, source_registry=self.registry,
                json_snapshot=self.snapshot, html_snapshot=self.html,
            )

    def test_rejects_evidence_path_substitution_before_opening_path(self):
        summary = json.loads(self.evidence.read_text(encoding="utf-8"))
        evidence = summary["artifact_evidence"]
        evidence["source_registry"]["path"] = str(self.root / "must-not-be-opened.json")
        with self.assertRaisesRegex(SpiderWebBuildError, "path does not match caller path"):
            from control_plane.spider_web_build import verify_artifact_evidence
            verify_artifact_evidence(
                evidence, source_registry=self.registry,
                json_snapshot=self.snapshot, html_snapshot=self.html,
            )

    def test_rejects_byte_length_mismatch(self):
        summary = json.loads(self.evidence.read_text(encoding="utf-8"))
        evidence = summary["artifact_evidence"]
        evidence["source_registry"]["bytes"] += 1
        with self.assertRaisesRegex(SpiderWebBuildError, "byte length mismatch"):
            from control_plane.spider_web_build import verify_artifact_evidence
            verify_artifact_evidence(
                evidence, source_registry=self.registry,
                json_snapshot=self.snapshot, html_snapshot=self.html,
            )

    def test_rejects_sha256_mismatch(self):
        summary = json.loads(self.evidence.read_text(encoding="utf-8"))
        evidence = summary["artifact_evidence"]
        evidence["source_registry"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(SpiderWebBuildError, "SHA-256 mismatch"):
            from control_plane.spider_web_build import verify_artifact_evidence
            verify_artifact_evidence(
                evidence, source_registry=self.registry,
                json_snapshot=self.snapshot, html_snapshot=self.html,
            )

if __name__ == "__main__":
    unittest.main()
