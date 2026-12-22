"""Offline bridge between the Spider Web graph and the append-only stair ledger.

This module validates references and parent lineage only. It never fetches,
writes, promotes status, or executes repository work.
"""
from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping, Sequence
from typing import Any

from control_plane.event_ledger import EventLedgerError, verify_chain


class SpiderWebStaircaseError(ValueError):
    """Raised when graph, event, or staircase lineage is inconsistent."""


def _canonical_digest(value: Mapping[str, Any]) -> str:
    payload = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def validate_spider_web_staircase(
    graph: Mapping[str, Any],
    events: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Validate graph references and append-only parent lineage for a ledger.

    Node references use canonical ``owner/repository`` identifiers. Edge
    references use the graph's SHA-256 ``edge_id`` values. Event and stair
    parents must already exist earlier in the verified ledger.
    """
    if not isinstance(graph, Mapping):
        raise SpiderWebStaircaseError("graph must be an object")
    if not isinstance(events, Sequence) or isinstance(events, (str, bytes)):
        raise SpiderWebStaircaseError("events must be an ordered sequence")
    if graph.get("mode") != "PLAN_ONLY" or graph.get("public_lane_only") is not True:
        raise SpiderWebStaircaseError("graph must be a public-lane PLAN_ONLY snapshot")
    if graph.get("status") != "GRAPH_BUILT_FOR_REVIEW":
        raise SpiderWebStaircaseError("graph status must be GRAPH_BUILT_FOR_REVIEW")

    fingerprint = graph.get("graph_fingerprint")
    if not isinstance(fingerprint, Mapping):
        raise SpiderWebStaircaseError("graph_fingerprint is required")
    if fingerprint.get("algorithm") != "SHA-256" or fingerprint.get("authenticity_proof") is not False:
        raise SpiderWebStaircaseError("graph fingerprint must be SHA-256 without authenticity claims")
    unsigned_graph = dict(graph)
    unsigned_graph.pop("graph_fingerprint", None)
    if fingerprint.get("digest") != _canonical_digest(unsigned_graph):
        raise SpiderWebStaircaseError("graph fingerprint digest mismatch")

    nodes = graph.get("nodes")
    edges = graph.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        raise SpiderWebStaircaseError("graph nodes and edges must be arrays")
    node_ids: set[str] = set()
    for index, node in enumerate(nodes):
        if not isinstance(node, Mapping):
            raise SpiderWebStaircaseError(f"graph nodes[{index}] must be an object")
        repository = node.get("repository")
        if not isinstance(repository, str) or repository.count("/") != 1 or any(
            not part for part in repository.split("/")
        ):
            raise SpiderWebStaircaseError(f"graph nodes[{index}] has an invalid repository identity")
        if repository in node_ids:
            raise SpiderWebStaircaseError(f"duplicate graph node: {repository}")
        node_ids.add(repository)

    edge_ids: set[str] = set()
    for index, edge in enumerate(edges):
        if not isinstance(edge, Mapping):
            raise SpiderWebStaircaseError(f"graph edges[{index}] must be an object")
        edge_id = edge.get("edge_id")
        if not isinstance(edge_id, str) or len(edge_id) != 64 or any(
            ch not in "0123456789abcdef" for ch in edge_id
        ):
            raise SpiderWebStaircaseError(f"graph edges[{index}] has an invalid edge_id")
        if edge_id in edge_ids:
            raise SpiderWebStaircaseError(f"duplicate graph edge_id: {edge_id}")
        if edge.get("source") not in node_ids or edge.get("target") not in node_ids:
            raise SpiderWebStaircaseError(f"graph edges[{index}] has an unknown endpoint")
        edge_ids.add(edge_id)

    try:
        chain = verify_chain(events)
    except (EventLedgerError, TypeError, KeyError) as exc:
        raise SpiderWebStaircaseError(f"event ledger chain invalid: {exc}") from exc

    seen_events: set[str] = set()
    seen_stairs: dict[str, str | None] = {}
    for index, event in enumerate(events):
        if not isinstance(event, Mapping):
            raise SpiderWebStaircaseError(f"events[{index}] must be an object")
        event_id = event["event_id"]
        parent_event_id = event["parent_event_id"]
        if parent_event_id is not None and parent_event_id not in seen_events:
            raise SpiderWebStaircaseError(
                f"events[{index}] parent_event_id must reference an earlier event"
            )
        seen_events.add(event_id)

        stair_id = event["stair_id"]
        parent_stair_id = event["parent_stair_id"]
        if parent_stair_id is not None and parent_stair_id not in seen_stairs:
            raise SpiderWebStaircaseError(
                f"events[{index}] parent_stair_id must reference an earlier stair"
            )
        if stair_id in seen_stairs and seen_stairs[stair_id] != parent_stair_id:
            raise SpiderWebStaircaseError(
                f"events[{index}] changes the parent of existing stair {stair_id}"
            )
        if stair_id not in seen_stairs:
            seen_stairs[stair_id] = parent_stair_id

        source_repository = event["source_repository"]
        if source_repository not in node_ids:
            raise SpiderWebStaircaseError(
                f"events[{index}] source_repository is not a graph node"
            )
        for repository in event["node_refs"]:
            if repository not in node_ids:
                raise SpiderWebStaircaseError(
                    f"events[{index}] references unknown graph node: {repository}"
                )
        for edge_id in event["edge_refs"]:
            if edge_id not in edge_ids:
                raise SpiderWebStaircaseError(
                    f"events[{index}] references unknown graph edge: {edge_id}"
                )

    return {
        "schema_version": "1.0.0",
        "status": "STAIRCASE_LINKS_VALID_FOR_REVIEW",
        "mode": "OFFLINE_PLAN_ONLY",
        "public_lane_only": True,
        "summary": {
            "events_verified": chain["record_count"],
            "graph_nodes": len(node_ids),
            "graph_edges": len(edge_ids),
            "stairs": len(seen_stairs),
            "parent_event_links": sum(event["parent_event_id"] is not None for event in events),
            "parent_stair_links": sum(event["parent_stair_id"] is not None for event in events),
        },
        "policy": {
            "network_access": False,
            "github_api_access": False,
            "repository_writes": False,
            "status_promotion": False,
            "workflow_dispatch": False,
            "deployment": False,
            "source_authentication": False,
        },
    }
