# Verifier Rollback Trigger Threshold Matrix

Parent: PR #345 — Verifier Migration Rollback Record

## Purpose
Make rollback triggers explicit and evidence-based before a migration is approved.

| Signal | Threshold | Observation window | Evidence source | Decision |
|---|---|---|---|---|
| Integrity mismatch | Any confirmed mismatch | Immediate | Digest comparison | STOP / REVIEW |
| Schema incompatibility | Any unsupported required field | Test run | Contract suite | NO-GO |
| Verification failure | Agreed failure threshold | Defined window | Exact workflow run | REVIEW |
| Data loss/corruption | Any confirmed instance | Immediate | Reconciliation record | ROLLBACK |
| Missing observability | Required signal unavailable | Preflight | Readiness checklist | BLOCKED |

## Rules
Threshold values must be approved and populated for the actual system. Do not invent numerical thresholds. Rollback decisions require Owner authority and recorded evidence.

## Boundary
Policy template only; no rollback action is executed.