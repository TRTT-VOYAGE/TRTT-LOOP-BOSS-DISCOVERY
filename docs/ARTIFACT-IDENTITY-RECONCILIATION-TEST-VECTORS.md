# Artifact Identity Reconciliation Test Vectors

Parent: PR #351 — Artifact Identity Reconciliation Checklist

## Synthetic vectors
| Vector | Repository | Path | Commit | Digest | Expected result |
|---|---|---|---|---|---|
| IDV-001 | same | same | same | same | MATCHED |
| IDV-002 | same | same | different | different | DISTINCT revision |
| IDV-003 | different | same | same text | same | DISTINCT repository artifact |
| IDV-004 | same | different | same | same | CONFLICT / investigate |
| IDV-005 | missing | same | missing | missing | INSUFFICIENT EVIDENCE |

## Test requirements
Use synthetic identifiers only. Validate that the reconciler preserves both source records and records its reasoning. Never collapse records solely because their titles or contents look similar.

## Boundary
Test vectors only; no reconciler is executed.