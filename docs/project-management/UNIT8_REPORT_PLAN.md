# Unit 8 final report plan: continuing the Unit 7 report with current data

*Written 7 Dec 2026. AI-assisted: the author reviews every stage before the next (ADR-009). Numbers come from `docs/report-kit/REPORT_ASSEMBLY_KIT.md` section 3 (the same facts sheet the slides and the video use), so the report, the deck and the video cannot disagree.*

## 1. Which file is which (the course file names are swapped)

| Course file (`01_UNIT_INSTRUCTIONS/`) | What it really contains |
|---|---|
| `Unit08_Final_Presentation.md` | **The final project report assignment and rubric** (this plan) |
| `Unit08_Final_Capstone_Project.md` | The presentation and video assignment and rubric (see `UNIT8_PRESENTATION_PLAN.md`) |
| `Unit08_Discussion_Portfolio.md` | The discussion post and the portfolio |
| `Unit07_Testing_Maintenance_Documentation.md` | Unit 7: Part A system testing, Part B maintenance plan, Part C initial report (the report continued here) |

## 2. What is required

| Item | Requirement |
|---|---|
| Document | One Word document in the Capstone Project Report Template: headings, page numbers, table of contents; double-spaced Times New Roman 12 pt; all code and output screenshots inside, clear and captioned |
| Preliminary sections | A: title page, abstract, acknowledgements. B: table of contents, list of tables and figures, abbreviations and symbols |
| Core chapters | 1 Introduction (background, objectives, scope); 2 Literature review; 3 System design and methodology (architecture diagram, algorithms, tools); 4 Results and evaluation (**key code snippets and output screenshots are mandatory**; testing outcomes and metrics); 5 Discussion (interpret results, limitations, **graphs and charts**); 6 Conclusion and future work |
| Additional | References (APA 7, clickable links); appendices (screenshots, logs, data samples) |
| Length | **13,000 to 15,000 words** excluding the reference list and the title (the submission text also says "minimum 10,000": plan for 14,000 so both readings hold) |
| Also | Make the changes the instructor suggested in week 7; cite facts that are not common knowledge; use the information-literacy criteria |

## 3. Rubric map (what earns the points)

| Rubric row | Points | Where it is earned |
|---|---|---|
| Q1.A Front matter (title page, abstract, acknowledgements) | 5 | Stage 4; abstract written last from the facts sheet |
| Q1.B Navigation (contents, lists of figures and tables, abbreviations) | 5 | Stage 4; built from the final figure and table list and `GLOSSARY.md` |
| Q2.A Foundation and design (Chapters 1 to 3) | 20 | Stage 2; the planning content, objectives O1 to O8, literature, architecture, the page-flow design |
| Q2.B Results, analysis and conclusion (Chapters 4 to 6) | 20 | Stage 3; test levels, evaluation, defect story, code and output pictures, charts, objectives met and not met, future work |
| Q3 Appendices and references | 10 | Stage 4; Appendices A to E, APA 7 list |
| Use information effectively | 10 | Chapter 2 and in-text support for every claim of fact; source variety (course readings, scholarly records, project documents) |
| Sources and evidence | 10 | Only Verified records; claims no stronger than the record; every result traced to a file in the repository |
| Effective communication | 10 | Plain, error-free English; glossary terms; one idea per paragraph; read aloud once |
| Word count and formatting | 10 | 13,000 to 15,000 words counted in Word without title and references; double-spaced Times New Roman 12 pt |

## 4. How this continues Unit 7

Start from the Unit 7 manuscript (workspace `final-report/`: `CHAPTER1_INTRODUCTION.md` to `CHAPTER6_CONCLUSION.md`, about 12,000 words, with `PART_C_OUTLINE.md`, `TASK_C_TOOL_CONSISTENCY.md` and `figures/`), keep its official numbering (1.1 onwards, no alternative structure), keep every paragraph that is still true, and change only what the new data requires. Bring in the Unit 7 Part A and Part B material (system testing, test documentation, maintenance plan, risks) where the chapters need it: it belongs in Chapter 4 (testing) and Chapter 5 (maintenance and risks). Keep a change log, `final-report/UNIT8_CHANGELOG.md`, with one line per change (section, old text or value, new value, source).

### Stale values to replace (found in the manuscript on 7 Dec 2026; hits per chapter in brackets)

| Old (Unit 7, 29 to 30 Nov) | Now (facts sheet) | Chapters |
|---|---|---|
| 1,466 tests (unit 1,409) | 1,509 tests (unit 1,452), all passed, run of 7 Dec; say the Unit 7 run had 1,466 only if you describe the Unit 7 state | 1, 4, 6 |
| 1,381 tests at the release candidate | keep only if the sentence says "at `v1.0.0-rc1`" | 4 |
| Executability 38.9% mock and 33.3% live, "not met" | Published: 38.9% (21 of 54) and 33.3% (8 of 24), not met. **After the Unit 8 page-flow fix, on the same cases (development set, not independent): 83.3% (45 of 54) mock, 55.2% (16 of 29 accepted, from 60 cases) live.** The 80% target is met only by the mock. Cause: one wrong page order behind all 33 mock failures (D-011); live plans were also rejected for form errors (D-012) | 1, 4, 5, 6 |
| Report p95 2.48 s, dashboard p95 3.47 s | 2.12 s and 2.92 s in the 7 Dec rerun (29 Nov: 2.48 s and 3.47 s; 1 Dec: 3.52 s and 4.26 s); both under 5 s; figures vary with machine load | 4, 5, 6 |
| Speed-up 2.08x | 1.78x on 1 Dec (2.08x on 29 Nov); target 2.5x, not met either time | 1, 4, 5, 6 |
| 9 or 10 defects, 11 or 12 limitations | 12 defects (5 high, 5 medium, 2 low), 13 limitations | 4, 5 |
| Golden run 21 passed, 33 failed | 45 passed, 9 failed (changed because the generated scripts changed) | 4 |
| Objectives "O1 to O6" | O1 to O8: O7 authoring time (author's measurement or "not measured"), O8 security controls (7 implemented with evidence) | 1, 4, 6 |
| `v1.0.0-rc1` and `rc2` as the latest | rc1 (Unit 6), rc2 (Unit 7), later fixes on `develop`; mention `v1.0.0` only if it has been tagged | 1, 3, 4, 5 |
| Success criterion "two public demo applications" | One application (the local demo shop) so far: say so as a limit | 1, 5, 6 |

## 5. Word budget (target 14,300; the range is 13,000 to 15,000)

| Section | Words | What is new compared with Unit 7 |
|---|---|---|
| Abstract | 300 | written last, with the post-fix figures and the limits |
| Ch 1 Introduction | 1,800 | objectives O1 to O8, feasibility (technical, operational, economic, schedule) as outcomes, scope and limits as built |
| Ch 2 Literature review | 1,500 | the author decided (7 Dec) that Chapter 2 stays shorter and uses the currently verified records only, each for what its record says; a comparison table, the research gap "in the sources reviewed" and the thin literature on requirements-to-test generation and failure triage stated as a limit; no padding; the words move to Chapters 3 to 5 |
| Ch 3 System design and methodology | 3,200 | the page-flow design (catalogue, `goes_to`, prompt `sg-v3`, step-order check, tolerant reader) with a code excerpt; algorithms: healing ladder, intent guard, classifier rules; controls labelled Implemented, Designed-only, Inherited or Out of scope; planned against actual tools (`TASK_C_TOOL_CONSISTENCY.md`); schedule, resources and cost |
| Ch 4 Results and evaluation | 4,300 | implementation overview with the demo stage by stage (output pictures); evaluation of healing, classification, generation; **the executability investigation and fix**; Unit 7 test levels, system scenarios S1 to S10, acceptance matrix (34 met, 5 partly met), regression golden run, repeatability, performance, defect log; **key code snippets with output** |
| Ch 5 Discussion | 2,200 | interpretation; comparison with Chapter 2 (cited numbers only); limitations and threats to validity (one tester, one application, mostly the mock provider, development-set versus independent results); maintenance plan and risks (probability, impact, response); the two targets not met; what the page-flow fix does and does not show; graphs and charts |
| Ch 6 Conclusion and future work | 1,000 | contributions; objectives met and not met (table); what I learned; future enhancements |
| **Total** | **14,300** | |

Count with Word: body text from the Abstract to the end of Chapter 6, without the title page, the reference list and the appendices. If Chapter 2 comes out shorter, add real material to Chapters 4 and 5, never filler.

## 6. Figures, tables and code (Chapter 4 must show code and output; Chapter 5 must show graphs)

| Where | Picture or table | File |
|---|---|---|
| 3.1 | Architecture diagram | `docs/architecture/diagrams/data_flow_overview.png` |
| 3.1 | Component layers | `docs/architecture/diagrams/component_layers.png` |
| 3.3 | Healing ladder | `docs/architecture/diagrams/healing_ladder.png` |
| 3.3 | Step-order check (code) | `evidence/unit08/deck/code_page_flow_check.png` |
| 3.3 | Intent guard (code) | `evidence/unit08/deck/code_intent_guard.png` |
| 3.2 | Gantt, achieved against planned | `final-report/figures/gantt_paper.png` (the author fills the planned column) |
| 4.1 | The application under test | `evidence/unit08/deck/shop_flow.png` |
| 4.1 | Requirements, analyze, generate and the human gate | `requirements_file.png`, `out_analyze.png`, `out_generate_review.png` |
| 4.2 | A generated script and its locators (code) | `script_and_locators.png` |
| 4.2 | Execution and healing output | `out_execute_before.png`, `out_healing_commands.png`, `out_approve_heal.png` |
| 4.2 | Failure analysis, report, dashboard | `out_diagnose.png`, `report_failure_analysis.png`, `report_after_top.png`, `dashboard_top.png` |
| 4.2 | Before and after the page-flow fix (code and output) | `script_before_after.png`, `out_execute_after.png` |
| 4.2 | Security control: hostile input rejected | `out_injection_rejected.png` |
| 4.2 | Database | `db_tables.png` |
| 4.3 | Test summary (recapture, see section 7) | `evidence/unit08/screenshots/E20_test_summary.png` |
| 5.1 | Healing by kind, classification, generation (with sg-v3 bars) | `evaluation/results/charts/healing_by_kind.png`, `classification.png`, `generation.png` |
| 5.3 | Risk table, maintenance schedule | tables from `docs/maintenance/MAINTENANCE_PLAN.md` |
| Appendix B | Acceptance matrix, test summary, defect log | `ACCEPTANCE_MATRIX.md`, `TEST_SUMMARY_REPORT.md`, `DEFECT_LOG.md` |

All pictures under `evidence/unit08/deck/` were made from real runs by `scripts/make_deck_assets.py` (terminal and code pictures are renderings of real output and real files; the report, dashboard and shop pictures are real screenshots). Say so in the first caption or in Appendix C. Every figure has a number, a caption, a source and a sentence in the text that refers to it.

## 7. Gather before you run the prompt (readiness checklist)

1. **Final numbers frozen.** If you change any code, rerun `python scripts/run_test_levels.py`, update the facts sheet, then run the prompt. Otherwise the 7 Dec figures stand.
2. **O7 result** in `evaluation/authoring_time.csv` (stopwatch, `evaluation/AUTHORING_TIME_PROTOCOL.md`), or decide "not measured".
3. **Instructor feedback** from Units 3 to 7 entered in `knowledge/PROJECT_DECISIONS.md` (Units 3 and 4 not received yet: they stay as "[FEEDBACK TO ENTER]").
4. **Chapter 2 sources**: your reading notes for the sources you cite, saved as `reading-notes/CHAPTER2_READING_NOTES.md` (one note per source, template in `final-report/CHAPTER2_SOURCE_MAP.md` section 6). **On 7 Dec 2026 no Chapter 2 reading notes existed: `reading-notes/` held only the Unit 2 planning notes.** Confirm that every cited record is one you have read (ADR-009). See section 7a for the sources that matter most.
5. **Video and deck final**: the report mentions the demonstration video; its numbers must match.
6. **Screenshots to take or retake** (GitHub pages, public, signed out, private window, bookmarks hidden; save in `evidence/unit08/screenshots/`, register as E20 and following):
   - `E20_test_summary.png`: `docs/project-management/TEST_SUMMARY_REPORT.md` on GitHub after the last push (the Unit 7 screenshot shows the 29 Nov figures).
   - `E21_defect_log.png`: `DEFECT_LOG.md` (the Unit 7 screenshot shows 9 defects).
   - `E22_ci_green.png` and `E23_integration_green.png`: the Actions pages for the latest commit.
   - `E24_release_page.png`: the Releases page, with `v1.0.0` if you have tagged it, otherwise `v1.0.0-rc2`.
   - `E25_repo_main.png`: the repository front page on `main` after the merge (only if you merge before submitting).
7. **Decisions**: whether to merge `develop` into `main` and tag `v1.0.0` before submission (the report then cites the tag).
8. **Authoring inputs for the Gantt**: the planned dates from the Unit 2 chart.

### 7a. Chapter 2 sources: what is read and what is not (status of the register on 7 Dec 2026)

A record marked "Verified: record checked" means the publisher or library record exists and the details are right; it does **not** mean the paper was read. Chapter 2 may cite such a record only for what its record or abstract says. Records marked "TO EXTRACT" have no extracted findings yet. Cowork must not write findings for them.

| Register entry | Source | What a reading note would let Chapter 2 and 5 say | Priority |
|---|---|---|---|
| REF-109 (R9) | Leotta et al. (2015), multi-locators | why a single locator is fragile and what several fallbacks buy (matches the primary-plus-fallbacks design) | high |
| REF-110 (R10) | Hammoudi et al. (2016), why record and replay tests break | the causes of broken web tests, to compare with the 33 failures of the mock run | high |
| REF-111 (R11) | Stocco et al. (2018), visual web test repair | an alternative to DOM-similarity healing, for the comparison table | high |
| REF-113 (R16) | Luo et al. (2014), flaky tests | the causes of flaky tests, for the failure categories | medium |
| REF-107 (R7) | Garousi and Mantyla (2016), when and what to automate | the benefits and limits of automation, for the objectives and the O7 discussion | medium |
| REF-108 (R8) | Rafi et al. (2012), benefits and limitations of automated testing | the same, from practitioners | medium |
| REF-105 (R5) | Durelli et al. (2019), machine learning in software testing | context for AI in testing | low |
| REF-116 (R19) | Hevner et al. (2004), design science | the method justification in Chapter 3 | low |
| REF-201 to REF-211 | standards and tool documentation (NIST, OWASP, GDPR text, ISO, Playwright, Selenium, pytest, OpenAI, ACM) | cite only for what the page itself says, after you open it; no legal or compliance conclusion | as needed |

Already citeable at record level (Verified): REF-101, REF-102, REF-103, REF-104, REF-106, REF-112, and the course readings (for example REF-013, REF-017, REF-026, REF-027). Two optional extra sources for requirements-to-test generation and failure triage were dropped (ADR-051); the thin literature on those two topics is stated as a limit.

If you read only three sources, read R9, R10 and R11: they carry the self-healing comparison, which is the part of Chapter 2 and 5 that the project's results speak to most directly.

## 7b. What else earns the maximum on the rubric

| Rubric row | What to do, besides running the prompt |
|---|---|
| Q1.A Front matter | Write the acknowledgements yourself (two or three sentences: instructor, peers if any, family or colleagues you choose); give the title page the title, your name, the programme, the course and the date |
| Q1.B Navigation | Ask Cowork for Word's own Heading 1 to 3 styles, a table of contents field, Caption-style figure and table captions and the two list fields, then update all fields before saving, so page numbers are right |
| Q2.A and Q2.B | Enter the instructor feedback you have (Units 5, 6 and 7 once marked; Units 3 and 4 not received) so Stage 2 can answer it with a sentence per item; the assignment asks you to make the changes the instructor suggested in week 7, so if you can, submit Units 6 and 7 first and wait for that feedback; if none arrives, say in the report which units had no feedback |
| Q2.B | Do the O7 stopwatch measurement (about 90 minutes): it turns "O7 not measured" into a result and supports the economic-feasibility discussion; the report is stronger with all eight objectives measured, met or not |
| Q3 | Keep Appendices A to E short and useful; every appendix referred to in the text |
| Use information effectively, Sources and evidence | Across the report cite at least a dozen different credible sources (course readings, the scholarly records, standards and tool documentation you opened) and trace every result to a file in the repository |
| Effective communication | After Cowork, run Word's spelling and grammar check and read the report aloud once; keep sentences short; use the glossary terms only |
| Word count and formatting | Count in Word without title page, references and appendices; body text double-spaced Times New Roman 12 pt (tables, code pictures and captions may be single-spaced; ask the instructor if unsure); 13,000 or more words, aim for 14,000 |
| Optional, strongest improvement of the evidence | A second public demo application (for example saucedemo.com, after you check its terms of use) would turn the "one application" limit into evidence and meet your own success criterion (b); about a day of work and a few cents of live model cost; skip it if the deadline is close |

## 8. Consistency with the deck and the video

| Slide | Report section |
|---|---|
| 2 problem and purpose | 1.1, 1.2 |
| 3 objectives and scope | 1.3, 1.4 |
| 4, 5 architecture, components | 3.1, 3.2 |
| 6, 7 requirements, scripts | 4.1, 4.2 |
| 8, 9 execution, healing | 3.3, 4.2 |
| 10 failures, report, dashboard | 4.2 |
| 11, 12 results | 4.3, 5.1 |
| 13 objectives, testing, limits | 4.3, 5.3, 6 |
| 14 summary, learned, next | 6 |

Rules: the same facts sheet, the same terms (`GLOSSARY.md`), the same labels (mock, live, published, after the fix, development set, independent). A figure that appears in the video appears in the report with the same value.

## 9. Prompt for Cowork: the final report, in four stages

```text
Written for: Cowork, preparing the final Capstone Project Report (Unit 8) for the MSIT Capstone. This continues the Unit 7 Part C report with current data. The author reviews every stage before you start the next one (ADR-009). The report will be submitted together with a presentation video, so every figure and name must match the facts sheet that the video also uses.

Important: in the course folder the file names are swapped. The REPORT assignment and rubric are in 01_UNIT_INSTRUCTIONS/Unit08_Final_Presentation.md. The presentation assignment is in Unit08_Final_Capstone_Project.md. The Unit 7 assignment (Parts A, B and C) is in Unit07_Testing_Maintenance_Documentation.md.

Read first: docs/project-management/UNIT8_REPORT_PLAN.md (the whole file: requirements, rubric map, stale-value table, word budget, figure plan, readiness checklist, consistency rules); docs/report-kit/REPORT_ASSEMBLY_KIT.md (section 3, the facts sheet, is the only source of numbers; sections 5 and 6, evidence and appendices) and docs/report-kit/GLOSSARY.md; docs/project-management/UNIT8_PRESENTATION_PLAN.md and UNIT8_VIDEO_SCRIPT.md (the report must say the same as the video); final-report/ in the workspace (the Unit 7 manuscript: CHAPTER1 to CHAPTER6, PART_C_OUTLINE.md, TASK_C_TOOL_CONSISTENCY.md, figures/); the Unit 7 Part A and Part B documents (in Submissions, if present); docs/project-management/DEFECT_LOG.md, ACCEPTANCE_MATRIX.md, TEST_SUMMARY_REPORT.md; docs/maintenance/MAINTENANCE_PLAN.md; evaluation/results/RESULTS.md; everything in reading-notes/ (the Unit 2 planning notes and the Chapter 2 reading notes, reading-notes/CHAPTER2_READING_NOTES.md, if present) and final-report/CHAPTER2_SOURCE_MAP.md; reference-library/MASTER_REFERENCES.md; the Capstone Project Report Template in templates/.

Work in four stages. After each stage stop, list what you did and every open question, and wait for my reply.
Stage 1 (no chapter text): back up final-report/ to final-report/_backup_unit8_pre/. Then deliver (a) an audit of every stale figure and statement in the manuscript against the stale-value table in the plan and the facts sheet, with the file and section of each; (b) the outline with the word budget (target 14,300, range 13,000 to 15,000; Chapter 2 about 1,500 words); (c) the list of placeholders and missing inputs from the readiness checklist.
Stage 2: Chapters 1, 2 and 3, edited in place from the Unit 7 text. Chapter 1: objectives O1 to O8, feasibility as outcomes, scope and limits as built. Chapter 2: about 1,500 words, using only the currently Verified records (the author decided it stays shorter); no claim stronger than the record; mark gaps "[SOURCE NEEDED: topic]"; a record marked 'Verified: record checked' may be cited only for what its record says, and a finding from a full text needs a reading note; do not use records marked TO EXTRACT beyond their extracted fields (none), and never write a finding for a paper that has no reading note; state the thin literature on requirements-to-test generation and failure triage as a limit; do not pad. Chapter 3: add the page-flow design (page catalogue, goes_to, prompt sg-v3, the step-order check, the tolerant reader) with the code excerpt pictures, the healing ladder and intent guard, controls labelled Implemented, Designed-only, Inherited or Out of scope, planned against actual tools, schedule, resources and cost.
Stage 3: Chapters 4, 5 and 6, edited in place. Chapter 4 must contain key code snippets with their outputs and output screenshots (the figure plan in section 6 of the report plan), the demo stage by stage, the Unit 7 test levels, scenarios, acceptance matrix, regression, repeatability, performance, the defect log, and the executability investigation and fix with both the published and the after-fix figures, labelled as development-set results. Chapter 5 must contain graphs and charts, interpretation, limitations and threats to validity, the maintenance plan and risks, and the two targets not met. Chapter 6: contributions, objectives met and not met (table), what I learned, future enhancements.
Stage 4: front matter (title page with placeholders, abstract written last, acknowledgements placeholder), table of contents, list of tables and figures, abbreviations from the glossary, references (APA 7, clickable links, only sources cited in the text), Appendices A to E (code excerpts, test results, logs and evidence list including how the pictures were made, plans including the Gantt and risk table, glossary). Then assemble one Word document in the template: Word's own Heading 1 to 3 styles, Caption-style figure and table captions, a table of contents field and fields for the lists of figures and tables, all updated before saving; page numbers; double-spaced Times New Roman 12 pt body text; every figure numbered and captioned and referred to in the text. Count the words (Abstract to the end of Chapter 6, without title page, references and appendices) and report the count per chapter.

Rules:
- Use the exact figures in the facts sheet; do not add, round or invent numbers. Label mock and live, published and after the fix, development set and independent. Say "not met" for parallel speed-up; for executability say the 80% target is met only by the mock on the development set (83.3% mock, 55.2% live after the fix; published 38.9% and 33.3%).
- O7 (authoring time): use the value in evaluation/authoring_time.csv if it has numbers; otherwise write "not measured" and make no claim about time saved.
- Instructor feedback: use the entries in the feedback log; write "[FEEDBACK TO ENTER]" where none exists; never invent feedback.
- Never invent or guess a reference, quotation or finding. Keep first person singular and an academic tone. No client names, employer information, local paths, user names or keys. No legal, privacy or compliance conclusions.
- Keep Unit 7 text that is still true; record every change in final-report/UNIT8_CHANGELOG.md (section, old text or value, new value, source).

Deliver at the end: the Word document, the change log, the word count per chapter, a rubric self-check (every row of the report rubric, the section that earns it, covered, partly covered or gap, with a reason), the list of figures with their files, every placeholder left, and every statement you could not support from the sources.
```

## 10. After the report exists

1. Read it once from start to end: the story must be the same as the video.
2. Check every number against the facts sheet; check the word count in Word.
3. Check that each Chapter 2 sentence is supported by a record you have read.
4. Check every picture for personal data and local paths.
5. Resolve or remove every placeholder.
6. Save as the submission file; keep the Markdown manuscript as the source.
