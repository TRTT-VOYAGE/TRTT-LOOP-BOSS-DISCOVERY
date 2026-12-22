import contextlib
import io
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from control_plane.spider_web_build import build_and_export_snapshot
from control_plane.spider_web_verify import main

NOW = datetime(2026, 12, 19, 3, 0, tzinfo=timezone.utc)


def registry():
    return {
        "registry_id": "VERIFY-IO-CASES",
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


class VerifyCliFileIoContractTests(unittest.TestCase):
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

    def args(self, evidence=None):
        return [
            "--evidence", str(evidence or self.evidence),
            "--registry", str(self.registry),
            "--json-snapshot", str(self.snapshot),
            "--html-snapshot", str(self.html),
        ]

    def run_cli(self, args):
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            code = main(args)
        return code, json.loads(stderr.getvalue())

    def test_missing_evidence_document_returns_json_error(self):
        missing = self.root / "missing-evidence.json"
        code, result = self.run_cli(self.args(missing))
        self.assertEqual(code, 2)
        self.assertFalse(result["valid"])
        self.assertIn("could not read evidence JSON", result["error"])

    def test_missing_selected_artifact_returns_json_error(self):
        self.html.unlink()
        code, result = self.run_cli(self.args())
        self.assertEqual(code, 2)
        self.assertFalse(result["valid"])
        self.assertIn("could not read html_snapshot", result["error"])


if __name__ == "__main__":
    unittest.main()
