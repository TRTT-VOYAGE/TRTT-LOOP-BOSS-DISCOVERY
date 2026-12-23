# Evidence Provenance Record Schema

**Parent PR:** #681  
**Parent merge commit:** `b1d596569df3a0be8ef1e59e929541cd59d7fd45`  
**Child position:** 1 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Required record fields
- evidence_id: stable, non-secret identifier;
- source_type and source_reference: where the evidence originated;
- captured_at and observed_at: distinguish capture time from event time;
- collector_or_system: accountable source role or system;
- integrity_method and digest: when technically available;
- scope: system, workflow, operation and bounded period;
- access_classification and retention_class;
- limitations, missing fields and known transformations;
- supersedes or correction_reference, when applicable.

## Provenance rules
- Preserve the original source reference and record each transformation.
- Never invent a digest or imply immutability when it was not verified.
- Mark unavailable provenance as NOT VERIFIED.
- Keep secrets, credentials and personal data out of public evidence records.
- Corrections append a new record linked to the prior version.

## Acceptance criteria
- Required fields are defined and machine-readable in principle.
- Unknown values remain explicit rather than inferred.
- Evidence identity is stable across reassessments.
- The schema does not itself attest that evidence is authentic.

## Verification boundary
Documentation-only schema. No source systems, evidence stores or production telemetry were accessed.
