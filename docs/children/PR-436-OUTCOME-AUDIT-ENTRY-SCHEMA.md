# Outcome Audit Entry Schema

BISMILLAH FIRST. TRUTH ALWAYS. DELETION ZERO.

## Lineage
Parent: PR #436 (merged). One of exactly two distinct child nodes.

## Required fields
record_id, parent_record_id, repository, pull_request, commit_sha, case_id, criterion_id, expected, observed, evidence_refs, status, reviewer, timestamp_utc, and successor_record_id.

## Validation rules
IDs must be stable and unique within the ledger. Timestamps must include timezone. Status must be one of PASS, FAIL, NOT TESTED, TODO, or BLOCKED. Unknown values remain explicitly unknown. Evidence references must resolve to retained artifacts.

## Append-only behavior
A correction is a new record linked to the prior record. Do not overwrite or delete prior audit entries. Schema validation checks structure, not truth or authenticity.

## Scope
Schema guidance only; no runtime activation.