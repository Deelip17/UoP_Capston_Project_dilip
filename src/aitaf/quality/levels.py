"""Test-level runner and test summary report (NFR-01, NFR-08, NFR-20, NFR-23; ADR-046).

One command runs every test level (unit, acceptance, integration, system), then the whole
pipeline on the demo shop several times to check regression against a committed golden run,
repeatability (NFR-08) and the response time of report and Dashboard (NFR-01), and writes
``summary.json`` plus the Markdown test summary report. Mock provider only: nothing leaves the
machine and nothing costs money. A level that was not run is reported as "not run", never as
passed.

Run: ``python scripts/run_test_levels.py`` (see ``--help``).
"""

# ruff: noqa: E501  (the report text is prose; long lines are kept readable, not wrapped)

from __future__ import annotations

import argparse
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path
from xml.etree import ElementTree

from aitaf.core.models import ReviewStatus
from aitaf.core.storage import SqliteRepository

ROOT = Path(__file__).resolve().parents[3]
REQUIREMENTS = ROOT / "data" / "requirements" / "shop_requirements.md"
GOLDEN = ROOT / "evaluation" / "golden" / "golden_run.json"
BREAK_PASSWORD = ("M-password-id", "M-password-class", "M-password-xpath")
NFR01_LIMIT_S = 5.0
SPEEDUP_TARGET = 2.5
_STRIPPED = ("OPENAI_API_KEY", "OPENAI_BASE_URL", "LLM_PRICE_IN_PER_1K", "LLM_PRICE_OUT_PER_1K")


@dataclass(frozen=True)
class Level:
    name: str
    expression: str
    purpose: str


LEVELS = (
    Level(
        "unit",
        "not integration and not system and not acceptance",
        "modules and cross-module, fakes",
    ),
    Level("acceptance", "acceptance and not system", "one check per requirement, no browser"),
    Level("integration", "integration", "one component or the pipeline in real Chromium"),
    Level(
        "system", "system", "whole pipeline end to end, scenarios S1 to S9, plus browser acceptance"
    ),
)


@dataclass
class LevelResult:
    name: str
    tests: int = 0
    passed: int = 0
    failed: int = 0
    skipped: int = 0
    seconds: float = 0.0
    failures: list[str] = field(default_factory=list)


@dataclass
class Timing:
    runs: int
    median_s: float
    p95_s: float
    max_s: float


def _clean(text: str) -> str:
    """One short line without local paths."""
    line = " ".join(text.split())
    for path in (str(ROOT), str(ROOT).replace("\\", "/"), str(Path.home())):
        line = line.replace(path, "<repo>")
    return line[:160]


def parse_junit(path: Path, name: str, seconds: float) -> LevelResult:
    """Counts and failure lines from one JUnit XML file (an empty selection counts as zero)."""
    result = LevelResult(name, seconds=round(seconds, 1))
    for case in ElementTree.parse(path).iter("testcase"):
        result.tests += 1
        bad = case.find("failure")
        if bad is None:
            bad = case.find("error")
        if bad is not None:
            result.failed += 1
            result.failures.append(f"{case.get('name', '?')}: {_clean(bad.get('message', ''))}")
        elif case.find("skipped") is not None:
            result.skipped += 1
        else:
            result.passed += 1
    return result


def percentile(values: Sequence[float], q: float) -> float:
    """Nearest-rank percentile (q between 0 and 1) of a non-empty list."""
    ordered = sorted(values)
    return ordered[max(0, math.ceil(q * len(ordered)) - 1)]


def timing(values: Sequence[float]) -> Timing:
    ordered = sorted(values)
    middle = len(ordered) // 2
    median = ordered[middle] if len(ordered) % 2 else (ordered[middle - 1] + ordered[middle]) / 2
    return Timing(
        len(ordered), round(median, 2), round(percentile(ordered, 0.95), 2), round(ordered[-1], 2)
    )


def environment() -> dict[str, str]:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT / "src") + os.pathsep + env.get("PYTHONPATH", "")
    env["LLM_PROVIDER"] = "mock"
    for name in _STRIPPED:
        env.pop(name, None)
    return env


def _run(args: Sequence[str], timeout: int = 3600) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *args], cwd=ROOT, env=environment(), capture_output=True, text=True,
        timeout=timeout, check=False,
    )  # fmt: skip


def run_level(level: Level, out_dir: Path) -> LevelResult:
    junit = out_dir / f"junit_{level.name}.xml"
    started = time.monotonic()
    process = _run(
        ["-m", "pytest", "-o", "addopts=", "-m", level.expression, "--no-cov", "-q",
         "-p", "no:cacheprovider", f"--junitxml={junit}"]
    )  # fmt: skip
    seconds = time.monotonic() - started
    if not junit.is_file():
        tail = _clean(process.stdout[-300:] + process.stderr[-300:])
        return LevelResult(
            level.name, failed=1, seconds=round(seconds, 1), failures=[f"no result: {tail}"]
        )
    return parse_junit(junit, level.name, seconds)


# ------------------------------------------------------------------ pipeline runs


@dataclass
class PipelineRun:
    db: Path
    out: Path
    seconds: float
    returncode: int
    snapshot: dict[str, object]
    outcomes: dict[str, str]


def snapshot_run(db: Path) -> tuple[dict[str, object], dict[str, str]]:
    """Key counts of the latest execution run and the outcome of every test."""
    repo = SqliteRepository(db)
    try:
        source = repo.latest_run_with_requirements()
        exec_run = repo.latest_run_with_results()
        if source is None or exec_run is None:
            return {}, {}
        results = repo.list_results(exec_run)
        outcomes = {r.tc_id: str(r.status) for r in results}
        status = Counter(outcomes.values())
        categories = Counter(str(a.category) for a in repo.list_failure_analyses(exec_run))
        events = repo.list_healing_events(exec_run)
        snap: dict[str, object] = {
            "requirements": len(repo.list_requirements(source)),
            "cases_approved": len(repo.list_test_cases(source, ReviewStatus.APPROVED)),
            "scripts": len(repo.list_scripts(source)),
            "results": len(results),
            "passed": status.get("passed", 0),
            "failed": len(results) - status.get("passed", 0),
            "healing_proposed": sum(1 for e in events if e.outcome == "proposed"),
            "categories": dict(sorted(categories.items())),
        }
        return snap, outcomes
    finally:
        repo.close()


def run_pipeline(work: Path, name: str) -> PipelineRun:
    out, db = work / name, work / f"{name}.db"
    started = time.monotonic()
    process = _run(
        ["-m", "aitaf", "run", "--input", str(REQUIREMENTS), "--db", str(db), "--out-dir", str(out),
         "--demo-shop", "--approve-all", "--heal",
         *[a for m in BREAK_PASSWORD for a in ("--mutation", m)]],
        timeout=1800,
    )  # fmt: skip
    seconds = time.monotonic() - started
    snap, outcomes = snapshot_run(db) if process.returncode == 0 and db.is_file() else ({}, {})
    return PipelineRun(db, out, round(seconds, 1), process.returncode, snap, outcomes)


_STRICT = ("requirements", "cases_approved", "scripts", "results")
_TOLERANT = ("passed", "failed", "healing_proposed")


def compare_golden(
    current: dict[str, object], golden: dict[str, object], tolerance: int
) -> list[str]:
    """Differences against the golden run: structure must match exactly, outcomes within tolerance."""
    if not current:
        return ["the pipeline did not finish, so there is nothing to compare"]
    diffs: list[str] = []
    for key in _STRICT:
        if current.get(key) != golden.get(key):
            diffs.append(f"{key}: golden {golden.get(key)}, now {current.get(key)}")
    for key in _TOLERANT:
        now, then = int(str(current.get(key, 0))), int(str(golden.get(key, 0)))
        if abs(now - then) > tolerance:
            diffs.append(f"{key}: golden {then}, now {now} (tolerance {tolerance})")
    now_cat, then_cat = current.get("categories", {}), golden.get("categories", {})
    assert isinstance(now_cat, dict) and isinstance(then_cat, dict)
    for name in sorted(set(now_cat) | set(then_cat)):
        if abs(int(now_cat.get(name, 0)) - int(then_cat.get(name, 0))) > tolerance:
            diffs.append(
                f"category {name}: golden {then_cat.get(name, 0)}, now {now_cat.get(name, 0)}"
            )
    return diffs


def stability(runs: Sequence[PipelineRun]) -> tuple[bool, list[str]]:
    """True when every run finished and gave the same outcome for every test (NFR-08)."""
    notes = [f"run {i + 1} exited with {r.returncode}" for i, r in enumerate(runs) if r.returncode]
    base = runs[0].outcomes if runs else {}
    for i, run in enumerate(runs[1:], start=2):
        changed = sorted(
            t for t in set(base) | set(run.outcomes) if base.get(t) != run.outcomes.get(t)
        )
        if changed:
            notes.append(f"run {i} differs from run 1 in {len(changed)} tests, e.g. {changed[0]}")
    return (not notes and bool(base)), notes


def time_command(args: Sequence[str], repetitions: int) -> list[float]:
    values: list[float] = []
    for _ in range(repetitions):
        started = time.monotonic()
        process = _run(args, timeout=300)
        if process.returncode != 0:
            raise RuntimeError(
                f"command failed: {' '.join(args[:3])}: {_clean(process.stderr[-200:])}"
            )
        values.append(time.monotonic() - started)
    return values


def measure_performance(run: PipelineRun, repetitions: int, scratch: Path) -> dict[str, Timing]:
    repo = SqliteRepository(run.db)
    try:
        exec_run = repo.latest_run_with_results()
    finally:
        repo.close()
    assert exec_run is not None
    report = ["-m", "aitaf", "report", "--db", str(run.db), "--run", exec_run,
              "--evidence", str(run.out / "runs"), "--out", str(scratch / "report")]  # fmt: skip
    dash = ["-m", "aitaf", "dashboard", "--db", str(run.db), "--out", str(scratch / "dashboard")]
    return {
        "report": timing(time_command(report, repetitions)),
        "dashboard": timing(time_command(dash, repetitions)),
    }


def measure_scaling(run: PipelineRun, scratch: Path) -> dict[str, float]:
    """Wall time of the same script suite with 1 and with 4 workers on the demo shop (NFR-23)."""
    from aitaf.sampleapp import ShopServer

    seconds: dict[str, float] = {}
    with ShopServer(open_login=True) as shop:
        for workers in (1, 4):
            started = time.monotonic()
            process = _run(
                ["-m", "aitaf", "execute", "--scripts", str(run.out / "scripts"),
                 "--base-url", shop.url, "--db", str(scratch / f"w{workers}.db"),
                 "--evidence", str(scratch / f"ev{workers}"), "--workers", str(workers)],
                timeout=1800,
            )  # fmt: skip
            if process.returncode not in (0, 1):
                raise RuntimeError(
                    f"execute with {workers} workers failed: {_clean(process.stderr[-200:])}"
                )
            seconds[f"workers_{workers}"] = round(time.monotonic() - started, 1)
    seconds["speedup"] = round(seconds["workers_1"] / seconds["workers_4"], 2)
    return seconds


# ------------------------------------------------------------------ report


def _verdict(ok: bool) -> str:
    return "pass" if ok else "FAIL"


def render_summary(summary: dict[str, object]) -> str:
    levels = [LevelResult(**r) for r in summary["levels"]]  # type: ignore[attr-defined]
    stab = summary.get("stability")
    perf = summary.get("performance")
    reg = summary.get("regression")
    scale = summary.get("scaling")
    failed = sum(r.failed for r in levels)
    lines = [
        "# Test summary report",
        "",
        f"*Generated {summary['date']} by `scripts/run_test_levels.py` (version {summary['version']}). "
        "Mock provider only. Review before it is quoted in any document.*",
        "",
        "## Executive summary",
        "",
        f"- **Levels run:** {len(levels)} of {len(LEVELS)}; "
        f"{sum(r.tests for r in levels)} tests, {sum(r.passed for r in levels)} passed, "
        f"{failed} failed, {sum(r.skipped for r in levels)} skipped.",
    ]
    if isinstance(reg, dict):
        lines.append(
            f"- **Regression against the golden run:** {_verdict(not reg['differences'])}."
        )
    if isinstance(stab, dict):
        lines.append(
            f"- **Repeatability (NFR-08):** {_verdict(bool(stab['stable']))} over {stab['runs']} identical runs."
        )
    if isinstance(perf, dict):
        worst = max(float(t["p95_s"]) for t in perf.values())
        lines.append(
            f"- **Response time (NFR-01):** {_verdict(worst <= NFR01_LIMIT_S)}; slowest p95 {worst:.2f} s against {NFR01_LIMIT_S:.0f} s."
        )
    if isinstance(scale, dict):
        lines.append(
            f"- **Parallel speed-up (NFR-23):** {scale['speedup']}x with 4 workers (target {SPEEDUP_TARGET}x): {_verdict(float(scale['speedup']) >= SPEEDUP_TARGET)}."
        )
    lines += [
        "",
        "## Objectives and scope",
        "",
        "Show, with repeatable commands, that AITAF works at every test level (ADR-046), that a "
        "change does not silently alter the pipeline's outcome, and that it meets the response-time "
        "and repeatability requirements. Out of scope: live-model quality (measured separately in "
        "`evaluation/results/RESULTS.md`), Selenium in a real browser and the container image "
        "(checked by CI only).",
        "",
        "## Procedure",
        "",
        "1. Each level is one `pytest` selection by marker with its own JUnit file.",
        "2. The whole pipeline (`aitaf run`, demo shop, three password locator strategies broken so "
        "that healing is needed) runs several times; the first run is compared with "
        "`evaluation/golden/golden_run.json`, all runs with each other.",
        "3. `aitaf report` and `aitaf dashboard` are timed as separate processes, so start-up is included.",
        "",
        "## Results per level",
        "",
        "| Level | What it covers | Tests | Passed | Failed | Skipped | Time (s) |",
        "|---|---|---|---|---|---|---|",
    ]
    purpose = {lv.name: lv.purpose for lv in LEVELS}
    for r in levels:
        lines.append(
            f"| {r.name} | {purpose.get(r.name, '')} | {r.tests} | {r.passed} | {r.failed} | {r.skipped} | {r.seconds} |"
        )
    not_run = [lv.name for lv in LEVELS if lv.name not in {r.name for r in levels}]
    if not_run:
        lines += ["", f"Not run this time: {', '.join(not_run)}."]
    failures = [f"- `{r.name}`: {text}" for r in levels for text in r.failures]
    lines += ["", "### Failures", ""] + (failures or ["None."])
    if isinstance(reg, dict):
        lines += ["", "## Regression (golden run)", "", f"Golden: `{json.dumps(reg['golden'])}`", "",
                  f"Now: `{json.dumps(reg['current'])}`", "",
                  "Differences: " + ("none within tolerance." if not reg["differences"] else "; ".join(reg["differences"]) + ".")]  # fmt: skip
    if isinstance(stab, dict):
        lines += ["", "## Repeatability (NFR-08)", "",
                  f"{stab['runs']} full pipeline runs, {stab['tests']} tests each; run times (s): {stab['seconds']}. "
                  + ("Every test has the same outcome in every run." if stab["stable"] else "Differences: " + "; ".join(stab["notes"]) + ".")]  # fmt: skip
    if isinstance(perf, dict):
        lines += [
            "",
            "## Performance (NFR-01)",
            "",
            "| Operation | Runs | Median (s) | p95 (s) | Max (s) |",
            "|---|---|---|---|---|",
        ]
        for name, t in perf.items():
            lines.append(
                f"| {name} | {t['runs']} | {t['median_s']} | {t['p95_s']} | {t['max_s']} |"
            )
    if isinstance(scale, dict):
        lines += [
            "",
            "## Parallel workers (NFR-23)",
            "",
            f"1 worker {scale['workers_1']} s, 4 workers {scale['workers_4']} s, speed-up {scale['speedup']}x.",
        ]
    machine: dict[str, object] = summary["machine"]  # type: ignore[assignment]
    lines += [
        "",
        "## Limits",
        "",
        f"- One machine ({machine['system']}, {machine['cpus']} logical CPUs, Python {machine['python']}); NFR-01 and NFR-23 name a 4-core, 8 GB reference machine, which this is not necessarily.",
        "- Mock provider and one demo application: the results show the pipeline is repeatable, not that live output is good.",
        "- The author wrote the tests and ran them; there is no independent tester (ADR-047).",
        "- Timings include process start-up and are one sample of a shared machine, not a benchmark.",
        "- Defects found by these levels are in `DEFECT_LOG.md`; requirement results are in `ACCEPTANCE_MATRIX.md`.",
        "",
    ]
    return "\n".join(lines)


def build_summary(args: argparse.Namespace) -> dict[str, object]:
    from aitaf import __version__

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    wanted = set(args.levels.split(",")) if args.levels else {lv.name for lv in LEVELS}
    unknown = wanted - {lv.name for lv in LEVELS}
    if unknown:
        raise SystemExit(f"unknown level: {', '.join(sorted(unknown))}")
    summary: dict[str, object] = {
        "date": date.today().isoformat(),
        "version": __version__,
        "machine": {
            "system": platform.system(),
            "cpus": os.cpu_count(),
            "python": platform.python_version(),
        },
        "levels": [asdict(run_level(lv, out)) for lv in LEVELS if lv.name in wanted],
    }
    if args.skip_pipeline:
        return summary
    work = Path(tempfile.mkdtemp(prefix="aitaf_levels_"))
    try:
        runs = [run_pipeline(work, f"run{i + 1}") for i in range(args.runs)]
        snap = runs[0].snapshot
        if args.update_golden and snap:
            GOLDEN.parent.mkdir(parents=True, exist_ok=True)
            GOLDEN.write_text(
                json.dumps(snap, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n"
            )
        golden = json.loads(GOLDEN.read_text(encoding="utf-8")) if GOLDEN.is_file() else {}
        summary["regression"] = {
            "golden": golden, "current": snap,
            "differences": compare_golden(snap, golden, args.tolerance) if golden else ["no golden run committed"],
        }  # fmt: skip
        stable, notes = stability(runs)
        summary["stability"] = {
            "runs": len(runs), "stable": stable, "notes": notes,
            "tests": len(runs[0].outcomes), "seconds": [r.seconds for r in runs],
        }  # fmt: skip
        if runs[0].returncode == 0:
            summary["performance"] = {
                k: asdict(v) for k, v in measure_performance(runs[0], args.perf_runs, work).items()
            }
            if args.scaling:
                summary["scaling"] = measure_scaling(runs[0], work)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return summary


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="run_test_levels", description=__doc__)
    parser.add_argument("--levels", help="comma list of: " + ", ".join(lv.name for lv in LEVELS))
    parser.add_argument(
        "--runs", type=int, default=5, help="full pipeline runs for stability (default 5)"
    )
    parser.add_argument(
        "--perf-runs", type=int, default=10, help="repetitions per timed command (default 10)"
    )
    parser.add_argument("--tolerance", type=int, default=2, help="allowed drift in outcome counts")
    parser.add_argument(
        "--scaling", action="store_true", help="also time 1 versus 4 workers (NFR-23)"
    )
    parser.add_argument("--skip-pipeline", action="store_true", help="levels only")
    parser.add_argument(
        "--update-golden", action="store_true", help="rewrite the golden run from run 1"
    )
    parser.add_argument(
        "--out", default="reports/test_summary", help="JUnit and JSON output folder"
    )
    parser.add_argument("--report", default="docs/project-management/TEST_SUMMARY_REPORT.md")
    args = parser.parse_args(argv)
    summary = build_summary(args)
    out = Path(args.out)
    (out / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    Path(args.report).write_text(render_summary(summary), encoding="utf-8", newline="\n")
    print(f"wrote {args.report} and {out / 'summary.json'}")
    levels = [LevelResult(**r) for r in summary["levels"]]  # type: ignore[attr-defined]
    reg = summary.get("regression")
    stab = summary.get("stability")
    bad = any(r.failed for r in levels)
    bad = bad or (isinstance(reg, dict) and bool(reg["differences"]))
    bad = bad or (isinstance(stab, dict) and not stab["stable"])
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
