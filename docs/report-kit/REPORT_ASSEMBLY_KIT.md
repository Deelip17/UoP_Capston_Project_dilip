# Report assembly kit (Unit 7, slice U7-7)

*Written 30 Nov 2026 for the person assembling Part C and Document 1 (the author, or a document assistant working from the repository). Everything here points to a file in the repository or in the author's private workspace; nothing is new evidence. AI-assisted; the author reviews it before use (ADR-009).*

> **Unit 8:** the final report is 13,000 to 15,000 words; its chapter plan, word budget, stale-value table and prompt are in `docs/project-management/UNIT8_REPORT_PLAN.md`. Section 3 below stays the single facts sheet for the report, the slides and the video.

## 1. How to use this kit

1. Take the numbers only from section 3 (facts sheet). If a number is not there, find it in the file named beside it; never from memory.
2. Take chapter content from section 2, in that order of sources.
3. Use `GLOSSARY.md` for terms and the abbreviation list; use "targets" for planned numbers and "results" only for measured ones.
4. Cite only references with a Verified record in the author's reference register (ADR-009). The two extra candidate sources (requirements-to-test generation, failure triage) were dropped on 30 Nov 2026; do not cite them.
5. Every AI-drafted paragraph is reviewed by the author before submission.

## 2. Chapter map and word budget (Part C, target about 9,500 to 10,500 words)

| Section | Words | Sources, in order | What to do | Status |
|---|---|---|---|---|
| Abstract | 250 | Section 3 below | Write last; measured numbers and the limits | to write |
| Ch 1 Introduction | 1,200 | Unit 1 and Unit 2 revised documents; `docs/requirements/` | Align to objectives O1 to O8; scope and limits as built | to revise |
| Ch 2 Literature review | 1,800 | `CHAPTER2_SOURCE_MAP.md` and the author's reading notes | Only from sources read and verified; comparison table and research gap | to write from verified, read sources; **not a blocker** (decision 30 Nov 2026) |
| Ch 3 System design and methodology | 1,800 | `docs/architecture/`, `docs/cicd`, `GIT_STRATEGY.md`, `docs/user-guide/DEPLOYMENT.md` | Label each control Implemented, Designed-only, Inherited or Out of scope | to revise |
| Ch 4 Results and evaluation | 2,300 | `evaluation/results/RESULTS.md`, `TEST_SUMMARY_REPORT.md`, `ACCEPTANCE_MATRIX.md`, `DEFECT_LOG.md` | Keep tuned and independent results apart; state mock versus live | to revise |
| Ch 5 Discussion | 1,300 | Chapter 4, `MAINTENANCE_PLAN.md`, limitations in `DEFECT_LOG.md` | Compare with Chapter 2; maintenance implications | to revise |
| Ch 6 Conclusion | 700 | Chapters 4 and 5 | Contributions, objectives met and not met, future work | to revise |
| References and appendices | not counted | reference register; section 6 below | APA 7 | to consolidate |

Document 1 (Parts A and B, 1,300 to 1,450 words; hard limits 1,000 to 1,500): Part A system testing and documentation about 800 words, Part B maintenance plan about 550 words. Leave the sentences that depend on the screenshots until the screenshot guide is done (U7-8).

## 3. Facts sheet (quote these, with the file that holds them)

| Fact | Value | Source file |
|---|---|---|
| Tests at the last full run (1 Dec 2026, after the Unit 8 fixes) | 1,508 across four levels, all passed (unit 1,451; acceptance 35; integration 8; system 14). The Unit 7 run of 29 Nov had 1,466 | `TEST_SUMMARY_REPORT.md` |
| Code coverage | 94% overall, gate 80% | CI, `PROGRESS_LOG.md` |
| Acceptance (author as the only acceptor) | 34 of 39 requirements met, 5 partly met (FR-12, FR-13, FR-17, FR-32, FR-33), none failed | `ACCEPTANCE_MATRIX.md` |
| Defects | 12 found and fixed (5 high, 5 medium, 2 low); 13 known limitations (D-010 to D-012 and L-012, L-013 came from Unit 8 preparation) | `DEFECT_LOG.md` |
| Repeatability (NFR-08) | 5 full pipeline runs gave the same outcome for all 54 tests | `TEST_SUMMARY_REPORT.md` |
| Response time (NFR-01) | p95 3.52 s (report) and 4.26 s (Dashboard) over 10 runs each on 1 Dec 2026; limit 5 s. The Unit 7 run of 29 Nov gave 2.48 s and 3.47 s: the figures vary with machine load, both are under the limit | `TEST_SUMMARY_REPORT.md` |
| Parallel speed-up (NFR-23) | 1.78x with 4 workers on 1 Dec 2026 (2.08x on 29 Nov); target 2.5x; **not met** either time | `TEST_SUMMARY_REPORT.md`, L-011 |
| Script executability (O2) | **Published evaluation:** 38.9% with the mock provider (21 of 54), 33.3% with a live model (8 of 24); target 80%, not met. **After the Unit 8 page-flow fix, on the same cases (development set, not independent):** 83.3% mock (45 of 54), 55.2% live (16 of 29 accepted scripts, from 60 cases; one run). The target is met only by the mock. Cause found: all 33 failing mock scripts failed at two elements (`add_backpack` 24, `remove_backpack` 9), a step order that looks for a button on a page already left (D-011) | `evaluation/results/RESULTS.md`, L-006, L-013 |
| Healing, classification, generation results | See the tables; first classifier score 66.0% (50 failures) stays the measured result; the later 88.0% is tuned on the same set; hold-out 75.4% (first rules) and 80.7% (revised rules) | `evaluation/results/RESULTS.md`, ADR-043 |
| O7 authoring effort (target: at most 50% of manual time for the same 10 requirements) | **Not yet measured.** The author's stopwatch measurement is still to do (`evaluation/AUTHORING_TIME_PROTOCOL.md`); until a result is entered here, write "not measured" and do not claim time saved | `evaluation/authoring_time.csv` |
| O8 security controls (target: all controls labelled, at least 6 implemented with evidence) | 7 controls labelled Implemented with test or code evidence: input validation and masking, schema validation of model output, human approval gates, audit log, API key from the environment, parameterised SQL, static check of generated scripts | `docs/architecture/07_SECURITY_ETHICS_CONTROLS.md` section 5 |
| Research frame success criteria | (a) O1 to O8 measured and reported, met or not; (b) every component runs end to end on at least two public demo applications: **only one (the local demo shop) so far**, say so; (c) results, limits and threats reported honestly | private research frame |
| Live model cost | about USD 0.07 for all live runs (sum of the per-run costs in the log; approximate) | `PROGRESS_LOG.md` rows U6-1 and U6-8c |
| Container image | built and run by CI only, not on the author's machine | ADR-044, L-007 |

Cautions that must appear wherever the numbers are used: results use a demo web shop and mostly the mock provider; the live evaluation is small (one run each, no confidence interval); the author wrote the tests and judged the acceptance results; the demonstration's pass-rate rise with healing rests on one unreviewed repair.

## 4. Figures and tables available

| Item | File | Use in |
|---|---|---|
| Healing by mutation kind chart | `evaluation/results/charts/healing_by_kind.png` | Ch 4 |
| Classification chart | `evaluation/results/charts/classification.png` | Ch 4 |
| Generation chart | `evaluation/results/charts/generation.png` | Ch 4 |
| Run report and Dashboard screenshots | `evidence/unit06/` (E11, E11b) | Ch 4, appendix |
| Test counts per level, timing, repeatability tables | `TEST_SUMMARY_REPORT.md` | Ch 4, Doc 1 Part A |
| Acceptance matrix (39 rows) | `ACCEPTANCE_MATRIX.md` | Appendix B |
| Defect log table | `DEFECT_LOG.md` | Ch 4, Doc 1 Part A |
| Architecture and sequence diagrams | `docs/architecture/diagrams/` | Ch 3 |
| Maintenance schedule and risk tables | `MAINTENANCE_PLAN.md` | Ch 5, Doc 1 Part B |

Number every figure and table in the final order; the list of figures and the list of tables are built from this table once the chapters are final.

## 5. Evidence to chapter map

| Evidence | Meaning | Chapter |
|---|---|---|
| E04 to E09 | Unit 5 core logic, unit tests, CI, code excerpts | Ch 3, Ch 4, appendix A |
| E10, E11, E13 | Failure Analyzer, report and Dashboard, metric data | Ch 4 |
| E12, E14 | Inter-module code excerpts; qualitative review (R1 self-review) | Ch 4, Ch 5 |
| E15, E17c | Deployment files; release candidate tag | Ch 3 |
| E16, E16a | Test summary; maintenance automation | Ch 4, Ch 5, Doc 1 |
| E18 | Gantt, achieved against planned | Ch 3 or appendix D |

The register is `evidence/EVIDENCE_REGISTER.md`; check every screenshot for personal data before it enters a document.

## 6. Appendices map

| Appendix | Content | Source |
|---|---|---|
| A | Key code (one short excerpt per component) | `src/aitaf/`, E12 |
| B | Test results: matrix, summary, defect log | `ACCEPTANCE_MATRIX.md`, `TEST_SUMMARY_REPORT.md`, `DEFECT_LOG.md` |
| C | Logs and evidence list | `evidence/EVIDENCE_REGISTER.md`, `evidence/unit06/logs/`, `evidence/unit07/` |
| D | Plans: Gantt, risk table, maintenance plan | section 7, `MAINTENANCE_PLAN.md` |
| E | Glossary and abbreviations | `GLOSSARY.md` |

## 7. Gantt: achieved against planned (evidence E18)

The repository history gives the achieved dates below. The planned dates and hours come from the author's roadmap in the private workspace and the Unit 2 Gantt chart; the author fills the "planned" column and the achieved hours, because the repository does not record them.

| Milestone | Achieved (date, evidence) | Planned (author to fill) |
|---|---|---|
| Repository, `main` and `develop`, structure | 14 Nov 2026, E01 | |
| Core modules and persistence, tag `v0.1.0` | 14 Nov 2026 | |
| Core pipeline, tag `v0.5.0`, release workflow | 14 Nov 2026 | |
| Integrated system, evaluation, tag `v1.0.0-rc1` | 15 to 16 Nov 2026 | |
| Defect fixes, system and acceptance tests (U7-1 to U7-3) | 16 Nov 2026 | |
| Test-level runner, defect log, maintenance plan (U7-4 to U7-6) | 29 to 30 Nov 2026 | |
| Initial report and Unit 7 documents | to be done | |

Planned effort per unit (hours, from the roadmap): Unit 3 26, Unit 4 12, Unit 5 28, Unit 6 43, Unit 7 29, Unit 8 report 32, slides 15, discussion and portfolio 10. Record achieved hours only if the author kept them; do not estimate them afterwards. State in the text that the build time was compressed compared with the plan, if the author confirms that.

## 8. Instructor feedback

Enter the feedback from Units 3 to 6 in `knowledge/PROJECT_DECISIONS.md` (private) first, then map each item to a chapter and a sentence that answers it. The assembler cannot guess it.

## 9. Consistency checks before submission

- Component names exactly as in `GLOSSARY.md`; "Self-Healing Engine" hyphenated.
- Every number appears in section 3 or a cited table; no figure differs between chapters.
- Mock and live results are never mixed in one sentence without the label.
- Chapter 2 claims each map to a reading note; unsupported sentences are deleted.
- Word count of Part C inside 8,000 to 12,000; Document 1 inside 1,000 to 1,500.
- No client names, employer information, local paths or keys in text or screenshots.
