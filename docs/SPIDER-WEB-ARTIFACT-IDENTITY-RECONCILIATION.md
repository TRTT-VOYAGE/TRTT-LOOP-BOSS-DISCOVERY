# Artifact Identity Reconciliation Checklist

Parent: PR #325 — Evidence Artifact Retrieval Verification Checklist

## Reconciliation fields
- Original artifact ID:
- Original path:
- Original capture revision:
- Original digest and byte count:
- Retrieved artifact ID/path:
- Retrieval time (UTC):
- Retrieved digest and byte count:
- Storage location reference:

## Checks
- [ ] Artifact identity matches the original record.
- [ ] Path changes are explained and linked.
- [ ] Byte count comparison is exact.
- [ ] Digest comparison is independently recomputed.
- [ ] Retrieval errors or substitutions are preserved.
- [ ] Any mismatch has a separate exception record.

## Outcome
PASS / FAIL / NOT TESTED / BLOCKED — scope the conclusion to this artifact and retrieval event.

## Boundary
Matching identifiers and digests do not prove producer authenticity or custody between observations.