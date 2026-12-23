# Artifact Identity Exception — Resolution Evidence Checklist

Parent: PR #410 — Conflict Review Exception Register

## Resolution prerequisites
- [ ] Exception ID and original description are preserved.
- [ ] The affected claim and evidence references are identified.
- [ ] Resolution evidence is independently retrievable or its limitation is explicit.
- [ ] The proposed resolution addresses the original exception category.
- [ ] Mitigation is distinguished from full resolution.
- [ ] Residual risk and uncertainty are recorded.
- [ ] Reviewer and timestamp are recorded.
- [ ] A linked append-only outcome is created.

## Resolution outcomes
- RESOLVED — evidence satisfies the stated resolution criteria.
- MITIGATED — impact is reduced but the underlying exception remains.
- ACCEPTED — an authorized reviewer accepts a documented residual limitation.
- BLOCKED — access, evidence, or authority prevents a conclusion.
- REOPENED — new evidence invalidates or materially changes a prior resolution.

## Evidence integrity
A digest can support byte-level comparison of the exact bytes hashed; it does not authenticate the producer or prove freshness. Preserve the retrieval context and provenance limitations.

## Append-only rule
Do not delete or rewrite the original exception. Record the outcome as a new entry linked to the original ID. If the resolution is later challenged, append a new linked event.

Documentation-only. No external system action, deletion, or runtime activation is authorized.