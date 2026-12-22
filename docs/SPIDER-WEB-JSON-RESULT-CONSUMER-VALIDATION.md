# JSON Result Consumer Validation Checklist

Parent: PR #303 — CLI Result Field Reference

## Purpose
Provide a deterministic review checklist for software or operators consuming verifier JSON.

## Validation sequence
1. Confirm the process exit code before interpreting either stream.
2. On documented success, parse stdout as JSON and require an object root.
3. Validate each required field's exact type; booleans must not be accepted as strings or integers.
4. Confirm each expected artifact has an individual result.
5. Compare observed byte counts and SHA-256 values with the supplied evidence metadata.
6. Reject duplicate artifact identities or ambiguous path mappings.
7. Preserve unrecognized fields for review; do not invent meanings for them.
8. On failure, preserve stderr and do not treat partial stdout as a successful result.

## Outcome mapping
- PASS: all required checks are present and match.
- FAIL: a required comparison or structural check demonstrably fails.
- NOT TESTED: required evidence or a defined contract is absent.
- BLOCKED: execution or access prevented a reliable determination.

## Boundary
The checklist does not assert a formal JSON Schema is already implemented. It does not authenticate the evidence producer or prove source truth, freshness, immutable retention, or live discovery. No runtime activation is authorized.