# Exception Aging and Review Policy

BISMILLAH FIRST. TRUTH ALWAYS. DELETION ZERO.

## Lineage
Parent: PR #452 (merged). One of exactly two distinct child nodes.

## Aging fields
Exception ID, opened timestamp, last reviewed timestamp, status, accountable role, dependency, next review date, and escalation state.

## Policy
Aging never implies resolution. Overdue exceptions remain visible and may be escalated; they are not auto-closed. Record why a review was delayed and the next concrete review condition.

## Status integrity
Only new evidence can change a status. Preserve original status transitions as append-only records. Do not aggregate away BLOCKED or NOT TESTED cases.

## Scope
Offline governance documentation only.