# Evidence Sufficiency Rubric

Parent: PR #312 — Evidence Claim-to-Proof Traceability Register

## Purpose
Help reviewers decide whether the evidence cited for a claim is sufficient for that claim's exact wording.

| Dimension | Review question | Evidence expected | Result |
|---|---|---|---|
| Identity | Is the artifact uniquely identified? | Stable ID/path and revision | NOT TESTED |
| Integrity | Do bytes match recorded digest and size? | Independent recomputation | NOT TESTED |
| Authenticity | Is the producer trusted? | Verified identity/signature chain | NOT TESTED |
| Accuracy | Does the source support the factual claim? | Authoritative source and method | NOT TESTED |
| Freshness | Is the observation current enough? | Timestamp and explicit freshness threshold | NOT TESTED |
| Custody | Is retention/access history adequate? | Audited retention controls | NOT TESTED |
| Scope | Does evidence support no more than the claim states? | Claim-to-evidence mapping | NOT TESTED |

## Decision rule
A claim is PASS only when every dimension required by that claim has direct supporting evidence. Missing dimensions remain NOT TESTED or BLOCKED. Digest agreement alone supports integrity comparison only.

## Boundary
This rubric is a review aid and does not provide any evidence itself. No live discovery, GPU, LOOP, network, or deployment.