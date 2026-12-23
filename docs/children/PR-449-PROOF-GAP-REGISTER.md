# Proof Gap Register

BISMILLAH FIRST. TRUTH ALWAYS. DELETION ZERO.

## Lineage
Parent: PR #449 (merged). Second of exactly two distinct child nodes.

## Register fields
Gap ID, criterion ID, missing proof, affected artifact/commit, dependency, status, accountable role, created timestamp, next review condition, and successor record.

## Handling
One gap per record. Missing or untraceable evidence blocks PASS. New evidence creates a successor entry; it does not erase the gap history. Summaries must distinguish unresolved, resolved, and not-tested gaps.

## Integrity
Record provenance and reviewer decisions. A hash can detect byte changes but does not establish truth or producer identity.

## Scope
Append-only, offline governance record.