# Artifact Identity Exception — Escalation and Reopen Rules

Parent: PR #410 — Conflict Review Exception Register

## Escalation triggers
Escalate when:
- material evidence is contradictory or cannot be independently checked;
- provenance or source authority is unknown and affects the decision;
- a permission or policy boundary prevents required verification;
- a suspected identity collision affects multiple records;
- a prior resolution is challenged by new evidence;
- the impact exceeds the reviewer's delegated authority.

## Escalation record
- Exception ID:
- Escalation ID:
- Trigger:
- Evidence references:
- Known limitations:
- Requested decision/authority:
- Escalated by and timestamp:
- Current status:
- Next review condition:

## Reopening rules
1. Preserve the original exception and resolution record.
2. Create a new reopen event with a unique ID.
3. Link the event to the original exception and prior resolution.
4. State which new evidence or changed condition triggered reopening.
5. Reassess only the affected claims while preserving unaffected history.
6. Record the new reviewer decision and residual uncertainty.

## Prohibited shortcuts
Do not close an exception merely because a related PR was merged or an issue was closed. Do not treat silence as approval. Do not remove stale, failed, or disputed history. Do not elevate an unresolved exception to PASS without evidence.

This document is documentation-only. It does not authorize deletion, source mutation, or runtime activation.