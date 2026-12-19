"""Offline tests for strict KING-NPU public pilot manifest validation."""
import importlib.util
import unittest
from pathlib import Path

MODULE = Path(__file__).parents[1] / "SPIDER-WEB" / "npu_manifest.py"
SPEC = importlib.util.spec_from_file_location("npu_manifest", MODULE)
npu_manifest = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(npu_manifest)


def valid_record(name="TRTT-VOYAGE/Example"):
    return {"full_name": name, "visibility": "public", "archived": False}


class PublicPilotManifestTests(unittest.TestCase):
    def test_valid_manifest_has_no_errors(self):
        manifest = {"scope": "public_pilot_only", "repositories": [valid_record()]}
        self.assertEqual(npu_manifest.validate_public_pilot_manifest(manifest), [])

    def test_rejects_non_object_and_wrong_scope(self):
        self.assertEqual(npu_manifest.validate_public_pilot_manifest(None),
                         ["manifest must be an object"])
        errors = npu_manifest.validate_public_pilot_manifest(
            {"scope": "all_repositories", "repositories": [valid_record()]})
        self.assertIn("manifest scope must be public_pilot_only", errors)

    def test_rejects_empty_or_non_array_repository_list(self):
        for records in ([], {}, None):
            errors = npu_manifest.validate_public_pilot_manifest(
                {"scope": "public_pilot_only", "repositories": records})
            self.assertIn("manifest repositories must be a non-empty array", errors)

    def test_rejects_case_insensitive_duplicate_names(self):
        manifest = {"scope": "public_pilot_only", "repositories": [
            valid_record("TRTT-VOYAGE/Example"),
            valid_record("trtt-voyage/example"),
        ]}
        errors = npu_manifest.validate_public_pilot_manifest(manifest)
        self.assertIn("repositories[1].full_name duplicates an earlier repository", errors)

    def test_rejects_malformed_names(self):
        for name in ("owner", "/repo", "owner/", "owner/repo/extra",
                     "owner/repo name", "owner/..", "owner/repo?"):
            with self.subTest(name=name):
                errors = npu_manifest.validate_public_pilot_manifest(
                    {"scope": "public_pilot_only", "repositories": [valid_record(name)]})
                self.assertTrue(any("full_name must be a valid" in item for item in errors))

    def test_rejects_private_and_archived_entries(self):
        record = valid_record()
        record["visibility"] = "private"
        record["archived"] = True
        errors = npu_manifest.validate_public_pilot_manifest(
            {"scope": "public_pilot_only", "repositories": [record]})
        self.assertIn("repositories[0].visibility must be public", errors)
        self.assertIn("repositories[0].archived must be false", errors)

    def test_reports_multiple_errors_deterministically(self):
        manifest = {"scope": "wrong", "repositories": [
            valid_record("owner/repo"), valid_record("OWNER/REPO")]}
        first = npu_manifest.validate_public_pilot_manifest(manifest)
        second = npu_manifest.validate_public_pilot_manifest(manifest)
        self.assertEqual(first, second)
        self.assertEqual(len(first), 2)


if __name__ == "__main__":
    unittest.main()
