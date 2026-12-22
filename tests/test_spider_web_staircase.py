import unittest
from datetime import datetime, timezone

from control_plane.event_ledger import append_event
from control_plane.repository_graph import build_repository_graph
from control_plane.spider_web_staircase import (
    SpiderWebStaircaseError,
    validate_spider_web_staircase,
)

NOW = datetime(2026, 12, 22, 12, 0, tzinfo=timezone.utc)


def evidence(repository, evidence_id):
    return {
        "schema_version": "1.0.0",
        "evidence_id": evidence_id,
        "repository": repository,
        "visibility": "PUBLIC",
        "claim_type": "REPOSITORY_IDENTITY",
        "status": "DISCOVERED",
        "source": {
            "kind": "GITHUB_CONTENT_READBACK",
            "locator": "README.md",
            "observed_at": "2026-12-22T11:00:00Z",
            "sha256": None,
        },
        "verification": {
            "method": "NONE",
            "outcome": "NOT_TESTED",
            "verifier": None,
            "verified_at": None,
            "artifact_sha256": None,
        },
    }


def event(event_id, stair_id, parent_stair_id, parent_event_id, node_refs, edge_refs):
    return {
        "event_id": event_id,
        "event_type": "STAIR_VALIDATION",
        "schema_version": "1.0.0",
        "observed_at": "2026-12-22T12:00:00Z",
        "source_repository": "TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY",
        "source_ref": "commit:abc123",
        "work_item_id": "SPIDER-WEB-STAIR-001",
        "attempt_id": f"ATTEMPT-{event_id}",
        "idempotency_key": f"KEY-{event_id}",
        "parent_event_id": parent_event_id,
        "previous_record_digest": None,
        "outcome": "SUCCESS",
        "evidence_status": "PASS",
        "stair_id": stair_id,
        "parent_stair_id": parent_stair_id,
        "node_refs": node_refs,
        "edge_refs": edge_refs,
        "blocker": None,
        "next_action": "Continue after Owner review",
    }


class SpiderWebStaircaseTests(unittest.TestCase):
    def setUp(self):
        self.graph = build_repository_graph(
            [
                evidence("TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY", "E-1"),
                evidence("TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE", "E-2"),
            ],
            [{
                "source": "TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY",
                "target": "TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE",
                "relationship_type": "DOCUMENTED_REFERENCE",
                "evidence_ref": "source:README.md",
            }],
            now=NOW,
        )
        self.edge_id = self.graph["edges"][0]["edge_id"]
        first, _ = append_event([], event(
            "EV-1", "STAIR-1", None, None,
            ["TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY"], [self.edge_id],
        ))
        self.events, _ = append_event(first, event(
            "EV-2", "STAIR-2", "STAIR-1", "EV-1",
            ["TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE"], [],
        ))

    def test_valid_graph_and_staircase_lineage(self):
        result = validate_spider_web_staircase(self.graph, self.events)
        self.assertEqual(result["status"], "STAIRCASE_LINKS_VALID_FOR_REVIEW")
        self.assertEqual(result["summary"]["events_verified"], 2)
        self.assertEqual(result["summary"]["stairs"], 2)
        self.assertFalse(result["policy"]["repository_writes"])

    def test_rejects_unknown_node_reference(self):
        first, _ = append_event([], {
            key: value for key, value in self.events[0].items()
            if key != "record_digest"
        })
        changed = {
            key: value for key, value in self.events[1].items()
            if key not in {"record_digest", "previous_record_digest"}
        }
        changed["node_refs"] = ["TRTT-VOYAGE/UNKNOWN"]
        altered, _ = append_event(first, changed)
        with self.assertRaisesRegex(SpiderWebStaircaseError, "unknown graph node"):
            validate_spider_web_staircase(self.graph, altered)

    def test_rejects_missing_parent_stair(self):
        invalid, _ = append_event([], event(
            "EV-1", "STAIR-1", "MISSING", None,
            ["TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY"], [],
        ))
        with self.assertRaisesRegex(SpiderWebStaircaseError, "earlier stair"):
            validate_spider_web_staircase(self.graph, invalid)

    def test_rejects_graph_fingerprint_tampering(self):
        tampered = {**self.graph, "nodes": []}
        with self.assertRaisesRegex(SpiderWebStaircaseError, "fingerprint digest mismatch"):
            validate_spider_web_staircase(tampered, self.events)


if __name__ == "__main__":
    unittest.main()
