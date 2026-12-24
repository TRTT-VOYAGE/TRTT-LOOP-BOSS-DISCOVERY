import unittest

from control_plane.t25.evidence_status_guard import validate_evidence_status


class TestEvidenceStatusGuard(unittest.TestCase):
    def test_valid_status_is_returned_without_promotion(self):
        self.assertEqual(
            validate_evidence_status("DISCOVERED"),
            {"status": "DISCOVERED", "promotion_performed": False},
        )

    def test_unknown_status_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown evidence status"):
            validate_evidence_status("VERIFIED")

    def test_non_string_values_are_rejected_with_value_error(self):
        for value in (None, 1, [], {}, True, (), set(), frozenset(), b"DISCOVERED"):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "unknown evidence status"):
                    validate_evidence_status(value)
