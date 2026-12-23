# Evidence Transformation and Chain-of-Custody Rules

**Parent PR:** #685  
**Parent merge commit:** `3065a3cfd2d0b2ad30a5bf3068a1e80d1a04c266`  
**Child position:** 2 of exactly 2  
**Status:** Proposed specification  
**Retention:** Append-only; deletion zero

## Transformation record
For each derivative, record the source evidence_id, transformation type, tool or process version, operator role, timestamp, output reference, integrity metadata where available, and limitations.

## Rules
- Never replace an original with a transformed copy.
- Link every derivative to its source and prior transformation.
- State whether transformation is lossless, lossy or unknown.
- Record redaction or filtering without publishing removed sensitive values.
- Re-run integrity checks where appropriate; do not assume source integrity carries over.

## Acceptance
A reviewer can trace each derivative back to its source and understand what changed. Missing links remain BLOCKED or NOT VERIFIED.

## Verification boundary
Documentation-only chain-of-custody rules. No files were transformed.
