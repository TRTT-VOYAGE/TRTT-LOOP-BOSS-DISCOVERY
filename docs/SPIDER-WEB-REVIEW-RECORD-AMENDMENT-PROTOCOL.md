# Evidence Review Record Amendment Protocol

Parent: PR #310 — Append-Only Evidence Review Lifecycle

## Purpose
Specify how to correct clerical or factual errors in an evidence review without rewriting its historical record.

## Amendment rules
1. Never edit or replace the original locked review record.
2. Create a uniquely identified amendment record.
3. Link the amendment to the original record identifier and digest, if available.
4. Quote the incorrect field narrowly and state the corrected value.
5. Explain the reason, evidence source, reviewer, and UTC timestamp.
6. State whether the correction changes the original outcome.
7. If the outcome changes, perform a new review and issue a new outcome record.

## Amendment template
- Amendment ID:
- Original record ID:
- Original record digest:
- Field corrected:
- Previous value:
- Corrected value:
- Supporting evidence:
- Outcome impact:
- Reviewer / UTC time:

## Boundary
An amendment adds context; it does not erase the original record or prove immutable storage. No automated rewriting, network, GPU, LOOP, or deployment.