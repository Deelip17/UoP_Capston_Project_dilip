# Unit 7 evidence session brief (screenshots only)

Paste this file's path or content into a new Claude Code session opened in the repository folder. That session does **screenshots only**. It must not change code, tests, docs or version numbers, and must not commit or push unless the user asks.

## 1. Goal

Capture the signed-out public pages listed below and save them in `evidence/unit07/screenshots/` with the exact file names. Repository: https://github.com/Deelip17/UoP_Capston_Project_dilip (public, branch `develop`). The master list with captions is `docs/project-management/UNIT7_SCREENSHOT_GUIDE.md` section 2.

## 2. Hard rules

1. Never add `Co-Authored-By` or any AI attribution to commits, tags or PR text. Do not commit or push.
2. Do not log in to GitHub. Use a fresh, non-persistent browser context: no cookies, no avatar. A page that asks for a sign-in is skipped and reported; the user captures it.
3. No user name, local path or bookmarks in any image.
4. No secrets. If a page unexpectedly shows one, stop and tell the user.
5. Do not click anything that changes GitHub (star, fork, issue, pull request).
6. Do not run tests, `aitaf`, Docker or the test runner; use what is already in the repository and on GitHub.

## 3. Setup

```
pip install playwright
playwright install chromium
```

Chromium through Playwright, fresh context, viewport 1440 x 900, `device_scale_factor` 1.25, `color_scheme="light"`. Wait for `networkidle` and 1 second before each capture. Crop to the content (no browser chrome). For long pages capture the first screen unless a note says otherwise.

## 4. Required shots

Base: `https://github.com/Deelip17/UoP_Capston_Project_dilip`

| File | Page | Capture |
|---|---|---|
| `E16_01_test_summary_report.png` | `/blob/develop/docs/project-management/TEST_SUMMARY_REPORT.md` | executive summary and the results-per-level table |
| `E16_02_acceptance_matrix.png` | `/blob/develop/docs/project-management/ACCEPTANCE_MATRIX.md` | the summary line and the first rows of the table |
| `E16_03_defect_log.png` | `/blob/develop/docs/project-management/DEFECT_LOG.md` | the defects table |
| `E16_04_actions_ci_green.png` | `/actions/workflows/ci.yml` | list of runs with the latest green |
| `E16_05_actions_integration_green.png` | `/actions/workflows/integration.yml` | list of runs with the latest green |
| `E16a_01_maintenance_plan.png` | `/blob/develop/docs/maintenance/MAINTENANCE_PLAN.md` | executive summary and the four types table |
| `E16a_02_maintenance_risks.png` | same page | the risk table (scroll to it) |
| `E16a_03_release_checklist.png` | `/blob/develop/docs/maintenance/RELEASE_CHECKLIST.md` | whole list |
| `E16a_04_dependabot_config.png` | `/blob/develop/.github/dependabot.yml` | file content |
| `E16a_05_issue_templates.png` | `/tree/develop/.github/ISSUE_TEMPLATE` | the folder listing |
| `E16a_06_scheduled_maintenance_runs.png` | `/actions/workflows/scheduled-maintenance.yml` | list of runs with the latest green |
| `E17e_release_rc2.png` | `/releases` | the `v1.0.0-rc2` entry, if it exists |

## 5. Not for this session (the user takes them)

- `E16_06_system_tests_terminal.png`: terminal running `python -m pytest -m system -v --no-cov` (about 7 minutes; shows 14 passed).
- `E16_07_levels_runner_terminal.png`: terminal running `python scripts/run_test_levels.py --levels unit,acceptance --skip-pipeline` (short run) or a crop of the generated report.
- Sign-in-only pages (Actions job logs), taken in a private window with the bookmarks bar hidden.
- The Gantt chart (E18), made by the author.

## 6. Final report to the user

List each file saved with its size, each shot skipped and why, and anything unexpected on a page (for example a red run, a stale contributor entry, a missing release). Do not retry a failed page more than twice.
