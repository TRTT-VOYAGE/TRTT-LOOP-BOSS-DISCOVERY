import json
import tempfile
import unittest
from pathlib import Path

from control_plane.event_ledger import (
    EventLedgerError, append_event, append_jsonl, seal_event, verify_chain,
)

BASE = {
    "event_id": "EV-001",
    "event_type": "VALIDATION_ATTEMPT",
    "schema_version": "1.0.0",
    "observed_at": "2026-12-22T10:00:00Z",
    "source_repository": "TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY",
    "source_ref": "https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/commit/abc123",
    "work_item_id": "DISCOVERY-LOOP-001",
    "attempt_id": "ATTEMPT-001",
    "idempotency_key": "source-event-001",
    "parent_event_id": None,
    "previous_record_digest": None,
    "outcome": "PARTIAL",
    "evidence_status": "NOT TESTED",
    "stair_id": "STAIR-001",
    "parent_stair_id": None,
    "node_refs": ["discovery"],
    "edge_refs": [],
    "blocker": "Automated validation not yet authorized",
    "next_action": "Review workflow side effects",
}

class EventLedgerTests(unittest.TestCase):
    def test_append_and_verify_chain(self):
        records, result = append_event([], BASE)
        self.assertEqual(result["result"], "APPENDED")
        self.assertTrue(verify_chain(records)["valid"])
        self.assertEqual(records[0]["previous_record_digest"], None)

    def test_duplicate_delivery_is_idempotent(self):
        records, _ = append_event([], BASE)
        duplicate, result = append_event(records, BASE)
        self.assertEqual(result["result"], "DUPLICATE_NO_APPEND")
        self.assertEqual(duplicate, records)

    def test_distinct_attempts_are_preserved(self):
        first, _ = append_event([], BASE)
        second_event = {**BASE, "event_id": "EV-002", "attempt_id": "ATTEMPT-002",
                        "idempotency_key": "source-event-002", "parent_event_id": "EV-001"}
        second, result = append_event(first, second_event)
        self.assertEqual(result["record_count"], 2)
        self.assertEqual(second[1]["previous_record_digest"], first[0]["record_digest"])

    def test_tampered_record_is_rejected(self):
        records, _ = append_event([], BASE)
        tampered = [dict(records[0])]
        tampered[0]["outcome"] = "SUCCESS"
        with self.assertRaisesRegex(EventLedgerError, "digest mismatch"):
            verify_chain(tampered)

    def test_duplicate_event_id_with_new_key_is_rejected(self):
        records, _ = append_event([], BASE)
        event = {**BASE, "idempotency_key": "different-delivery"}
        with self.assertRaisesRegex(EventLedgerError, "event_id already exists"):
            append_event(records, event)

    def test_progress_requires_a_metric(self):
        with self.assertRaisesRegex(EventLedgerError, "supplied together"):
            append_event([], {**BASE, "progress_delta": 0.1})

    def test_private_identity_is_rejected(self):
        with self.assertRaises(EventLedgerError):
            append_event([], {**BASE, "source_repository": "private-repo"})

    def test_jsonl_appends_without_replacing_prior_record(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "events.jsonl"
            append_jsonl(path, BASE)
            before = path.read_bytes()
            event = {**BASE, "event_id": "EV-002", "attempt_id": "ATTEMPT-002",
                     "idempotency_key": "source-event-002"}
            append_jsonl(path, event)
            after = path.read_bytes()
            self.assertTrue(after.startswith(before))
            self.assertEqual(len([json.loads(line) for line in after.splitlines()]), 2)

if __name__ == "__main__":
    unittest.main()
