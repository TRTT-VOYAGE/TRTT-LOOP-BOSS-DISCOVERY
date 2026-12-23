# Outcome Classification Decision Tree

BISMILLAH FIRST. TRUTH ALWAYS. DELETION ZERO.

## Lineage
Parent: PR #435 (merged). One of exactly two distinct child nodes.

## Decision sequence
1. Is the required evidence present and traceable? If no, classify BLOCKED or NOT TESTED.
2. Was the declared check actually performed on the recorded commit? If no, NOT TESTED.
3. Does observed behavior meet every criterion? If no, FAIL.
4. Are all criteria met with reviewer-verifiable evidence? If yes, PASS.
5. If work remains but no test can yet be run, TODO.

## Partial results
Classify each criterion independently. An aggregate PASS is prohibited while any required criterion is FAIL, BLOCKED, NOT TESTED, or TODO. Keep the original result when later evidence changes the decision; append a successor.

## Scope
Decision aid only; no live execution, network access, GPU, LOOP, or deployment.