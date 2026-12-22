"""JSON Schema contract tests for the KING-NPU public pilot manifest."""
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).parents[1]
SCHEMA_PATH = ROOT / "schemas" / "npu-public-pilot-manifest.schema.json"
MANIFEST_PATH = ROOT / "SPIDER-WEB" / "pilot-manifest.json"

SCHEMA = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
MANIFEST = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


class PublicPilotManifestSchemaTests(unittest.TestCase):
    def test_committed_pilot_manifest_matches_schema(self):
        self.assertEqual(list(VALIDATOR.iter_errors(MANIFEST)), [])

    def test_rejects_non_public_scope(self):
        candidate = dict(MANIFEST)
        candidate["scope"] = "all_repositories"
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_rejects_private_or_archived_repository(self):
        candidate = json.loads(json.dumps(MANIFEST))
        candidate["repositories"][0]["visibility"] = "private"
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))
        candidate = json.loads(json.dumps(MANIFEST))
        candidate["repositories"][0]["archived"] = True
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_rejects_invalid_repository_id_and_branch(self):
        candidate = json.loads(json.dumps(MANIFEST))
        candidate["repositories"][0]["repository_id"] = 0
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))
        candidate = json.loads(json.dumps(MANIFEST))
        candidate["repositories"][0]["default_branch"] = ""
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_rejects_unexpected_fields(self):
        candidate = json.loads(json.dumps(MANIFEST))
        candidate["runtime_health"] = "HEALTHY"
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_rejects_invalid_observation_date(self):
        candidate = dict(MANIFEST)
        candidate["observed_on"] = "19-12-2026"
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

    def test_rejects_scope_count_or_repository_count_mismatch(self):
        candidate = dict(MANIFEST)
        candidate["scope_count"] = 14
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))

        candidate = json.loads(json.dumps(MANIFEST))
        candidate["repositories"].pop()
        self.assertTrue(list(VALIDATOR.iter_errors(candidate)))


if __name__ == "__main__":
    unittest.main()
