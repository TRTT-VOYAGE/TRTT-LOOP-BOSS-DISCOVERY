# Audit Sampling and Exception Escalation

**Parent PR:** #618
**Parent merge commit:** `560b7eee671b8432c14427f53f448db6bac49c23`
**Child position:** 2 of exactly 2
**Status:** Proposed specification
**Retention:** Append-only; deletion zero

## Purpose
Define a transparent audit approach for sampling decision-ledger records and escalating integrity or authority exceptions.

## Sampling principles
- Select samples using documented risk factors such as reserved-action classification, disputed outcomes, missing authority references, corrections and source-access failures.
- Record the population, selection method, sample size and exclusions.
- Do not describe a convenience sample as statistically representative.
- Increase review depth when high-impact exceptions are found.
- Preserve the original sample selection and any later expansion.

## Exception severity
- CRITICAL — apparent unauthorized reserved action, evidence tampering, or destructive history rewrite.
- HIGH — missing or contradictory authority for a consequential disposition.
- MEDIUM — broken evidence links, unresolved event ordering or repeated data-integrity defects.
- LOW — formatting or non-material metadata gaps that do not alter interpretation.

Severity labels guide escalation; they do not prove misconduct or assign intent.

## Escalation record
Record exception_id, affected decision_id, evidence references, severity, observed_at, immediate containment recommendation, responsible review role, status and resolution evidence. Do not execute a reserved containment action without its own authority.

## Acceptance criteria
1. Sampling method and population are recorded.
2. Convenience samples are not misrepresented.
3. Severity is linked to observable impact and evidence.
4. Escalations preserve the original exception.
5. Any containment action remains subject to separate authority and platform controls.

## Verification boundary
Documentation-only audit procedure. Sampling automation, escalation routing and runtime enforcement are NOT TESTED.

**TRTT VOYAGE — Build with Truth. Grow with Purpose.**