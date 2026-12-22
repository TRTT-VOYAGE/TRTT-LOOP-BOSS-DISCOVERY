# Evidence Artifact Retrieval Verification Checklist

Parent: PR #311 — Evidence Artifact Retention Index

## Purpose
Record whether a retained artifact can be retrieved and compared with its original capture metadata.

## Retrieval record
- Artifact ID:
- Retention location:
- Original capture record:
- Retrieval timestamp (UTC):
- Retrieved byte count:
- Retrieved SHA-256:
- Original byte count:
- Original SHA-256:
- Retrieval operator:
- Reviewer:

## Verification
- [ ] Retrieved artifact is the expected artifact identity.
- [ ] Byte count comparison completed.
- [ ] Digest comparison completed.
- [ ] Retrieval errors preserved.
- [ ] Original capture record remains unchanged.
- [ ] Any mismatch escalated as an exception.

## Outcome
PASS only when the exact retrieval and comparisons are evidenced. Use FAIL, NOT TESTED, or BLOCKED otherwise.

## Boundary
Successful retrieval and digest comparison do not prove producer identity or immutable custody between captures. No network, credentials, GPU, LOOP, or deployment.