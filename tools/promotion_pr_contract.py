"""Fail-closed structural validation for Promotion PR descriptions.

The validator is deliberately local and read-only. It checks that a PR records
both the Owner's idea and a distinct DIAMOND KING idea, one repository-scoped
task, acceptance criteria, and an honest evidence boundary.
"""
from __future__ import annotations

import os
import re
import sys
from collections import Counter

REQUIRED_SECTIONS = (
    "Owner idea",
    "DIAMOND KING idea",
    "Repository and task",
    "Acceptance criteria",
    "Evidence and validation",
)
STATUS_MARKERS = (
    "PASS",
    "FAIL",
    "NOT TESTED",
    "NOT VERIFIED",
    "BLOCKED",
    "TODO",
)
PLACEHOLDERS = {"", "todo", "tbd", "n/a", "none", "pending", "same as above"}
HEADING = re.compile(r"^##\s+(.+?)\s*$")


def extract_sections(body: str) -> tuple[dict[str, str], list[str]]:
    """Extract unique level-two sections and report missing/duplicate headings."""
    if not isinstance(body, str) or not body.strip():
        return {}, ["PR body is empty"]

    rows: list[tuple[str, list[str]]] = []
    current_title: str | None = None
    current_lines: list[str] = []
    for line in body.splitlines():
        match = HEADING.match(line)
        if match:
            if current_title is not None:
                rows.append((current_title, current_lines))
            current_title = match.group(1).strip()
            current_lines = []
        elif current_title is not None:
            current_lines.append(line)
    if current_title is not None:
        rows.append((current_title, current_lines))

    counts = Counter(title for title, _ in rows)
    sections = {
        title: "\n".join(lines).strip()
        for title, lines in rows
        if counts[title] == 1
    }
    errors: list[str] = []
    for title in REQUIRED_SECTIONS:
        if counts[title] == 0:
            errors.append(f"missing required section: {title}")
        elif counts[title] > 1:
            errors.append(f"duplicate required section: {title}")
    return sections, errors


def _meaningful(value: str) -> bool:
    normalized = re.sub(r"\s+", " ", value).strip().lower()
    return normalized not in PLACEHOLDERS and len(normalized) >= 20


def validate_pr_body(body: str, expected_repository: str | None = None) -> list[str]:
    """Return all contract violations; an empty list means structurally valid."""
    sections, errors = extract_sections(body)
    if errors:
        return errors

    owner_idea = sections["Owner idea"]
    assistant_idea = sections["DIAMOND KING idea"]
    if not _meaningful(owner_idea):
        errors.append("Owner idea must be specific and non-placeholder")
    if not _meaningful(assistant_idea):
        errors.append("DIAMOND KING idea must be specific and non-placeholder")
    normalize = lambda value: re.sub(r"\W+", " ", value).strip().casefold()
    if normalize(owner_idea) == normalize(assistant_idea):
        errors.append("Owner idea and DIAMOND KING idea must be distinct")

    task = sections["Repository and task"]
    if not _meaningful(task):
        errors.append("Repository and task must describe one concrete task")
    if expected_repository:
        if expected_repository.casefold() not in task.casefold():
            errors.append("Repository and task must name the exact target repository")

    acceptance = sections["Acceptance criteria"]
    if not _meaningful(acceptance):
        errors.append("Acceptance criteria must be specific and non-placeholder")
    elif not any(re.match(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)", line) for line in acceptance.splitlines()):
        errors.append("Acceptance criteria must contain at least one list item")

    evidence = sections["Evidence and validation"]
    if not _meaningful(evidence):
        errors.append("Evidence and validation must state real evidence or limitations")
    if not any(marker in evidence.upper() for marker in STATUS_MARKERS):
        errors.append("Evidence and validation must use an explicit evidence status")
    if "exact-head" not in evidence.casefold():
        errors.append("Evidence and validation must describe exact-head verification")

    return errors


def main() -> int:
    body = os.environ.get("PR_BODY", "")
    repository = os.environ.get("EXPECTED_REPOSITORY")
    errors = validate_pr_body(body, repository)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("PASS: Promotion PR records distinct Owner/DIAMOND KING ideas, one repository task, acceptance criteria and exact-head evidence status.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
