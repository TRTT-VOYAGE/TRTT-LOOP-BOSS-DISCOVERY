# Replay Integrity Failure Classification

Parent PR: #671
Parent merge commit: `6fe92f84df4fbb96a6077a2aab3f0fa61c3b6599`
Child position: 1 of exactly 2

## Failure classes
- SOURCE_MISSING: referenced evidence cannot be retrieved.
- REVISION_DRIFT: observed source revision differs from pinned revision.
- DIGEST_MISMATCH: recomputed digest differs from recorded digest.
- PROVENANCE_GAP: collection method or timestamp is absent.
- ID_COLLISION: one evidence identifier maps to conflicting records.
- SECRET_EXPOSURE: evidence contains a credential or secret.
- CORRECTION_CHAIN_BROKEN: correction references are incomplete.

## Handling
Record the class, affected evidence IDs, detection time, rule-set version and supporting references. Do not silently normalize, overwrite or delete the original record. Secret exposure requires access-controlled incident handling; do not copy the secret into the report.

## Acceptance criteria
Each class has a deterministic detection rule, expected status and remediation owner. Unknown conditions remain NOT VERIFIED.

## Verification boundary
Proposed documentation only. No validator or live evidence store was tested.