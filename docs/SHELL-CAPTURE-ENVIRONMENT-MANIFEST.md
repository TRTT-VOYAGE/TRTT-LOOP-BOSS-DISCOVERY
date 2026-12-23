# Shell Capture Environment Manifest

Parent: PR #335 — Shell Capture Reproducibility Record

## Purpose
Provide a stable manifest for the environment needed to interpret a shell capture.

## Manifest fields
- Operating system and version
- Shell implementation and version
- Locale and character encoding
- Working-directory identity (redacted if sensitive)
- Environment-variable names (never secret values)
- Capture utility and version
- Clock source/time-zone assumptions
- Fixture identifier and digest

## Evidence discipline
Record only observed values. Use NOT RECORDED when unavailable and NOT TESTED when not verified. Do not copy tokens, credentials, or personal data into the manifest.

## Boundary
This template does not collect environment data or run commands.