# Cross-Shell Verification Capture Notes

Parent: PR #302 — CLI Stream Capture Contract

## Purpose
Help operators preserve verifier stdout, stderr, and exit status when shell behavior differs.

## Required capture properties
- Capture stdout and stderr independently.
- Record the process exit status immediately after the verifier exits.
- Do not use a pipeline unless the shell's pipeline-status behavior is explicitly handled.
- Do not merge the two streams before parsing.
- Record the shell name/version and exact command invocation with the evidence.

## Operator checklist
- [ ] Command executed from the documented repository root.
- [ ] Input paths recorded exactly.
- [ ] stdout retained without editing.
- [ ] stderr retained without editing.
- [ ] Exit status retained as a separate value.
- [ ] Shell and runtime versions recorded.
- [ ] Original input artifacts preserved.

## Failure handling
If a shell wrapper masks the verifier's exit status, mark the capture BLOCKED and repeat using a direct invocation with separately retained streams. Never infer PASS from a JSON-looking stdout file alone.

## Boundary
This is operator guidance, not a portable executable script. It does not run commands, validate a shell, enable network access, or authorize GPU, LOOP, crawling, deployment, or repository writes.