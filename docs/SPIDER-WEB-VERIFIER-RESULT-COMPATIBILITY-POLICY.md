# Verifier Result Compatibility and Change Policy

Parent: PR #303 — CLI Result Field Reference

## Purpose
Set review expectations when the verifier's machine-readable result evolves.

## Compatibility policy
- Document the exact verifier commit or release associated with every captured result.
- Additive optional fields may be tolerated by consumers that safely ignore unknown fields.
- Renaming or removing a field, changing a field type, changing exit-code meaning, or moving data between stdout and stderr is a breaking change.
- A breaking change requires a separate proposal, tests, updated reference documentation, and an explicit migration note.
- Historical evidence remains interpreted under the contract in force when it was produced.

## Review evidence
For each proposed change, retain:
- old and new example outputs, clearly labelled illustrative or observed;
- tests covering old and new behavior;
- exact commit identifiers;
- compatibility decision and reviewer;
- known consumer impact.

## Preservation
Do not overwrite historical output examples or prior review records. Add a new dated record and link it to the prior decision.

## Boundary
This policy is governance guidance. It does not claim that a versioned schema or compatibility test suite currently exists, and it does not authorize network, GPU, LOOP, deployment, or secret access.