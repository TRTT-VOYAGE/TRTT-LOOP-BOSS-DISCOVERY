"""Schema contract tests for KING-NPU per-repository evidence assessments."""
import importlib.util
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).parents[1]
MODULE_PATH = ROOT / "SPIDER-WEB" / "npu_evidence.py"
SCHEMA_PATH = ROOT / "schemas" / "npu-evidence-assessment.schema.json"

SPEC = importlib.util.spec_from_file_location("npu_evidence_schema_subject", MODULE_PATH)
npu_evidence = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(npu_evidence)

SCHEMA = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA)


def complete_probe_result():
    return {
        "repository": "TRTT-VOYAGE/Example",
        "repository_id": 12345,
        "visibility": "public",
        "archived": False,
        "default_branch": "main",
        "latest_commit_sha": "a" * 40,
        "latest_commit_authored_at": "2026-12-19T10:00:00Z",
        "latest_commit_committed_at": "2026-12-19T10:01:00+00:00",
        "repository_http_status": 200,
        "commits_http_status": 200,
        "status": "CONNECTED_METADATA_ONLY",
    }


class NpuEvidenceSchemaTests(unittest.TestCase):
    def test_scorer_output_matches_schema(self):
        assessment = npu_evidence.score_probe_result(complete_probe_result())
        self.assertEqual(assessment["evidence_status"], "PASS")
        self.assertEqual(list(VALIDATOR.iter_errors(assessment)), [])

    def test_fail_closed_assessment_matches_schema(self):
        assessment = npu_evidence.score_probe_result(None)
        self.assertEqual(assessment["evidence_status"], "FAIL")
        self.assertEqual(list(VALIDATOR.iter_errors(assessment)), [])

    def test_out_of_range_score_is_rejected(self):
        assessment = npu_evidence.score_probe_result(complete_probe_result())
        assessment["evidence_score"] = 110
        self.assertTrue(list(VALIDATOR.iter_errors(assessment)))

    def test_unknown_status_is_rejected(self):
        assessment = npu_evidence.score_probe_result(complete_probe_result())
        assessment["evidence_status"] = "CONNECTED"
        self.assertTrue(list(VALIDATOR.iter_errors(assessment)))

    def test_unexpected_property_is_rejected(self):
        assessment = npu_evidence.score_probe_result(complete_probe_result())
        assessment["runtime_health"] = "HEALTHY"
        self.assertTrue(list(VALIDATOR.iter_errors(assessment)))


if __name__ == "__main__":
    unittest.main()
