"""Schema tests for the KING-NPU CLI report envelope."""
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).parents[1]
SCHEMA_PATH = ROOT / "schemas" / "npu-probe-report.schema.json"
SCHEMA = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA)


def valid_report():
    return {
        "probe": "KING-NPU",
        "mode": "READ_ONLY_PUBLIC_REPOSITORY_AND_COMMIT_METADATA",
        "repositories_checked": 1,
        "connected_metadata_only": 1,
        "failed": 0,
        "evidence_summary": {
            "repositories_assessed": 1,
            "average_score": 100,
            "status_counts": {"PASS": 1, "INCOMPLETE": 0, "FAIL": 0},
            "scope": "PUBLIC_REPOSITORY_AND_COMMIT_METADATA_ONLY",
        },
        "runtime_health": "NOT_TESTED",
        "results": [{
            "repository": "TRTT-VOYAGE/Example",
            "status": "CONNECTED_METADATA_ONLY",
            "evidence": {
                "evidence_score": 100,
                "evidence_status": "PASS",
                "checks_passed": 10,
                "checks_total": 10,
                "failed_checks": [],
                "scope": "PUBLIC_REPOSITORY_AND_COMMIT_METADATA_ONLY",
            },
        }],
    }


class NpuProbeReportSchemaTests(unittest.TestCase):
    def test_valid_metadata_only_report_matches_schema(self):
        self.assertEqual(list(VALIDATOR.iter_errors(valid_report())), [])

    def test_runtime_health_cannot_be_promoted_to_healthy(self):
        report = valid_report()
        report["runtime_health"] = "HEALTHY"
        self.assertTrue(list(VALIDATOR.iter_errors(report)))

    def test_nested_evidence_rejects_out_of_range_score(self):
        report = valid_report()
        report["results"][0]["evidence"]["evidence_score"] = 110
        self.assertTrue(list(VALIDATOR.iter_errors(report)))

    def test_summary_requires_all_status_buckets(self):
        report = valid_report()
        del report["evidence_summary"]["status_counts"]["FAIL"]
        self.assertTrue(list(VALIDATOR.iter_errors(report)))

    def test_unknown_top_level_field_is_rejected(self):
        report = valid_report()
        report["deployment_status"] = "LIVE"
        self.assertTrue(list(VALIDATOR.iter_errors(report)))


if __name__ == "__main__":
    unittest.main()
