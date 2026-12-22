# Evidence Claim-to-Proof Traceability Register

Parent: PR #305 — Evidence Claim Boundary Matrix

## Purpose
Make each operational claim traceable to a specific evidence item and prevent a digest check from being used to support unrelated claims.

## Traceability record
| Claim ID | Claim | Required evidence | Evidence reference | Result | Reviewer |
|---|---|---|---|---|---|
| C-01 | File byte count matches supplied metadata | Exact file and verifier output | | NOT TESTED | |
| C-02 | File digest matches supplied metadata | Exact file and verifier output | | NOT TESTED | |
| C-03 | Producer identity is authenticated | Trusted identity binding and verified signature | | NOT TESTED | |
| C-04 | Source content is factually accurate | Independent authoritative source evidence | | NOT TESTED | |
| C-05 | Source content is current | Timestamped source observation and freshness rule | | NOT TESTED | |
| C-06 | Artifact retention is immutable | Independently audited immutable-retention control | | NOT TESTED | |
| C-07 | Live discovery or deployment occurred | Authorized execution record and verified outcome | | NOT TESTED | |

## Review rules
1. One evidence item may support only the claims it actually measures.
2. Record missing evidence as NOT TESTED or BLOCKED.
3. Keep claim wording narrow and observable.
4. Link evidence by exact identifier and digest where available.
5. Add a new traceability record when evidence changes; preserve prior mappings.

## Boundary
This register is a review aid, not a source of proof. It does not authorize live discovery, workflow dispatch, GPU, LOOP, deployment, or secret access.