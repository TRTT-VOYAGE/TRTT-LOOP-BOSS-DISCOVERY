# Artifact Identity Decision Record — Evidence Quality Checklist

Parent: PR #399 — Decision Record Completion Guide

## Purpose
Provide a repeatable quality review for a completed artifact-identity decision record. This checklist evaluates whether the record is inspectable and whether its conclusions stay within the evidence.

## Required review
- [ ] Record ID is unique within its declared ledger scope.
- [ ] Creation and review timestamps include timezone or use UTC.
- [ ] Each candidate retains its original repository, path, commit, and immutable references where available.
- [ ] Evidence references resolve to the exact artifact or observation they claim to support.
- [ ] Retrieval method, tool/version, and retrieval outcome are recorded.
- [ ] Hash algorithm and digest are recorded together; recomputation is distinguished from copied metadata.
- [ ] Missing, inaccessible, stale, and contradictory evidence is explicitly labelled.
- [ ] The decision state is one of the states defined by the parent guide.
- [ ] Rationale links each material claim to evidence.
- [ ] Reviewer identity and unresolved questions are recorded.
- [ ] Corrections append a new linked record instead of replacing the prior record.

## Claim boundary
A passing checklist means the record is complete enough for review. It does not prove that the source is authentic, current, safe, or authoritative. Hash equality establishes byte equality only for the bytes actually hashed.

## Outcome vocabulary
- PASS — all applicable checks have evidence.
- FAIL — a check contradicts the record or a required control is absent.
- NOT TESTED — the check was not performed.
- BLOCKED — access or dependency prevents a conclusion.
- TODO — follow-up work is identified but not completed.

## Append-only correction
Record the prior decision ID, correction ID, reason, author, timestamp, and affected claims. Preserve the prior decision and link both records.

This document is a review aid only. It does not authorize source mutation, deletion, or runtime activation.