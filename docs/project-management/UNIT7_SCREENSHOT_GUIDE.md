# Unit 7: screenshot guide, assignment coverage and Cowork prompts

*AI-assisted. Review before use (ADR-009). "Doc 1" = Parts A and B; "Doc 2" = Part C (initial project report).*

## 1. Set up once (5 minutes)

1. Open GitHub in a private window, signed out, bookmarks bar hidden, browser zoom 100%.
2. Terminal shots: use a clean terminal with a large font; run from the repository folder; crop out your user name and folder path (use a prompt that shows only the folder name).
3. Save every image in `evidence/unit07/screenshots/` with the file name in the table; register each in `evidence/EVIDENCE_REGISTER.md` (ID, what it shows, date, document and figure number).
4. Check every image for personal data, employer names, keys and bookmarks before it is committed.

## 2. Shot list

| # | File | Shows | Used in | Caption (draft) |
|---|---|---|---|---|
| 1 | `E16_01_test_summary_report.png` | Test summary report: summary and results per level | Doc 1 A, Doc 2 Ch 4 | Figure 1. Test summary: 1,466 tests over four levels, all passed (mock provider) |
| 2 | `E16_06_system_tests_terminal.png` | Terminal: `pytest -m system -v`, 14 passed | Doc 1 A | Figure 2. System test run, scenarios S1 to S9 and browser acceptance |
| 3 | `E16_07_levels_runner_terminal.png` | Terminal: the level runner | Doc 1 A | Figure 3. One command runs every test level |
| 4 | `E16_02_acceptance_matrix.png` | Acceptance matrix | Doc 1 A, Doc 2 App B | Figure 4. Acceptance matrix: 34 met, 5 partly met (self-review by the author) |
| 5 | `E16_03_defect_log.png` | Defect log | Doc 1 A, Doc 2 Ch 4 | Figure 5. Defects found and fixed, each with a commit and a test |
| 6 | `E16_04_actions_ci_green.png`, `E16_05_actions_integration_green.png` | CI and Integration green | Doc 1 A | Figure 6. CI and Integration workflows on the release commit |
| 7 | `E11` report screenshot from Unit 6 (failed tests with causes) | A failed-case example | Doc 1 A | Figure 7. Failed generated scripts with their analysed causes (demonstration run) |
| 8 | `E16a_01_maintenance_plan.png` | Maintenance plan, four types | Doc 1 B | Figure 8. Maintenance plan: four types with project examples |
| 9 | `E16a_02_maintenance_risks.png` | Risk table | Doc 1 B, Doc 2 Ch 5 | Figure 9. Post-deployment risks and controls |
| 10 | `E16a_03_release_checklist.png` | Release checklist | Doc 1 B | Figure 10. Release checklist |
| 11 | `E16a_04_dependabot_config.png`, `E16a_05_issue_templates.png`, `E16a_06_scheduled_maintenance_runs.png` | Maintenance automation | Doc 1 B | Figure 11. Dependabot, issue templates and the weekly maintenance run |
| 12 | `E17e_release_rc2.png` | Release `v1.0.0-rc2` | Doc 2 Ch 3, App C | Figure 12. Release candidate on GitHub |
| 13 | Architecture diagram from `docs/architecture/diagrams/` | System architecture | Doc 2 Ch 3 | as in the diagram file |
| 14 | `evaluation/results/charts/*.png` | Healing, classification, generation | Doc 2 Ch 4 | as in `RESULTS.md` |
| 15 | `E18_gantt_achieved_vs_planned.png` | Gantt (author makes it) | Doc 2 Ch 3 or App D | Figure: achieved against planned |

Doc 1 has room for about six images inside 1,500 words; choose rows 1, 2, 4, 5, 8, 11 and put the rest in an appendix or leave them out. Doc 2 has no such limit.

## 3. Assignment coverage

| Part | Task | Where it is answered | Evidence |
|---|---|---|---|
| A | System testing: several levels, screenshots or logs of passed and failed cases | `UNIT7_HANDOFF.md` section 2 | rows 1 to 7 |
| A | Test documentation: objectives, scope, test cases, procedures, results; bugs and limitations and how handled | `TEST_SUMMARY_REPORT.md`, `DEFECT_LOG.md` | rows 1, 4, 5 |
| A | Evaluation: how comprehensive testing supports reliability | handoff section 2 (reflection) | text |
| B | Maintenance strategy: four types, schedule | `MAINTENANCE_PLAN.md` sections 1 and 2 | rows 8, 11 |
| B | Maintenance documentation: versions, bugs, enhancements, version control and configuration management | plan section 3, `RELEASE_CHECKLIST.md` | rows 10, 11 |
| B | Risks and mitigation | plan section 4 | row 9 |
| C | Preliminary sections: title, abstract, acknowledgements, contents, lists, abbreviations | `docs/report-kit/` (glossary, figure and table list) | text |
| C | Chapters 1 to 6 | `REPORT_ASSEMBLY_KIT.md` section 2 | rows 12 to 15 |
| C | References (APA 7) and appendices | kit sections 5 and 6 | register |

## 4. Alignment with the project objectives (state only what holds)

O1 requirement coverage and O4 classification accuracy: see `RESULTS.md`; O2 script executability: **not met** (38.9% mock, 33.3% live, target 80%); healing (O3) 32 of 37 seeded mutations repaired and all correct on the mock sample shop; NFR-01 response time met; NFR-08 repeatability met; NFR-23 parallel speed-up **not met**. Everything is a demonstration on a local shop, mostly with the mock provider.

## 5. Prompts for Cowork

Give Cowork access to the repository folder and the workspace folder. If it cannot see the repository, copy `docs/`, `evidence/` and `evaluation/` into the workspace first. Run the prompts **one at a time**.

### Prompt 1: document 1 (Parts A and B)

```text
Written for: Cowork, preparing the Unit 7 assignment document 1 (Part A: System Testing and Documentation; Part B: System Maintenance Plan) for the MSIT Capstone.

Task: write document 1 as a Word document, using only the sources below.

Read first (in this order):
1. 01_UNIT_INSTRUCTIONS/Unit07_Testing_Maintenance_Documentation.md (assignment and rubric; apply the Part A and Part B rows)
2. docs/project-management/UNIT7_HANDOFF.md in the repository (facts, do-not-claim list, reading map)
3. docs/project-management/UNIT7_SCREENSHOT_GUIDE.md sections 2 to 4 (figures, captions, coverage)
4. docs/project-management/TEST_SUMMARY_REPORT.md, ACCEPTANCE_MATRIX.md, DEFECT_LOG.md
5. docs/maintenance/MAINTENANCE_PLAN.md and RELEASE_CHECKLIST.md
6. docs/project-management/PROGRESS_LOG.md (the only source of issues and challenges)
7. evidence/EVIDENCE_REGISTER.md and the images in evidence/unit07/screenshots/ (match by file name)
8. reference-library/MASTER_REFERENCES.md: only the Unit 7 course readings (Hrupa 2024; BrowserStack 2025; Miller 2024; Thales n.d.; 5-Minute Lessons by Victor 2024). Cite only these, in APA 7 with their links; add no other and invent none.

Structure and format:
- 1,300 to 1,450 words excluding references and title (hard limits 1,000 to 1,500); double-spaced Times New Roman 12 pt; headings "Part A: System Testing and Documentation" and "Part B: System Maintenance Plan" with the three tasks of each as sub-headings; at most six screenshots inside the text as numbered, captioned figures (use the captions from the guide, say mock or live where relevant).
- Part A about 800 words: testing levels used and why (connect to the course readings on system testing), the system scenarios, the acceptance self-review and its one-acceptor limit, regression, repeatability and response time, results with counts, bugs and limitations and how each was resolved or documented, and a short evaluation of what comprehensive testing contributed. Include the two targets that are not met (executability, parallel speed-up).
- Part B about 550 words: the four maintenance types with project examples, the schedule, version, bug and enhancement management, how Git and configuration management support it, and the risks with mitigation. Connect to the course readings on maintenance types.

Rules:
- Quote issues and challenges only if they are in PROGRESS_LOG.md or DEFECT_LOG.md. Do not invent results, numbers, quotes or references.
- Follow the "Do not claim" list in the handoff exactly.
- First person singular, academic tone, past tense for what was built, present tense for the plan. Mark anything unsure instead of guessing. Give no legal, privacy or compliance conclusions.

Deliver: the .docx, then a short report with (a) word count per part and total, (b) a checklist showing where each of the six tasks is covered, (c) figures used and any missing (use a visible placeholder "[Figure n: expected file name]"), (d) any statement you could not support from the sources. I will review and edit the document before submitting.
```

### Prompt 2: document 2 (Part C, Chapters 1 to 6)

```text
Written for: Cowork, preparing the Unit 7 Part C initial project report (Chapters 1 to 6 with preliminary and additional sections) for the MSIT Capstone.

Task: assemble the initial report as one Word document, built from a Markdown manuscript in final-report/ (the manuscript is the single source), following the Capstone Project Report Template in the workspace.

Read first (in this order):
1. 01_UNIT_INSTRUCTIONS/Unit07_Testing_Maintenance_Documentation.md (Part C rows of the rubric)
2. docs/report-kit/REPORT_ASSEMBLY_KIT.md (chapter map, word budget, facts sheet, appendices map, consistency checks) and docs/report-kit/GLOSSARY.md (terms, abbreviations, writing conventions)
3. docs/project-management/UNIT7_HANDOFF.md and UNIT6_HANDOFF.md (facts and do-not-claim lists)
4. The Week 3 and Week 6 documents and final-report/CHAPTER1 to CHAPTER6 files in the workspace (combine them; make terminology and numbers consistent)
5. evaluation/results/RESULTS.md, TEST_SUMMARY_REPORT.md, ACCEPTANCE_MATRIX.md, DEFECT_LOG.md, MAINTENANCE_PLAN.md
6. final-report/CHAPTER2_SOURCE_MAP.md and the author's reading notes; reference-library/MASTER_REFERENCES.md (only records marked Verified)

Structure: preliminary sections (title page, abstract written last, acknowledgements as a placeholder for the author, table of contents, lists of tables and figures, abbreviations from the glossary); Chapters 1 to 6 with the word budget in the kit (total 8,000 to 12,000, target 9,500 to 10,500); references in APA 7; appendices A to E as in the kit.

Rules:
- Use only numbers from the facts sheet or the cited tables; the same number must not differ between chapters. Label mock and live results; keep tuned and independent classification results apart.
- Chapter 2: write only from sources the author has verified and read; where a source is missing, leave a visible placeholder "[SOURCE NEEDED: topic]". Never invent or guess a reference, a finding or a quotation.
- Instructor feedback: leave "[FEEDBACK TO ENTER]" placeholders until the author provides it.
- Follow the "Do not claim" lists. No client names, employer information, local paths or keys.
- First person singular, academic tone. Mark anything unsure. Give no legal, privacy or compliance conclusions.

Deliver in stages and stop after each for my review: (1) the chapter outline with word counts; (2) Chapters 1, 3, 4, 5, 6 as Markdown in final-report/; (3) Chapter 2 with its placeholders; (4) the Word document and a report with total word count, a list of every placeholder, and every statement you could not support from the sources. I will review and edit everything before submitting.
```

## 6. Before you submit

1. Every figure is captioned, numbered in order and referred to in the text.
2. Word counts are inside the limits (Doc 1 1,000 to 1,500; Doc 2 8,000 to 12,000).
3. No placeholder, "[SOURCE NEEDED]" or "[FEEDBACK TO ENTER]" remains.
4. Every reference opens and matches its record; no reference is invented.
5. The document says the acceptance testing was a self-review and that two targets were not met.
