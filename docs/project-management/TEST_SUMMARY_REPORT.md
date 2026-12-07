# Test summary report

*Generated 2026-12-01 by `scripts/run_test_levels.py` (version 1.0.0-rc2). Mock provider only. Review before it is quoted in any document.*

## Executive summary

- **Levels run:** 4 of 4; 1508 tests, 1508 passed, 0 failed, 0 skipped.
- **Regression against the golden run:** pass.
- **Repeatability (NFR-08):** pass over 5 identical runs.
- **Response time (NFR-01):** pass; slowest p95 4.26 s against 5 s.
- **Parallel speed-up (NFR-23):** 1.78x with 4 workers (target 2.5x): FAIL.

## Objectives and scope

Show, with repeatable commands, that AITAF works at every test level (ADR-046), that a change does not silently alter the pipeline's outcome, and that it meets the response-time and repeatability requirements. Out of scope: live-model quality (measured separately in `evaluation/results/RESULTS.md`), Selenium in a real browser and the container image (checked by CI only).

## Procedure

1. Each level is one `pytest` selection by marker with its own JUnit file.
2. The whole pipeline (`aitaf run`, demo shop, three password locator strategies broken so that healing is needed) runs several times; the first run is compared with `evaluation/golden/golden_run.json`, all runs with each other.
3. `aitaf report` and `aitaf dashboard` are timed as separate processes, so start-up is included.

## Results per level

| Level | What it covers | Tests | Passed | Failed | Skipped | Time (s) |
|---|---|---|---|---|---|---|
| unit | modules and cross-module, fakes | 1451 | 1451 | 0 | 0 | 266.9 |
| acceptance | one check per requirement, no browser | 35 | 35 | 0 | 0 | 102.6 |
| integration | one component or the pipeline in real Chromium | 8 | 8 | 0 | 0 | 307.6 |
| system | whole pipeline end to end, scenarios S1 to S9, plus browser acceptance | 14 | 14 | 0 | 0 | 461.6 |

### Failures

None.

## Regression (golden run)

Golden: `{"cases_approved": 54, "categories": {"locator": 9}, "failed": 9, "healing_proposed": 1, "passed": 45, "requirements": 20, "results": 54, "scripts": 54}`

Now: `{"requirements": 20, "cases_approved": 54, "scripts": 54, "results": 54, "passed": 45, "failed": 9, "healing_proposed": 1, "categories": {"locator": 9}}`

Differences: none within tolerance.

## Repeatability (NFR-08)

5 full pipeline runs, 54 tests each; run times (s): [220.1, 211.1, 203.4, 205.5, 212.1]. Every test has the same outcome in every run.

## Performance (NFR-01)

| Operation | Runs | Median (s) | p95 (s) | Max (s) |
|---|---|---|---|---|
| report | 10 | 2.48 | 3.52 | 3.52 |
| dashboard | 10 | 3.59 | 4.26 | 4.26 |

## Parallel workers (NFR-23)

1 worker 101.2 s, 4 workers 56.8 s, speed-up 1.78x.

## Limits

- One machine (Windows, 12 logical CPUs, Python 3.12.10); NFR-01 and NFR-23 name a 4-core, 8 GB reference machine, which this is not necessarily.
- Mock provider and one demo application: the results show the pipeline is repeatable, not that live output is good.
- The author wrote the tests and ran them; there is no independent tester (ADR-047).
- Timings include process start-up and are one sample of a shared machine, not a benchmark.
- Defects found by these levels are in `DEFECT_LOG.md`; requirement results are in `ACCEPTANCE_MATRIX.md`.
