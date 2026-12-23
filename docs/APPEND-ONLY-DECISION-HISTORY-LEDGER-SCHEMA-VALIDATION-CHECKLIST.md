# Append-Only Decision History Ledger Schema — Validation Checklist

Parent: PR #405 — Append-Only Decision Ledger Entry Schema

## Schema validation
- [ ] Entry ID is unique within the declared scope.
- [ ] Timestamp includes timezone and preserves source precision.
- [ ] Record type is from the documented vocabulary.
- [ ] Subject ID is stable and unambiguous within scope.
- [ ] Predecessor references are preserved and resolvable or explicitly UNKNOWN.
- [ ] Actor identity is recorded or explicitly UNKNOWN.
- [ ] Claims are concise and distinguish observation from interpretation.
- [ ] Evidence references include retrieval context.
- [ ] Status and limitations are explicit.
- [ ] Digest includes a named algorithm and precise input scope.

## Negative checks
- No fabricated predecessor or actor.
- No silent mutation or deletion of historical entries.
- No inference of authenticity from digest equality.
- No claim that a schema document proves a live ledger exists.

## Result
PASS / FAIL / NOT TESTED / BLOCKED, with reviewer, timestamp, and rationale. Documentation-only; no runtime service or deletion is authorized.