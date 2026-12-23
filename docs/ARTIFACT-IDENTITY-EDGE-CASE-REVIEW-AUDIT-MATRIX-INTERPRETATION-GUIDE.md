# Artifact Identity Edge-Case Review Audit Matrix — Interpretation Guide

Parent: PR #422 — Edge-Case Review Audit Matrix

## Purpose
Explain how reviewers should interpret the audit matrix without overstating what a completed checklist proves.

## Interpretation rules
- PASS applies only to the stated criterion and evidence scope.
- FAIL means evidence contradicts the criterion or a required control is absent.
- NOT TESTED means no reliable evaluation was performed.
- BLOCKED means access, authority, or dependency prevents a conclusion.
- A digest match supports byte equality only for the exact bytes hashed.
- Provenance and freshness require separate evidence.
- Contradictions remain visible until adjudicated.
- An overall PASS must not conceal a failed or blocked mandatory criterion.

## Reporting
Record the matrix version, reviewer, timestamp, evidence references, limitations, and follow-up. State explicitly whether the conclusion applies to one record, a sample, or a wider defined population.

## Boundary
The guide interprets a documentation matrix; it does not certify external source truth, producer identity, legal ownership, or operational safety. Documentation-only; no mutation, deletion, or runtime activation.