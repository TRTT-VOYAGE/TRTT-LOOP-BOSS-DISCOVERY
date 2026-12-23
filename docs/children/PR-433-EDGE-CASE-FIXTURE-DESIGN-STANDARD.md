# Edge-Case Fixture Design Standard

BISMILLAH FIRST. TRUTH ALWAYS. DELETION ZERO.

## Lineage
Parent: PR #433 (merged). One of exactly two distinct child nodes.

## Fixture contract
Each offline fixture must have a stable ID, purpose, input shape, expected result, setup notes, and provenance. Fixtures must be deterministic, minimal, synthetic where possible, and contain no secrets or personal data.

## Coverage dimensions
Include valid boundary values, empty values, malformed structures, duplicate keys, inconsistent lineage, missing evidence, and deliberately corrupted integrity values. Keep each fixture isolated so one failure cannot contaminate another case.

## Review gate
A fixture is accepted only when another reviewer can reproduce the expected outcome from the documented input and version. Record PASS/FAIL/NOT TESTED/TODO/BLOCKED per fixture. Preserve superseded fixtures and link replacements.

## Safety
Offline-only. No external retrieval, crawler, GPU, LOOP, deployment, or runtime activation.