import unittest
from datetime import datetime, timezone

from control_plane.fresh_batch_contract import REQUIRED_WORKFLOWS, validate_fresh_batch

NOW = datetime(2026, 12, 22, 12, 0, tzinfo=timezone.utc)
REPO = "TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY"
SHA = "a" * 40


def manifest():
    return {
        "schema_version": "1.0.0",
        "batch_id": "FRESH-GOLDEN-CHILD-01",
        "status": "ACTIVE",
        "owner_batch_authorized": True,
        "authorized_by": "ABU TAHER",
        "authorization_ref": "https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/pull/283",
        "authorized_at": "2026-12-22T10:00:00Z",
        "expires_at": "2026-12-23T10:00:00Z",
        "repository": REPO,
        "target_base": "main",
        "merge_method": "squash",
        "required_workflows": list(REQUIRED_WORKFLOWS),
        "private_repository_data_included": False,
        "execution_policy": {
            "merge_authorized": True,
            "force_push": False,
            "branch_deletion": False,
            "cross_repository_writes": False,
            "deployment": False,
        },
        "prs": [{"number": 300, "branch": "feat/child-300", "head_sha": SHA}],
    }


class FreshBatchContractTests(unittest.TestCase):
    def test_valid_bounded_owner_authorized_batch_passes(self):
        self.assertTrue(validate_fresh_batch(manifest(), REPO, now=NOW))

    def test_rejects_wrong_runtime_repository(self):
        with self.assertRaisesRegex(ValueError, "runtime repository"):
            validate_fresh_batch(manifest(), "TRTT-VOYAGE/OTHER", now=NOW)

    def test_rejects_retired_batch(self):
        data = manifest()
        data["status"] = "RETIRED"
        with self.assertRaisesRegex(ValueError, "ACTIVE"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_requires_explicit_owner_authorization(self):
        data = manifest()
        data["owner_batch_authorized"] = False
        with self.assertRaisesRegex(ValueError, "Owner authorization"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_requires_public_authorization_reference(self):
        data = manifest()
        data["authorization_ref"] = "private://approval"
        with self.assertRaisesRegex(ValueError, "public GitHub"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_rejects_expired_authorization(self):
        data = manifest()
        data["expires_at"] = "2026-12-22T11:59:59Z"
        with self.assertRaisesRegex(ValueError, "expired"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_rejects_naive_timestamps(self):
        data = manifest()
        data["authorized_at"] = "2026-12-22T10:00:00"
        with self.assertRaisesRegex(ValueError, "timezone"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_rejects_non_main_target(self):
        data = manifest()
        data["target_base"] = "release"
        with self.assertRaisesRegex(ValueError, "main"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_rejects_private_data(self):
        data = manifest()
        data["private_repository_data_included"] = True
        with self.assertRaisesRegex(ValueError, "private"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_rejects_unsafe_execution_policy(self):
        data = manifest()
        data["execution_policy"]["force_push"] = True
        with self.assertRaisesRegex(ValueError, "force_push"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_requires_merge_authorization(self):
        data = manifest()
        data["execution_policy"]["merge_authorized"] = False
        with self.assertRaisesRegex(ValueError, "explicitly authorize"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_rejects_duplicate_pr_numbers_and_branches(self):
        data = manifest()
        data["prs"].append({"number": 300, "branch": "feat/child-301", "head_sha": "b" * 40})
        with self.assertRaisesRegex(ValueError, "unique"):
            validate_fresh_batch(data, REPO, now=NOW)
        data = manifest()
        data["prs"].append({"number": 301, "branch": "feat/child-300", "head_sha": "b" * 40})
        with self.assertRaisesRegex(ValueError, "branches must be unique"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_rejects_bad_sha_and_main_branch(self):
        data = manifest()
        data["prs"][0]["head_sha"] = "not-a-sha"
        with self.assertRaisesRegex(ValueError, "40-character"):
            validate_fresh_batch(data, REPO, now=NOW)
        data = manifest()
        data["prs"][0]["branch"] = "main"
        with self.assertRaisesRegex(ValueError, "non-main"):
            validate_fresh_batch(data, REPO, now=NOW)

    def test_batch_is_bounded(self):
        data = manifest()
        data["prs"] = [{"number": i + 1, "branch": f"feat/item-{i}", "head_sha": SHA} for i in range(26)]
        with self.assertRaisesRegex(ValueError, "between 1 and 25"):
            validate_fresh_batch(data, REPO, now=NOW)


if __name__ == "__main__":
    unittest.main()
