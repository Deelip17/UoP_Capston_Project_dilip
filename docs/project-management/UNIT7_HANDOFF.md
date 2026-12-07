# Unit 7 handoff for writing the two documents

> **Update of 4 Dec 2026 (Unit 8 work after the Unit 7 tag).** The figures below describe the state on 30 Nov 2026 (`v1.0.0-rc2`). Since then: tests 1,509 (unit 1,452), all passing; defects 12 and limitations 13; response time p95 3.52 s and 4.26 s and speed-up 1.78x in the 1 Dec rerun (29 Nov: 2.48 s, 3.47 s, 2.08x); and **script executability was improved by a page-flow fix**: 83.3% (mock) and 55.2% (live) on the same cases, development set, not independent (the published 38.9% and 33.3% stay as published). The Unit 8 documents use the updated figures in `docs/report-kit/REPORT_ASSEMBLY_KIT.md` section 3. If the Unit 7 documents are already submitted, leave them as they are; they were correct on 30 Nov.

**Purpose:** everything needed to write Unit 7 document 1 (Part A system testing and documentation, Part B maintenance plan) and document 2 (Part C initial project report, Chapters 1 to 6) without inventing anything. Quote only what is in this file, in `PROGRESS_LOG.md`, in the files named beside each fact, or in the evidence folders. Anything under "Do not claim" must not appear as an achievement.
**State described:** release candidate `1.0.0-rc2` on `develop` (CI and Integration green on the tagged commit; the weekly maintenance workflow has run). **Repository (public):** https://github.com/Deelip17/UoP_Capston_Project_dilip
*AI-assisted file. The author reviews every statement before it enters a submitted document (ADR-009).*

## 1. Summary

Unit 7 added no new product features. It tested the integrated system at four levels, fixed the defects the review of Unit 6 had found, measured repeatability and response time, and wrote the maintenance plan and its automation. All 1,466 tests passed in the last full run, the same pipeline run five times gave the same outcome for every test, and the report and Dashboard commands responded in under 3.5 s (95th percentile). Two targets are **not met**: script executability (38.9% mock, 33.3% live, target 80%) and parallel speed-up (2.08x with four workers, target 2.5x). Acceptance testing was a self-review by the author, the only acceptor: 34 of 39 functional requirements met, 5 partly met, none failed. Nine defects were found and fixed; eleven limitations remain stated.

## 2. Part A facts: system testing

**Levels (ADR-046)** (source: `TEST_SUMMARY_REPORT.md`, `tests/README.md`):

| Level | What it does | Tests | Result |
|---|---|---|---|
| Unit and cross-module | Modules with fakes; black-box and white-box | 1,409 | all passed |
| Acceptance (fast) | One check per functional requirement, no browser | 35 | all passed |
| Integration | One component or the pipeline in real Chromium | 8 | all passed |
| System | Whole pipeline end to end in Chromium, scenarios S1 to S9, plus 4 browser acceptance checks | 14 | all passed |
| Regression | Full suite on every push; one pipeline run compared with a committed golden run (`evaluation/golden/golden_run.json`) | n/a | no difference within tolerance |
| Stability | Same pipeline run 5 times | 5 runs, 54 tests each | identical outcome every time |
| Performance | `aitaf report` 2.48 s and `aitaf dashboard` 3.47 s at p95 over 10 runs each (limit 5 s) | 20 timed runs | NFR-01 met |
| Parallel workers | 1 worker 90.0 s, 4 workers 43.2 s | 2 runs | 2.08x, NFR-23 **not met** |
| Container (S10) | Image build and pipeline run inside it | CI job `docker` | verified by CI only |

**System scenarios** (`tests/system/test_system_scenarios.py`): S1 happy path (20 requirements to report and Dashboard); S2 healing on a changed page, original scripts never edited; S3 human gate stops the run; S4 provider outage, output labelled as mock; S5 hostile and invalid input; S6 host outside the allow-list refused; S7 killed run reported as incomplete, database intact; S8 repeatability; S9 approving a repair updates the stored locator and the script file. Each drives the real command line in a subprocess against the local demo shop, mock provider.

**Acceptance** (`ACCEPTANCE_MATRIX.md`, generated from test docstrings and JUnit): 34 met, 5 partly met. Partly met: FR-12 (executability below target), FR-13 and FR-17 (Selenium only with a fake driver), FR-32 (stub renderer in the fast test; real PDF covered by an integration test), FR-33 (no code-coverage tile). The author is the only acceptor (ADR-047).

**Defects and limitations** (`DEFECT_LOG.md`): 10 defects (4 high, 4 medium, 2 low), all fixed, each with a commit and a regression test; 12 limitations (L-001 to L-012). D-010 (a healing rate above 100%) and L-012 (a wrong-page failure labelled as a locator failure) were found in Unit 8 demo preparation. Found by: the review of Unit 6 (D-001 to D-005), CI and the release workflow (D-006 to D-008), the system tests (D-009). The acceptance tests and the runner found limits, not new defects. Examples worth telling: D-001 the report counted a missing locator as "executable" (100%) while the evaluation said 38.9%; D-002 the healer repaired a "remove" locator to the opposite "add" button, now refused by an intent guard; D-009 the output label claimed a live model after a provider outage.

**Screenshots and logs of passed and failed cases:** `evidence/unit07/logs/E16_test_cases_by_level.txt` (cases per level), `evidence/unit07/E16_test_summary/` (JUnit files, `summary.json`). A product test that fails by design appears in the Unit 6 report screenshots (E11): the demonstration run passes 21 and fails 33 of 54 generated scripts, mostly locator failures after the password locator is broken; use that as the failed-case example, labelled as such.

**Evaluation (reflection):** comprehensive testing found what unit tests alone did not: a misleading label under outage (D-009), the need for the intent guard, and the five partly-met requirements. Limits: one tester who is also the author, a demo application, and mostly the mock provider.

## 3. Part B facts: maintenance plan

Source: `docs/maintenance/MAINTENANCE_PLAN.md`, `RELEASE_CHECKLIST.md`.
- **Four types with project examples:** corrective (D-001, D-002, D-009), adaptive (CI notices about the retirement of the Node 20 runtime for Actions and the move of `ubuntu-latest` to a newer image; Playwright and model changes), perfective (L-001, L-002, L-006, L-011), preventive (Dependabot, weekly audit, golden run, lint, types, import rules).
- **Schedule:** every push (CI), every pull request (Integration), weekly Monday (Dependabot and `scheduled-maintenance.yml`: `pip-audit`, outdated list, default tests), before each release (test runner and checklist), quarterly (live evaluation, about USD 0.07 per pass in this project).
- **Versions, bugs, enhancements:** semantic versions with release candidates; the release workflow refuses a tag that does not match the package version and changelog (this caught D-007); issue templates for bugs, enhancements and change requests; an ADR before any architecture change; Git, pinned requirements, versioned prompts, numbered schema migrations and the golden run as configuration management.
- **Risks (8):** model provider change, dependency vulnerability, platform retirement, browser update, tested application change, personal data in prompts or reports, single maintainer, documentation drift; each with probability, impact, response (avoid, mitigate, transfer or accept; Oguz, 2025, Chapter 10), control and residual risk. Six are mitigated, one avoided, two accepted; transfer is not used because there is no contract. The plan says it is for a prototype and that real use needs a security review and a data protection assessment by the responsible functions.

## 4. Part C facts: initial report

Use `docs/report-kit/REPORT_ASSEMBLY_KIT.md` (chapter map and word budget, facts sheet, figure and table list, evidence and appendices maps, Gantt template, consistency checks) and `docs/report-kit/GLOSSARY.md`. Chapter 2 depends on the author's reading notes and verified sources (`docs/project-management/CHAPTER2_SOURCE_MAP.md`); until then write Chapter 2 only from sources already verified, and leave visible placeholders. Combine the Unit 3 (Week 3) and Unit 6 (Week 6) documents; add instructor feedback only once the author has entered it; put the Unit 7 test results in Chapter 4.

## 5. Evidence

| ID | Content | Location |
|---|---|---|
| E16 | Test summary: report, JUnit files, summary JSON, case listing | `docs/project-management/TEST_SUMMARY_REPORT.md`, `evidence/unit07/` |
| E16a | Maintenance automation: Dependabot, issue templates, first scheduled run | `.github/`, `docs/maintenance/` (screenshots to be taken) |
| E18 | Gantt achieved against planned | author to create from the kit's template |
| Screenshots | Per `UNIT7_SCREENSHOT_GUIDE.md` | `evidence/unit07/screenshots/` |

## 6. Reading map (course readings first, ADR-020)

Unit 7 readings (full records in the author's reference register; cite only those): Hrupa (2024), What is system testing in software testing; BrowserStack (2025), What is system testing; Miller (2024), Capstone project outline essentials; Thales (n.d.), four types of software maintenance; 5-Minute Lessons by Victor (2024), types of software maintenance (video). Use them as follows: system testing definitions and types (Hrupa, BrowserStack) for Part A; the four maintenance types (Thales, the video) for Part B; the outline guidance (Miller) for Part C structure. Add nothing that is not verified.

## 7. Do not claim

- That the system is production-ready or tested by independent users: one author, one acceptor, a demo shop.
- That script executability or parallel speed-up meets its target. Neither does.
- That Selenium ran in a real browser, or that the Docker image ran on the author's machine (CI only).
- That the mock-provider results describe the quality of a language model; live runs are one small run each.
- That acceptance criteria were checked by users; the matrix is a self-review.
- That the golden run proves correctness: it was written from a run at this version and detects change only.
- A qualitative score from the `AI1` rows; use only the author's `R1` self-review.
- The classifier's 88.0% as independent; independent figures are 66.0%, 75.4% and 80.7% (ADR-043).
- Any legal, privacy or compliance conclusion (GDPR wording needs the Data Privacy Officer).
- Platform notices as incidents: they are warnings seen in CI, cited only as examples of adaptive maintenance.

## 8. Author to-do before submission

1. Take the screenshots in `UNIT7_SCREENSHOT_GUIDE.md` (the evidence session covers the signed-out pages; you run the terminal ones and check each image for personal data).
2. Chapter 2 is not blocked: it uses the sources already verified and read (the two extra candidate sources were dropped); enter instructor feedback; decide O-16 to O-19.
3. Fill the planned column of the Gantt and any achieved hours you actually recorded.
4. Run Cowork with the two prompts at the end of the screenshot guide, then review both documents yourself (ADR-009).
5. Check word counts: document 1 inside 1,000 to 1,500, Part C inside 8,000 to 12,000.
