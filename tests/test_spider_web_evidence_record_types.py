import json
import tempfile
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
        "registry_id": "EVIDENCE-EDGE-CASES",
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


class EvidenceRecordShapeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "registry.json"
        self.snapshot = self.root / "snapshot.json"
        self.html = self.root / "index.html"
        self.source.write_text(json.dumps(registry()), encoding="utf-8")
        result = build_and_export_snapshot(
            self.source, self.snapshot, self.html, now=NOW
        )
        self.evidence = result["artifact_evidence"]

    def tearDown(self):
        self.temp.cleanup()

    def verify(self, evidence):
        return verify_artifact_evidence(
            evidence,
            source_registry=self.source,
            json_snapshot=self.snapshot,
            html_snapshot=self.html,
        )

    def test_rejects_non_object_artifact_record(self):
        evidence = dict(self.evidence)
        evidence["source_registry"] = "not-an-object"
        with self.assertRaisesRegex(SpiderWebBuildError, "missing source_registry evidence"):
            self.verify(evidence)

    def test_rejects_boolean_byte_count(self):
        evidence = json.loads(json.dumps(self.evidence))
        evidence["source_registry"]["bytes"] = True
        with self.assertRaisesRegex(SpiderWebBuildError, "byte length mismatch"):
            self.verify(evidence)

    def test_rejects_malformed_digest(self):
        evidence = json.loads(json.dumps(self.evidence))
        evidence["html_snapshot"]["sha256"] = "not-a-sha256-digest"
        with self.assertRaisesRegex(SpiderWebBuildError, "SHA-256 mismatch"):
            self.verify(evidence)


if __name__ == "__main__":
    unittest.main()
