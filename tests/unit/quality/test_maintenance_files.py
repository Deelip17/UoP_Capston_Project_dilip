"""The maintenance files exist and say what the plan promises (NFR-05, NFR-12, NFR-20; ADR-049)."""

from __future__ import annotations

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


def _text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


@pytest.mark.blackbox
def test_the_plan_covers_the_four_types_a_schedule_versioning_and_risks() -> None:
    plan = _text("docs/maintenance/MAINTENANCE_PLAN.md")
    for word in ("Corrective", "Adaptive", "Perfective", "Preventive"):
        assert f"| {word} |" in plan
    for heading in ("## 2. Schedule", "## 3. Version, defect", "## 4. Risks after deployment"):
        assert heading in plan
    assert plan.index("## Executive summary") < plan.index("## 1. Four types")


@pytest.mark.blackbox
def test_dependabot_watches_python_packages_and_actions_weekly() -> None:
    text = _text(".github/dependabot.yml")
    assert "package-ecosystem: pip" in text and "package-ecosystem: github-actions" in text
    assert text.count("interval: weekly") == 2


@pytest.mark.whitebox
def test_the_scheduled_workflow_audits_tests_and_can_be_started_by_hand() -> None:
    text = _text(".github/workflows/scheduled-maintenance.yml")
    assert "cron:" in text and "workflow_dispatch:" in text
    assert "pip-audit" in text and "pytest" in text and "LLM_PROVIDER: mock" in text
    assert "secrets." not in text


@pytest.mark.whitebox
def test_issue_templates_cover_bugs_enhancements_and_change_requests() -> None:
    for name in ("bug_report", "enhancement", "change_request"):
        assert _text(f".github/ISSUE_TEMPLATE/{name}.md").startswith("---\nname:")
    assert "aitaf --version" not in _text(".github/ISSUE_TEMPLATE/bug_report.md")


@pytest.mark.whitebox
def test_the_release_checklist_names_the_guarded_steps() -> None:
    text = _text("docs/maintenance/RELEASE_CHECKLIST.md")
    for phrase in ("run_test_levels.py", "__version__", "CHANGELOG", "Rollback"):
        assert phrase in text


@pytest.mark.blackbox
def test_every_risk_has_a_probability_an_impact_and_one_of_the_four_responses() -> None:
    plan = _text("docs/maintenance/MAINTENANCE_PLAN.md")
    section = plan.split("## 4. Risks after deployment")[1].split("## 5.")[0]
    rows = [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in section.splitlines()
        if line.startswith("| ") and not line.startswith("| Risk") and not line.startswith("|---")
    ]
    assert len(rows) >= 8
    levels = ("Low", "Medium", "High")
    for cells in rows:
        assert len(cells) == 7, cells[0]
        assert cells[1].startswith(levels) and cells[2].startswith(levels), cells[0]
        assert cells[3] and cells[5] and cells[6], cells[0]
        assert cells[4] in {"Avoid", "Mitigate", "Transfer", "Accept"}, cells[0]
