# KING-NPU Public Pilot Manifest Schema

**T-51 scope:** Draft 2020-12 JSON Schema for the committed public-pilot manifest.

## Contract

`schemas/npu-public-pilot-manifest.schema.json` constrains the manifest envelope,
schema version, manifest identifier, owner, observation date, exact
`public_pilot_only` scope, privacy note, and repository record structure.

Each repository record must contain a syntactically valid owner/repository name,
positive repository ID, public visibility, non-empty default branch, and
`archived: false`. Unknown fields are rejected to prevent runtime or private
metadata from being added silently.

The Python validator remains responsible for case-insensitive duplicate-name
detection, which JSON Schema cannot express portably across array entries.

## Validation

`tests/test_npu_manifest_schema.py` validates the committed pilot manifest and
covers invalid scope, private/archived records, invalid IDs/branches, unknown
fields, and invalid observation dates. Tests are offline and use the pinned
JSON Schema validator.

## Boundary

Schema validity proves structural conformance only. It does not prove that the
listed repositories are currently accessible, that the live probe has run, or
that runtime/deployment health is available.
