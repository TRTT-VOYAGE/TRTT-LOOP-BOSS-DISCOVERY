# Evidence Provenance Field Reference

BISMILLAH FIRST. TRUTH ALWAYS. DELETION ZERO.

## Lineage
Parent: PR #434 (merged). One of exactly two distinct child nodes.

## Required provenance fields
Artifact ID, repository, source commit SHA, path or immutable reference, capture timestamp (UTC), capture method, producer identity when known, reviewer, status, and parent/successor links.

## Optional integrity metadata
SHA-256, byte length, media type, and schema version. These fields help detect changes but do not prove source authenticity, producer identity, completeness, or freshness.

## Missing-data handling
Unknown values must be explicitly null/unknown, never fabricated. Missing critical provenance blocks PASS. Preserve the raw artifact and append normalized metadata separately.

## Safety
Reference-only and offline. No secrets, network collection, GPU, LOOP, or deployment.