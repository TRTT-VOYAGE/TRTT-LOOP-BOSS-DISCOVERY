# KING-NPU Probe Report Schema

**T-52 scope:** Draft 2020-12 schema for the CLI's JSON report envelope.

## Contract

The schema requires the KING-NPU identity, read-only public metadata mode,
repository totals, aggregate evidence summary, explicit `runtime_health:
NOT_TESTED`, and per-repository results. Each result's evidence object reuses
the T-49 evidence-assessment schema.

Unknown top-level and summary fields are rejected. Result-specific probe
metadata remains extensible because failure records have different safe
diagnostic fields.

## Validation

`tests/test_npu_probe_report_schema.py` covers a valid metadata-only report,
attempted runtime-health promotion, invalid nested evidence scores, missing
summary status buckets, and unexpected top-level fields.

## Boundary

A schema-valid report is structurally valid evidence, not proof of application
runtime, deployment, write access, or autonomous execution.
