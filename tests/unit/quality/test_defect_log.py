"""The defect log stays traceable: every fixed defect names a commit or a test (ADR-048, NFR-20)."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

LOG = Path(__file__).resolve().parents[3] / "docs" / "project-management" / "DEFECT_LOG.md"
_HASH = re.compile(r"\b[0-9a-f]{7}\b")


def _rows(prefix: str) -> list[list[str]]:
    rows = [
        line for line in LOG.read_text(encoding="utf-8").splitlines() if line.startswith(prefix)
    ]
    return [[cell.strip() for cell in row.strip().strip("|").split("|")] for row in rows]


@pytest.mark.blackbox
def test_every_defect_has_a_severity_a_status_and_a_commit_or_test() -> None:
    defects = _rows("| D-")
    assert len(defects) >= 9
    for cells in defects:
        defect_id, severity, status, fix, test = cells[0], cells[4], cells[5], cells[6], cells[7]
        assert severity in {"high", "medium", "low"}, defect_id
        assert status.startswith("fixed") or status.startswith("open"), defect_id
        assert _HASH.search(fix) or "tests/" in test or "CI" in test, defect_id


@pytest.mark.whitebox
def test_limitation_ids_are_consecutive_and_each_has_a_reason() -> None:
    limits = _rows("| L-")
    assert [cells[0] for cells in limits] == [f"L-{n:03d}" for n in range(1, len(limits) + 1)]
    assert all(cells[2] for cells in limits)
