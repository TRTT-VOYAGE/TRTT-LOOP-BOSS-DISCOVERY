# Artifact Identity Conflict — Edge-Case Execution Protocol

Parent: PR #401 — Conflict Edge-Case Test Vectors

## Purpose
Specify a safe, repeatable way to evaluate conflict edge cases using controlled, non-destructive evidence review.

## Execution sequence
1. Assign a unique test-case ID and identify the exact candidate artifacts.
2. Preserve source identifiers and immutable references before comparison.
3. Record the expected outcome and the evidence required to reach it.
4. Perform only authorized read-only retrieval; record tool, version, time, and result.
5. Compare identity dimensions independently: repository, path, commit, digest, provenance, and timestamp.
6. Mark unavailable observations NOT TESTED or BLOCKED; never infer equality from missing data.
7. Record actual outcome, evidence references, deviations, and reviewer.
8. Append any correction or changed interpretation as a linked successor record.

## Edge-case handling
- Missing candidate: BLOCKED; do not synthesize source evidence.
- Same path, different commit: retain both candidates and inspect commit/content evidence.
- Same digest, unknown producer: byte-equivalence claim only; provenance remains UNKNOWN.
- Conflicting timestamps: preserve original values and timezone precision.
- Retrieval failure: record FAILED and the failure context; do not treat as a negative match.
- Duplicate suspicion: record a relationship candidate; do not merge identities automatically.

## Evidence result labels
PASS, FAIL, NOT TESTED, TODO, BLOCKED. Every result must include a concise rationale and supporting reference or explicitly state why none exists.

## Safety boundary
This protocol is documentation-only. It does not execute tests against external systems, mutate source artifacts, delete records, or activate crawler, GPU, or LOOP runtime.