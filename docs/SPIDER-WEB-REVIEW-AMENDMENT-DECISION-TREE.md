# Review Amendment Decision Tree

Parent: PR #322 — Evidence Review Record Amendment Protocol

## Decision sequence
1. Is the original record materially incorrect?
   - If no, add a clarification only when useful.
2. Is the correction supported by new evidence?
   - If no, mark NOT TESTED and request evidence.
3. Does the correction change the review outcome?
   - If yes, create a new review record and outcome.
   - If no, create a linked amendment record.
4. Does the correction affect dependent claims?
   - If yes, re-evaluate each dependent claim independently.
5. Has the original record remained unchanged?
   - If no, stop and escalate the integrity issue.

## Required output
Record the chosen path, evidence, reviewer, UTC time, and links to all prior records.

## Boundary
Decision guidance only; it does not modify any record or establish immutability.