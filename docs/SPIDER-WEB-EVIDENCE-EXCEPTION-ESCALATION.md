# Evidence Exception and Escalation Protocol

Parent: PR #305 — Evidence Claim Boundary Matrix

## Purpose
Handle evidence gaps, contradictions, and integrity failures without overstating conclusions.

## Exception classes
- Missing artifact: required file or stream is unavailable.
- Digest mismatch: observed bytes differ from supplied digest.
- Metadata mismatch: byte count, path, or artifact identity conflicts.
- Identity gap: producer authenticity is not established.
- Freshness gap: no authoritative timestamped source observation exists.
- Retention gap: immutable custody cannot be demonstrated.
- Execution gap: no auditable record supports a claimed run or deployment.

## Response procedure
1. Preserve original evidence and failed results.
2. Assign a unique exception ID and record UTC time, reviewer, exact inputs, and affected claim.
3. Set FAIL only when a contradiction is demonstrated; otherwise use NOT TESTED or BLOCKED.
4. Prevent dependent claims from being promoted to PASS.
5. Create a separate follow-up issue or PR when correction is needed.
6. Re-review using a new record after correction; never overwrite the earlier exception.
7. Escalate unresolved identity, authorization, or retention gaps to the repository Owner.

## Closure criteria
Resolve an exception only when new evidence directly addresses the original gap and the new review record is linked. Historical exception records remain preserved.

## Boundary
This protocol does not authorize bypassing review, expanding privileges, accessing secrets, running a crawler, activating GPU or LOOP, or deploying changes.