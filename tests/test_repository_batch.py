import unittest
from control_plane.repository_batch import validate_batch, batch_status

def target(name="TRTT-VOYAGE/example", **overrides):
    value = {
        "repository": name, "repository_id": 123, "visibility": "PUBLIC",
        "default_branch": "main", "head_sha": "a" * 40,
        "portfolio_lane": "FIRST_PARTY", "fork_parent": None,
        "license": "MIT", "dependencies": [], "pr_url": None,
        "pr_head_sha": None, "checks_status": "NOT_RUN",
        "owner_review_ref": None, "merge_delegation_ref": None,
        "merge_sha": None, "readback_status": "NOT_RUN", "status": "PLANNED"
    }
    value.update(overrides)
    return value

def batch(targets=None):
    rows = targets if targets is not None else [target()]
    return {"schema_version": "1.0.0", "batch_id": "TRTT-BATCH-001",
            "batch_sequence": 1, "batch_size": len(rows),
            "inventory_snapshot": "public-inventory:sha256:abc123",
            "status": "PLANNED", "targets": rows}

class RepositoryBatchTests(unittest.TestCase):
    def test_valid_single_target(self):
        self.assertEqual(validate_batch(batch()), [])

    def test_rejects_more_than_ten_targets(self):
        self.assertIn("targets must contain 1 to 10 repositories",
                      validate_batch(batch([target(f"TRTT-VOYAGE/r{i}") for i in range(11)])))

    def test_rejects_private_target(self):
        errors = validate_batch(batch([target(visibility="PRIVATE")]))
        self.assertTrue(any("must be PUBLIC" in item for item in errors))

    def test_rejects_duplicate_case_insensitive_repository(self):
        errors = validate_batch(batch([target(), target("trtt-voyage/EXAMPLE")]))
        self.assertTrue(any("duplicate repository" in item for item in errors))

    def test_fork_requires_parent(self):
        errors = validate_batch(batch([target(portfolio_lane="FORK")]))
        self.assertTrue(any("fork_parent is required" in item for item in errors))

    def test_unknown_license_blocks_admission(self):
        errors = validate_batch(batch([target(license="UNKNOWN")]))
        self.assertTrue(any("license must be verified" in item for item in errors))

    def test_admitted_requires_checks_pass(self):
        errors = validate_batch(batch([target(status="ADMITTED")]))
        self.assertTrue(any("cannot advance without passing checks" in item for item in errors))

    def test_pass_requires_full_merge_evidence(self):
        errors = validate_batch(batch([target(status="PASS", checks_status="PASS")]))
        self.assertTrue(any("PASS requires PR" in item for item in errors))

    def test_batch_status_is_blocked_on_invalid_record(self):
        self.assertEqual(batch_status(batch([target(visibility="PRIVATE")])), "BLOCKED")

if __name__ == "__main__":
    unittest.main()
