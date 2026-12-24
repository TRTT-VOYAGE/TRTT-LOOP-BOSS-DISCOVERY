"""Regression tests for the Promotion PR contract validator."""
from __future__ import annotations

import unittest

from tools.promotion_pr_contract import extract_sections, validate_pr_body

REPOSITORY = "TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY"
VALID_BODY = """## Owner idea
The Owner requests evidence-backed compounding PR work with one meaningful task per repository.

## DIAMOND KING idea
Add a deterministic CI guard that rejects PR descriptions missing distinct ideas or evidence fields.

## Repository and task
TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY — validate paired ideas and exact-head evidence in each Promotion PR.

## Acceptance criteria
- Missing or duplicate required sections fail closed.
- Identical Owner and assistant ideas are rejected.
- The target repository and exact-head evidence boundary are required.

## Evidence and validation
Exact-head CI result: NOT TESTED until the pull-request workflow reports against the immutable PR head. Unit tests are included and workflow execution will be observed after opening the PR.
"""


class PromotionPRContractTests(unittest.TestCase):
    def test_accepts_complete_distinct_promotion_record(self):
        self.assertEqual(validate_pr_body(VALID_BODY, REPOSITORY), [])

    def test_rejects_missing_required_section(self):
        body = VALID_BODY.replace("## Evidence and validation", "### Evidence and validation")
        self.assertTrue(any("missing required section" in error for error in validate_pr_body(body, REPOSITORY)))

    def test_rejects_duplicate_required_section(self):
        body = VALID_BODY + "\n## Owner idea\nA second Owner idea is not allowed.\n"
        self.assertTrue(any("duplicate required section" in error for error in validate_pr_body(body, REPOSITORY)))

    def test_rejects_identical_owner_and_assistant_ideas(self):
        body = VALID_BODY.replace(
            "Add a deterministic CI guard that rejects PR descriptions missing distinct ideas or evidence fields.",
            "The Owner requests evidence-backed compounding PR work with one meaningful task per repository.",
        )
        self.assertTrue(any("must be distinct" in error for error in validate_pr_body(body, REPOSITORY)))

    def test_rejects_wrong_repository(self):
        self.assertTrue(any("exact target repository" in error for error in validate_pr_body(VALID_BODY, "TRTT-VOYAGE/OTHER")))

    def test_rejects_acceptance_criteria_without_list_items(self):
        body = VALID_BODY.replace(
            "- Missing or duplicate required sections fail closed.\n- Identical Owner and assistant ideas are rejected.\n- The target repository and exact-head evidence boundary are required.",
            "All criteria are satisfied.",
        )
        self.assertTrue(any("at least one list item" in error for error in validate_pr_body(body, REPOSITORY)))

    def test_rejects_evidence_without_exact_head_boundary(self):
        body = VALID_BODY.replace("Exact-head CI result", "CI result")
        self.assertTrue(any("exact-head" in error for error in validate_pr_body(body, REPOSITORY)))

    def test_empty_body_fails_closed(self):
        self.assertTrue(any("empty" in error for error in validate_pr_body("", REPOSITORY)))

    def test_extract_sections_only_returns_unique_sections(self):
        sections, errors = extract_sections(VALID_BODY)
        self.assertEqual(errors, [])
        self.assertIn("Owner idea", sections)
        self.assertEqual(len(sections), 5)


if __name__ == "__main__":
    unittest.main()
