# Verifier Output Schema Stability Contract

Parent: PR #302 — CLI Stream Capture Contract

## Purpose
Define a cautious consumer contract for the verifier CLI's JSON output without assuming undocumented fields are permanent.

## Contract rules
1. Treat the CLI's documented result shape as version-scoped, not universally stable.
2. Require the consumer to validate JSON syntax and the top-level object type before reading fields.
3. Require `valid` to be a boolean when present; never coerce strings such as "true".
4. Treat unknown fields as forward-compatible only when the consumer can safely ignore them.
5. Treat missing required fields, wrong types, or an unknown result version as NOT TESTED or BLOCKED, not PASS.
6. Keep stdout success data separate from stderr failure data and retain the process exit code.

## Change-control procedure
When output shape changes, add a dated compatibility note and corresponding tests in a separate PR. Preserve prior examples and records; do not silently rewrite old evidence.

## Evidence boundary
This document specifies consumer handling only. It does not assert that a formal version field currently exists. SHA-256 output does not authenticate a producer or establish source truth/freshness. No network, crawler, GPU, LOOP, deployment, secret access, or repository mutation is authorized.