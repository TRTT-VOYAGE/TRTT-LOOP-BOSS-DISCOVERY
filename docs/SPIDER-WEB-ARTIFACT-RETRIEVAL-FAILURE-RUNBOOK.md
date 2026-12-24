# Artifact Retrieval Failure Runbook

Parent: PR #325 — Evidence Artifact Retrieval Verification Checklist

## Response sequence
1. Preserve the retrieval error and exact requested artifact reference.
2. Do not overwrite or replace the original index entry.
3. Confirm whether the failure is access, missing object, path mismatch, or transport failure.
4. Record the system and policy revision used for retrieval.
5. Mark the artifact NOT TESTED or BLOCKED until evidence is available.
6. Open a separate exception record and assign the accountable Owner.
7. Re-run retrieval only under approved access and record it as a new event.

## Prohibited shortcuts
Do not substitute a similarly named file, fabricate a digest, or claim successful retrieval from metadata alone.

## Boundary
Manual guidance only; no storage or network operation is performed.