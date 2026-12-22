# Append-Only Evidence Review Lifecycle

Parent: PR #304 — Evidence Review Record Template

## Purpose
Define how evidence review records progress without erasing earlier decisions.

## Lifecycle
1. Create a new unique review record for each review attempt.
2. Record the exact repository, commit, verifier revision, inputs, command, streams, and exit code.
3. Assign PASS, FAIL, NOT TESTED, or BLOCKED only to claims supported by the recorded evidence.
4. If a failure is corrected, create a new review record linked to the earlier record.
5. Preserve the earlier record and its original artifacts unchanged.
6. Record reviewer identity and UTC timestamp where available.
7. Link follow-up PRs or issues without treating a link as proof of completion.

## State transitions
A later PASS does not rewrite an earlier FAIL. It records a new successful observation for a new, explicit set of inputs and revision. A BLOCKED record remains part of the history after the blocker is resolved.

## Integrity note
Append-only process guidance does not itself enforce immutable storage or access control. Those require separate technical controls and independent verification.

## Boundary
No deletion, record rewriting, live crawler, network activation, GPU, LOOP, deployment, or cross-repository mutation is authorized.