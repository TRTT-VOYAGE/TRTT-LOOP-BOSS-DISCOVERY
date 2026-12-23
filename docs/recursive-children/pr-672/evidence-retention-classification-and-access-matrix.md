# Evidence Retention Classification and Access Matrix

Parent PR: #672
Parent merge commit: `b6e9d0e355bead199ac642dce8fb5a6f1b06187b`
Child position: 1 of exactly 2

## Classification
- PUBLIC_METADATA: safe identifiers and non-sensitive summaries.
- INTERNAL_EVIDENCE: operational records requiring authenticated access.
- RESTRICTED_SECURITY: security findings and sensitive incident context.
- SECRET_MATERIAL: credentials and keys; never copy into this evidence ledger.

## Access matrix
For each class, define approved readers, writers, retention basis, export constraints and review cadence. Default to least privilege. If classification is unknown, restrict access pending review.

## Retention rules
Retain provenance and correction links for the approved period. Record legal or policy holds separately. Expiry of a retention period must follow an authorized retention process; this specification does not authorize deletion.

## Acceptance criteria
Classification is explicit, access is least-privilege, secret material is excluded, and exceptions are recorded.

## Verification boundary
Policy proposal only. No repository or storage permissions were changed or tested.