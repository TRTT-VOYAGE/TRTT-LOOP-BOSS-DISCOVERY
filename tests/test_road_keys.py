"""Regression tests for the public 104-repository road-key index."""
from __future__ import annotations

import copy
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_road_keys", ROOT / "scripts" / "validate_road_keys.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class RoadKeyValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payload = MODULE.json.loads(MODULE.DEFAULT_INDEX.read_text(encoding="utf-8"))

    def test_current_104_repository_index_passes(self):
        self.assertEqual(MODULE.validate(self.payload), [])

    def test_duplicate_route_key_is_rejected(self):
        payload = copy.deepcopy(self.payload)
        payload["repositories"][1]["route_key"] = payload["repositories"][0]["route_key"]
        self.assertTrue(any("duplicate route keys" in item for item in MODULE.validate(payload)))

    def test_route_cannot_point_to_another_repository(self):
        payload = copy.deepcopy(self.payload)
        payload["repositories"][1]["registration_pr_url"] = "https://github.com/TRTT-VOYAGE/WRONG/pull/6"
        self.assertTrue(any("registration PR URL" in item for item in MODULE.validate(payload)))

    def test_runtime_cannot_be_claimed_ready(self):
        payload = copy.deepcopy(self.payload)
        payload["repositories"][1]["runtime_connectivity"] = "PASS"
        self.assertTrue(any("runtime connectivity" in item for item in MODULE.validate(payload)))

    def test_build_gate_cannot_be_opened_by_registry_only(self):
        payload = copy.deepcopy(self.payload)
        payload["readiness_contract"]["build_gate"] = "PASS"
        self.assertTrue(any("build gate" in item for item in MODULE.validate(payload)))

    def test_secret_material_is_rejected(self):
        payload = copy.deepcopy(self.payload)
        payload["repositories"][1]["secret_material_present"] = True
        self.assertTrue(any("secret_material_present" in item for item in MODULE.validate(payload)))


if __name__ == "__main__":
    unittest.main()
