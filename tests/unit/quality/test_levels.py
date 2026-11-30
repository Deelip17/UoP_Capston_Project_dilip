"""The test-level runner: JUnit, golden run, stability, timing, report (NFR-01, NFR-08)."""

from __future__ import annotations

from pathlib import Path

import pytest

from aitaf.quality import levels
from aitaf.quality.levels import (
    LEVELS,
    PipelineRun,
    compare_golden,
    parse_junit,
    percentile,
    render_summary,
    stability,
    timing,
)

JUNIT = """<testsuites><testsuite>
<testcase name="test_a"/>
<testcase name="test_b"><failure message="boom at C:/x"/></testcase>
<testcase name="test_c"><error message="setup"/></testcase>
<testcase name="test_d"><skipped/></testcase>
</testsuite></testsuites>"""
GOLDEN = {
    "requirements": 20, "cases_approved": 54, "scripts": 54, "results": 54, "passed": 30,
    "failed": 24, "healing_proposed": 1, "categories": {"locator": 10, "timing": 14},
}  # fmt: skip


@pytest.mark.blackbox
def test_junit_counts_and_failure_lines(tmp_path: Path) -> None:
    path = tmp_path / "j.xml"
    path.write_text(JUNIT, encoding="utf-8")
    result = parse_junit(path, "unit", 12.34)
    assert (result.tests, result.passed, result.failed, result.skipped) == (4, 1, 2, 1)
    assert result.seconds == 12.3
    assert result.failures[0].startswith("test_b: boom")
    assert result.failures[1].startswith("test_c: setup")


@pytest.mark.whitebox
def test_percentile_is_nearest_rank_and_timing_has_median_and_p95() -> None:
    values = [float(n) for n in range(1, 21)]
    assert percentile(values, 0.95) == 19.0
    assert percentile([4.0], 0.95) == 4.0
    stats = timing(values)
    assert (stats.runs, stats.median_s, stats.p95_s, stats.max_s) == (20, 10.5, 19.0, 20.0)
    assert timing([3.0, 1.0, 2.0]).median_s == 2.0


@pytest.mark.blackbox
def test_golden_comparison_allows_drift_within_tolerance_only() -> None:
    same = dict(GOLDEN)
    assert compare_golden(same, GOLDEN, 0) == []
    drift = {**GOLDEN, "passed": 31, "failed": 23}
    assert compare_golden(drift, GOLDEN, 2) == []
    assert len(compare_golden(drift, GOLDEN, 0)) == 2


@pytest.mark.blackbox
def test_golden_comparison_flags_structure_categories_and_an_unfinished_run() -> None:
    broken = {**GOLDEN, "scripts": 50, "categories": {"locator": 10, "environment": 14}}
    found = compare_golden(broken, GOLDEN, 2)
    assert any(d.startswith("scripts:") for d in found)
    assert any("category timing" in d for d in found) and any(
        "category environment" in d for d in found
    )
    assert "did not finish" in compare_golden({}, GOLDEN, 2)[0]


def _run(outcomes: dict[str, str], code: int = 0) -> PipelineRun:
    return PipelineRun(Path("a.db"), Path("o"), 1.0, code, {}, outcomes)


@pytest.mark.blackbox
def test_stability_needs_identical_outcomes_and_clean_exits() -> None:
    same = {"TC-1": "passed", "TC-2": "failed"}
    assert stability([_run(same), _run(dict(same))]) == (True, [])
    ok, notes = stability([_run(same), _run({"TC-1": "passed", "TC-2": "passed"})])
    assert not ok and "differs from run 1 in 1 tests" in notes[0]
    ok, notes = stability([_run(same), _run(same, code=1)])
    assert not ok and "exited with 1" in notes[0]
    assert stability([]) == (False, [])


def _summary() -> dict[str, object]:
    return {
        "date": "2026-11-29", "version": "1.0.0-rc1",
        "machine": {"system": "TestOS", "cpus": 4, "python": "3.12"},
        "levels": [
            {"name": "unit", "tests": 10, "passed": 9, "failed": 1, "skipped": 0, "seconds": 5.0,
             "failures": ["test_x: boom"]},
        ],
        "regression": {"golden": GOLDEN, "current": GOLDEN, "differences": []},
        "stability": {"runs": 5, "stable": True, "notes": [], "tests": 54, "seconds": [100.0] * 5},
        "performance": {"report": {"runs": 10, "median_s": 1.0, "p95_s": 1.4, "max_s": 1.5}},
        "scaling": {"workers_1": 100.0, "workers_4": 50.0, "speedup": 2.0},
    }  # fmt: skip


@pytest.mark.blackbox
def test_report_leads_with_a_summary_and_never_hides_a_failure_or_a_missing_level() -> None:
    text = render_summary(_summary())
    assert text.index("## Executive summary") < text.index("## Results per level")
    assert "1 failed" in text and "test_x: boom" in text
    assert "Not run this time: acceptance, integration, system." in text
    assert "Regression against the golden run:** pass" in text
    assert "NFR-23" in text and "2.0x with 4 workers (target 2.5x): FAIL" in text
    assert "no independent tester" in text


@pytest.mark.whitebox
def test_report_marks_a_slow_operation_and_an_unstable_run_as_failures() -> None:
    summary = _summary()
    summary["performance"] = {"report": {"runs": 10, "median_s": 6.0, "p95_s": 7.0, "max_s": 8.0}}
    summary["stability"] = {
        "runs": 5,
        "stable": False,
        "notes": ["run 2 differs"],
        "tests": 54,
        "seconds": [],
    }
    text = render_summary(summary)
    assert "Response time (NFR-01):** FAIL" in text and "Repeatability (NFR-08):** FAIL" in text


@pytest.mark.whitebox
def test_the_four_levels_are_distinct_marker_selections() -> None:
    names = [level.name for level in LEVELS]
    assert names == ["unit", "acceptance", "integration", "system"]
    assert len({level.expression for level in LEVELS}) == 4


@pytest.mark.whitebox
def test_an_unknown_level_stops_the_command(tmp_path: Path) -> None:
    with pytest.raises(SystemExit, match="unknown level: nope"):
        levels.main(
            ["--levels", "nope", "--out", str(tmp_path), "--report", str(tmp_path / "r.md")]
        )


@pytest.mark.whitebox
def test_local_paths_are_removed_from_failure_text() -> None:
    assert levels._clean(f"error in {levels.ROOT}/src/x.py").startswith("error in <repo>")
