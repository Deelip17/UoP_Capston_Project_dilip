# Unit 8 presentation plan: slides, pictures, script, demo and recording

*Written 2 Dec 2026, revised 7 Dec 2026 (15 slides in total, every pipeline step explained with a real picture, code or output, citations on the slides, rubric self-check; video script in `UNIT8_VIDEO_SCRIPT.md`). AI-assisted: the author reviews every sentence, rehearses it and changes it into their own words before recording (ADR-009). Figures come from `docs/report-kit/REPORT_ASSEMBLY_KIT.md` section 3 and the files named beside them; do not use a number that is not there.*

## 1. What is required (from the Unit 8 instructions)

| Item | Requirement |
|---|---|
| Slides | PowerPoint saved as **PDF**, file name `PresentationSlides_[FirstName]_[LastName]`. The rubric row "Time and slide management" says the presentation "does not exceed 15 slides, including the required Title, Overview (Abstract), Body, Summary (Conclusion) and References slides". **This plan uses exactly 15 in total.** |
| Video | Pre-recorded, **10 to 15 minutes**, you presenting, MP4. Part A (slides) first, then Part B (live demo) in the same video. The link goes in a Word document named `VideoPresentationLink_[FirstName]_[LastName]`. Make the link viewable by anyone with it. This plan runs about **14 minutes 5 seconds**. |
| Mandatory | A system architecture diagram (slide 4). |
| Part A content | Introduction and problem; objectives and scope; architecture and components with screenshots, feature breakdowns and module design; technologies and methods; results with charts, tables, **code snippets with outputs**; conclusion and future enhancements. |
| Part B content | Setup explanation; demo of key features (a workflow, results, user interface, **backend processes such as database read and write and algorithm execution**); closing summary with strengths, optimizations, a recap and a comment on stability, performance and real-world applicability. |

**Which file holds which rubric.** The course folder names are swapped: the **presentation** assignment and rubric (A.1 to B.3, delivery, sources, organisation, time) are in `01_UNIT_INSTRUCTIONS/Unit08_Final_Capstone_Project.md`; the **report** assignment and rubric (front matter, chapters, appendices, 13,000 to 15,000 words) are in `01_UNIT_INSTRUCTIONS/Unit08_Final_Presentation.md`. This plan follows the presentation rubric. **The video must match the report:** every figure, name and result in the slides and the script comes from `docs/report-kit/REPORT_ASSEMBLY_KIT.md` section 3, the same facts sheet the report uses, so the two cannot disagree.

## 2. Rubric map (what earns the points)

| Rubric row | Points | Where it is earned |
|---|---|---|
| A.1 Introduction and problem statement | 5 | Slide 2 |
| A.2 Objectives and scope | 5 | Slide 3 |
| A.3 System architecture and components | 10 | Slide 4 (architecture diagram), 5 (component diagram, technologies), 6 to 10 (each step of the pipeline with a picture) |
| A.4 Results and findings (visuals, code snippets, graphs, tables) | 5 | Slides 7, 9, 12 (code snippets with outputs), 11 and 12 (graphs), 13 (tables) |
| A.5 Conclusion and future work (summary of accomplishments, what I learned, future enhancements) | 10 | Slides 13 (results and limits) and 14 (summary, what I learned, future enhancements) |
| B.1 Setup explanation (environment and tools) | 5 | Demo step D1 |
| B.2 Code demo of key features | 15 | Demo steps D2 to D8: the workflow, results, the web report and dashboard, **interacting with the user interface** (a script driving the browser, D4b), database and algorithm execution (backend) |
| B.3 Closing summary and highlights (**innovation, optimizations, real-world value**) | 5 | Demo step D9 and slide 14 |
| Presentation delivery | 10 | Section 6 |
| Sources and evidence | 10 | In-text citations on slides 2, 5, 6 and 13, the reference list on slide 15 (APA 7, only Verified records), every picture captioned with its source file or command |
| Content organisation | 10 | One story: problem, design, each step, evidence, honest limits, summary, demo |
| Time and slide management | 10 | Section 3: 14 minutes 5 seconds; 15 slides in total |

## 3. Time budget (target 14 to 14.5 minutes; the limit is 15)

| Block | Time |
|---|---|
| Slides 1 to 15 (about 24 s each; slides 6 to 10 are short because the demo shows those steps) | 6 min 0 s |
| Demo steps D1 to D13 (see `UNIT8_VIDEO_SCRIPT.md`) | 8 min 5 s |
| **Total** | **14 min 5 s** |

The spoken words for each slide are in `UNIT8_VIDEO_SCRIPT.md` (Part A); where the longer text under a slide below differs, use the video script, which is cut to fit these times.

Why not 15 slides plus a 10-minute demo: that is about 18 minutes, over the 15-minute limit. Rule of thumb: about 2 spoken words per second. Time every slide in rehearsal; if the total passes 14 minutes 30 seconds, shorten slide 13 and demo step D12 first.

## 4. The pictures: where they are and what each one shows

All pictures below are in `evidence/unit08/deck/` unless a path is given. They were made by `scripts/make_deck_assets.py` from **real runs** of the demo (mock provider, local shop): terminal pictures show the output of the command at their top, code pictures are real files, the report and dashboard pictures are screenshots of the generated pages. Re-run `python scripts/make_deck_assets.py --clean` to refresh them (it replaces the folder `reports/demo`).

| Step of the pipeline | Picture (output / screenshot) | Code or script |
|---|---|---|
| Application under test | `shop_flow.png` (login, products, cart, checkout, confirmation) | n/a |
| Requirements (input) | `requirements_file.png` | the file itself |
| analyze | `out_analyze.png` (ids, risk, the vague requirement flagged) | n/a |
| generate and human gate | `out_generate_review.png` (cases Pending, one approved) | n/a |
| script generation | `script_and_locators.png` (a generated script and its locators) | the script and the locator file |
| execute with healing | `out_execute_before.png`, `out_execute_after.png` | n/a |
| self-healing | `docs/architecture/diagrams/healing_ladder.png`, `out_healing_commands.png` (a repair and a refusal), `out_approve_heal.png` | `code_intent_guard.png` (the intent guard) |
| the defect and its fix | `script_before_after.png` (the same test before and after) | `code_page_flow_check.png` (the step-order check) |
| diagnose | `out_diagnose.png` | n/a |
| report | `report_failure_analysis.png`, `report_before_top.png`, `report_after_top.png` | n/a |
| dashboard | `dashboard_top.png` and `dashboard.png` (whole page) | n/a |
| database | `db_tables.png` | `demo_db_summary.py` |
| security controls | `out_injection_rejected.png` (a hostile requirement is rejected) | n/a |
| testing evidence | `test_summary_excerpt.png` | n/a |
| results charts | `evaluation/results/charts/healing_by_kind.png`, `classification.png`, `generation.png` | n/a |
| architecture | `docs/architecture/diagrams/data_flow_overview.png`, `component_layers.png` | n/a |
| tool code excerpts (existing) | `evidence/unit06/screenshots/E12_engine_heal.png` and the other E12 files | the tool's source |

Every step has a picture of its output and, where a step produces code, the code. Spare pictures (not on a slide, for the report and the demo): `db_tables.png`, `out_execute_after.png`, `report_before_top.png`, `report_after_top.png`, `dashboard.png`, `code_page_flow_check.png`, `out_injection_rejected.png`, `test_summary_excerpt.png`.

## 5. Slides (15), with on-slide text, pictures and speaker script

Style: one idea per slide, at most five short bullets (a numbered list of steps counts as bullets), 24 pt or larger for text, the same colours throughout, every picture captioned with its source (file name or command), no personal data in any image. Terminal and code pictures are wide: give each at least a third of the slide width and do not crop them.

### Slide 1: Title (5 s)
**On slide:** AI-Powered Test Automation Framework for Enterprise Software QA; MSIT Capstone Project; [Your full name]; [Month year].
**Say:** "Hello. This is my capstone project, an AI-powered test automation framework."

### Slide 2: Problem, purpose and overview (25 s) [A.1]
**On slide:** Problem: writing test cases and scripts by hand is slow; scripts break when pages change; finding out why tests failed takes hours; AI output cannot be trusted blindly. Purpose: show that AI can speed this up while a person stays in control and every claim is measured. Who is affected: QA engineers, test leads, developers, delivery managers. What I built: requirements in; approved test cases, scripts, results, failure explanations, report and dashboard out. Source line: (Trudova et al., 2020; Wang et al., 2024).
**Say:** "Teams spend a lot of time on test automation: reading requirements, writing test cases and scripts, repairing scripts when a page changes, and working out why tests failed. Language models can help with every step, but their output can be wrong. My project, AITAF, asks one question: can AI speed this up while a person stays in control and every claim is measured? It takes written requirements and produces approved test cases, Playwright scripts, results, failure explanations, a report and a dashboard."

### Slide 3: Objectives and scope (25 s) [A.2]
**On slide:** table of objectives: O1 requirement coverage at least 90%. O2 script executability at least 80%. O3 healing at least 70% success, at most 5% false heals. O4 failure classification at least 75%. O5 non-LLM latency under 5 s. O6 coverage at least 80% and CI green. O7 authoring time at most 50% of manual. O8 security controls labelled, at least 6 implemented with evidence. Scope: web UI tests, Playwright, a local practice shop (picture `shop_flow.png`: login, products, cart, checkout, confirmation), mock and one small live model. Out of scope: client systems and data, production use, Selenium in a real browser.
**Say:** "I set eight measurable objectives before building: coverage, executability, healing, classification, speed, quality, authoring effort and security controls. The scope is a prototype. The application under test is this small practice shop on my computer, with five pages from login to order confirmation. It is not tested on client systems and it is not a production tool."

### Slide 4: System architecture (35 s) [A.3, mandatory]
**Picture:** `docs/architecture/diagrams/data_flow_overview.png` (large; one-line title and a caption only).
**Say:** "This is the architecture. Requirement text enters the Requirement Analyzer. Before anything reaches the model it passes the masking and validation layer and the single LLM gateway, which can fall back to a built-in mock. The Test Case Generator and the Script Generator write tests, with an approval gate between them. The Execution Engine runs them in a browser and works with the Self-Healing Engine. The Failure Analyzer, the Reporting Engine and the Dashboard follow. Everything is stored in one SQLite database with an audit log. The dashed boxes are trust boundaries."

### Slide 5: Components and technologies (15 s) [A.3]
**Picture:** `docs/architecture/diagrams/component_layers.png` (large). Caption: Python 3.12, Playwright and PyTest, OpenAI API (gpt-4o-mini) plus a deterministic mock provider, SQLite, Pandas and Matplotlib, GitHub Actions CI, Docker (built in CI). Continuous integration practice: (Red Hat, 2025).
**Say:** "This is the component view. The command line and the pipeline sit on top, the eight components each do one job, and they depend only on the shared core: models, masking, the LLM gateway and the SQLite store. An automated check enforces that rule on every push. The stack is Python, Playwright, PyTest, SQLite and the OpenAI API, with a mock provider so runs are repeatable and free. The next five slides follow one requirement through the pipeline."

### Slide 6: Step 1, from requirements to approved test cases (20 s) [A.3, A.4]
**Pictures (three, left to right or stacked):** `requirements_file.png`, `out_analyze.png`, `out_generate_review.png`. Numbered captions: 1 requirements in plain text (one is vague on purpose); 2 analyze: ids, risk rating, quality flags, masking and injection screen; 3 generate: three cases per requirement, nothing runs until a person approves. Test case structure: (Rana, 2023).
**Say:** "Step one. The input is plain-English requirements; the last one, 'the checkout should be fast', is vague on purpose. The analyzer gives each requirement an id and a risk rating, checks its quality, and flags the vague one, which gets no test. The generator writes three cases for each accepted requirement: a normal case, an invalid-input case and a boundary case. They all start as Pending. A person approves or rejects each one, and every decision goes to an audit log."

### Slide 7: Step 2, from test cases to scripts (20 s) [A.3, A.4: code]
**Picture:** `script_and_locators.png`. Captions: the script uses names, not selectors; each element has a primary locator and fallbacks; the generator may only use elements it has seen on the real pages; every file is checked before it is saved.
**Say:** "Step two. The Script Generator turns each approved case into a Playwright script. On the left is a real generated script; it refers to elements by name. On the right are the locators: one primary and several fallbacks, by id, class, test hook and visible text. The generator is shown saved pictures of the shop's pages and may only use elements it has seen there; a plan with anything else is rejected. Every file is also checked statically, with no forbidden imports and only the allowed host, before it is saved."

### Slide 8: Step 3, running the scripts, with self-healing (20 s) [A.3, A.4]
**Pictures:** `out_execute_before.png` and `docs/architecture/diagrams/healing_ladder.png`. Captions: the password field of the shop was changed on purpose; first attempt fails; the healer proposes a new locator; the test is re-run (`attempts=2`, `healed=1`); 15 pass, 6 fail.
**Say:** "Step three. The Execution Engine runs the scripts in Chromium. I changed the password field of the shop on purpose, so every first attempt failed at login. The Self-Healing Engine was asked. It works as a ladder: is this a locator failure at all, try stored fallbacks, compare the page with the original element, optionally ask a model, then validate every candidate. It proposed a new locator and the engine re-ran the tests with a temporary patched copy. Fifteen passed. Six still failed, and I come back to those."

### Slide 9: Healing in detail: a repair, a refusal and the human gate (25 s) [A.3, A.4: code and output]
**Pictures:** `out_healing_commands.png` (the first command repairs a changed id with confidence 0.92; the second is refused), `code_intent_guard.png`, `out_approve_heal.png`. Captions: 1 repair proposed by DOM similarity; 2 refused: remove is the opposite of add (intent guard); 3 a person approves, the locator moves to version 2.
**Say:** "Here is the healer on its own. On the top, a changed id is repaired by similarity, with a confidence of 0.92. Below it, the healer is asked for an add button on the cart page. It finds a remove button with a similar id and rejects it, because remove is the opposite of add. That rule, the intent guard, is the code in the middle; I added it after the evaluation showed a wrong repair. The repair is only a proposal. On the right a person approves it, and the stored locator moves to version 2. Nothing is changed silently."

### Slide 10: Step 4, explaining failures, the report and the dashboard (20 s) [A.3, A.4]
**Pictures:** `out_diagnose.png`, `report_failure_analysis.png`, `dashboard_top.png`. Captions: each failure gets a category, a cause and a next step; the report shows every failure with a screenshot; the dashboard shows every stored run.
**Say:** "Step four. The Failure Analyzer reads the error, the log and the page at the moment of failure, and gives each failure a category, a cause, a next step and a cluster. Here all six share one cluster, so there is one problem to understand, and no model was called. The Reporting Engine turns the run into a web report, in the middle, with the failure analysis, the healing events and a link from every test back to its requirement. The dashboard reads every stored run and shows pass rate, coverage, executability, healing and cost, and says plainly when there are too few runs for a trend."

### Slide 11: Results: healing and failure classification (35 s) [A.4]
**Pictures:** `evaluation/results/charts/healing_by_kind.png`, `evaluation/results/charts/classification.png`. Captions with how it was measured: healing: 37 locators broken on purpose plus 10 absent-element controls; classification: 50 failures labelled by me before the tool judged them, then 57 new ones. Key figures: 32 of 37 repaired and all correct (86.5%); text rewordings 2 of 7 (safety rule); 0 wrong repairs in 47 trials after the intent guard; classification 66.0% on the first 50, 88.0% after tuning on the same 50 (not independent), 80.7% on 57 new failures.
**Say:** "Results. For healing I broke 37 locators on purpose, so I knew the right answer. The healer repaired 32 and every repair was correct; it repaired text rewordings only two times in seven, by design. For classification I labelled failures myself before the tool saw them: 66 percent with the first rules, 88 percent after I tuned them on the same failures, which I do not claim, and 80.7 percent on 57 new failures, the fair figure."

### Slide 12: Results: script generation, a defect found and fixed (40 s) [A.4: code and chart]
**Pictures:** `script_before_after.png` (the same test before and after) and `evaluation/results/charts/generation.png`. Captions: before, the script opens the cart and then looks for the add button, which is on the product page; after, it adds first and opens the cart last; executability = scripts that ran as designed over scripts generated; published 38.9% (mock) and 33.3% (live); after the fix on the same cases 83.3% (mock) and 55.2% (live), a development-set result, not independent; target 80%.
**Say:** "Script executability was my weakest result: 38.9 percent with the mock and 33.3 percent with a live model, against 80. I grouped the failures and found one cause. On the left, the script opens the cart and then looks for the add button, which is on the product page. On the right, the fix: the generator now knows where links lead and checks the steps page by page. Executability rose to 83.3 percent with the mock and 55.2 with a live model. Same cases, so development results; the target is met only by the mock."

### Slide 13: Objectives against results, testing evidence and limits (30 s) [A.4, A.5]
**On slide (two small tables and a limits line):** Objectives: O1 met (90.0%). O2 not met in the published evaluation; 83.3% mock and 55.2% live after the fix (development set). O3 met. O4 met on the independent set (80.7%). O5 met. O6 met (94% coverage, CI green). O7 [your measured ratio, or "not measured"]. O8 met: 7 security controls implemented with evidence. Testing (system testing as defined by Hrupa, 2024, and BrowserStack, 2025): all tests pass at four levels (unit, acceptance, integration, system); same run five times, identical outcomes; acceptance, me as the only acceptor: 34 of 39 requirements met, 5 partly met; parallel speed-up 1.78x against 2.5x, not met; 12 defects found and fixed. Limits: one tester who is also the author; a practice shop and mostly a mock AI; live results are one small run; where a form leads cannot be read from a page snapshot (limitation L-013). *(Use the counts in `TEST_SUMMARY_REPORT.md` and `UNIT6_HANDOFF.md` section 4; optional picture `test_summary_excerpt.png`.)*
**Say:** "Objectives: five of the first six were met, security controls were met, authoring time is [as measured, or not measured], and executability is met only by the mock after the fix. I tested at four levels, following the course readings on system testing. Every test passes, five runs gave identical results, and parallel speed-up missed its target. Twelve defects were found and fixed. The limits: I tested alone, on a practice shop, mostly with a mock AI."

### Slide 14: Summary: innovation, optimizations, real-world value, what I learned, what next (40 s) [A.5, B.3]
**On slide (three columns, then two short lines):**
- **Innovation:** AI output is masked, validated and approved by a person before it runs. Self-healing that proposes, checks with an intent guard that refuses opposite actions, and needs approval. Scripts may only use elements seen on real pages and must follow the page flow. An evaluation that keeps tuned and independent results apart.
- **Optimizations:** Page-flow check and format repairs: executability 38.9% to 83.3% (mock) and 33.3% to 55.2% (live) on the same cases. Failure analysis uses rules first and a model only when no rule fits (0 model calls in the demo). Two tests with the same broken locator cost one healing request. Cache and mock provider: repeatable and almost free.
- **Real-world value:** From 8 requirements to 21 tested scripts and a report in under two minutes on a laptop; time saved against manual work [as measured, or not measured]. Every test traces to its requirement; every decision is in an audit log. A safe path to a pilot: public demo applications, no client data, a person approves.
- **What I learned:** measure first, then fix: one cause explained all 33 failures of the mock run; a small model's output needs checks and repair; keep a person in the loop.
- **Future enhancements:** learn where forms lead (L-013); test a second application; independent testers; a coverage tile on the dashboard; Selenium in a real browser.
**Say:** "To sum up. Innovation: the AI drafts and a person decides; output is masked, validated and approved, and the healer refuses opposite repairs. Optimization: I found one cause behind most failed scripts and fixed it, which more than doubled executability with the mock; rules run before models; runs are repeatable and almost free. Value: every test traces to its requirement and every decision is logged. I learned to measure first and fix second, and that small-model output needs checks. Next: learn where forms lead, test a second application, and add independent testers."

### Slide 15: References (5 s) [Sources and evidence]
**On slide (APA 7, with clickable links):** only the sources cited on slides 2, 5, 6 and 13, copied word for word from their records in `reference-library/MASTER_REFERENCES.md`: REF-106 (Trudova et al., 2020), REF-101 (Wang et al., 2024), REF-013 (Red Hat, 2025), REF-017 (Rana, 2023), REF-026 (Hrupa, 2024), REF-027 (BrowserStack, 2025). Cite them only if you have read them (ADR-009); if you drop a citation from a slide, drop its reference. Never add a reference that no slide cites; never invent one; use "[REFERENCE TO CONFIRM]" for a missing record.
**Say:** nothing; show for a few seconds, then switch to the demo.

## 6. Delivery and recording checklist (rubric: presentation delivery, 10 points)

**Setup**
1. One tool that records screen, microphone and webcam together (for example PowerPoint's Record feature, Teams or Zoom local recording, or OBS). Show yourself in a small corner picture during the slides; make the demo window large.
2. Quiet room, headset microphone, camera at eye level, even light from the front, plain background, 1080p if possible.
3. Close mail and chat; turn off notifications; hide bookmarks and personal folders.

**Delivery**
4. Look at the camera lens when you say the first and last sentence of each slide; glance at the screen for figures.
5. Speak at a steady pace, a little slower than conversation; pause one second at each slide change; vary your voice on the key result of each slide.
6. Do not read the slide. Say the idea; the slide shows the proof. Point at the picture you are talking about.
7. Sit upright, hands visible, small natural gestures.
8. Never apologise on camera; if you stumble, pause, repeat the sentence, and cut it in editing.

**Rehearsal**
9. Rehearse the slides alone twice with a timer: target 8 min 25 s. Rehearse the demo twice: target 5 min 50 s. Do a full run before the take.
10. Record in two blocks (slides, then demo) and join them; trim long waits (the execute stage takes about 90 seconds; talk over it or cut it).

**Delivery of the files**
11. Export the slides to PDF and check that every picture and link works.
12. Export the video to MP4; upload to OneDrive, SharePoint or YouTube (unlisted); set viewing to anyone with the link; test the link in a private window.
13. Put the link in a Word document named `VideoPresentationLink_[FirstName]_[LastName]`.
14. Check the video: audio clear, text readable at 100%, length 10 to 15 minutes, no secrets, no user name, no local path.

## 7. Prompt for Cowork: build the deck and the video script

Use this for a fresh build or to revise an existing deck. It produces the slide deck, the video script document and a rubric self-check from the files in the repository.

```text
Written for: Cowork, preparing the Unit 8 final presentation for the MSIT Capstone: a PowerPoint deck, a video script and a rubric self-check. The author reviews, rewords and rehearses all of it before recording. The video will be submitted together with the final project report, so every figure and name must match the facts sheet that the report also uses.

Read first (all in the repository folder): docs/project-management/UNIT8_PRESENTATION_PLAN.md (sections 1 to 5: requirements, rubric map, time budget, the picture table, the 15 slides with on-slide text, pictures, citations and speaker script); docs/project-management/UNIT8_VIDEO_SCRIPT.md (the full run of show: slides, then the demo steps D1 to D13 with commands, code locations and words); docs/report-kit/REPORT_ASSEMBLY_KIT.md section 3 (facts sheet) and docs/report-kit/GLOSSARY.md; evidence/unit08/deck/README.md; reference-library/MASTER_REFERENCES.md (references). In the course instruction folder, 01_UNIT_INSTRUCTIONS/Unit08_Final_Capstone_Project.md holds the PRESENTATION assignment and rubric (the file names are swapped: Unit08_Final_Presentation.md holds the REPORT assignment, which you use only to keep the deck consistent with the report's chapters).

Deliverable 1, the deck: exactly 15 slides in total, including the title and the references slide, in the order of section 5 of the plan (1 title; 2 problem, purpose and overview; 3 objectives and scope; 4 system architecture; 5 components and technologies; 6 step 1 requirements to approved test cases; 7 step 2 test cases to scripts; 8 step 3 running the scripts with self-healing; 9 healing in detail; 10 step 4 explaining failures, report and dashboard; 11 results healing and classification; 12 results script generation, a defect found and fixed; 13 objectives against results, testing evidence and limits; 14 summary: innovation, optimizations, real-world value, what I learned, future enhancements; 15 references). 16:9, one consistent clean design, text 24 pt or larger, at most five short bullets per slide, one idea per slide. Put the speaker script of each slide into its speaker notes, exactly as written in the plan.
Use the pictures named in the plan, from evidence/unit08/deck/ and the other paths given there, at a readable size (terminal and code pictures are wide: at least a third of the slide width, never cropped), each with a short caption naming its source file or command. Slides 6, 8, 9, 10 and 12 must show the real pictures, not redrawn text. If a picture is missing, put a visible placeholder with its expected file name.
Citations: put the in-text citations given in the plan on slides 2, 5, 6 and 13 as small footers, and list exactly those sources on slide 15, copied word for word from their records in MASTER_REFERENCES.md (APA 7, clickable links). A claim must not be stronger than what the record says. If a record is missing, write "[REFERENCE TO CONFIRM]"; never invent a reference.

Deliverable 2, the video script: a Word document named UNIT8_Video_Script.docx, double-spaced, in this structure: a run-of-show table (item, time, what is on screen, what I do), then Part A slide by slide (the slide title, the time, the words to say), then Part B steps D1 to D13 (the time, the exact commands to type, what I should see, the code file and lines to highlight, the words to say), then the highlight map table, then a closing page with the delivery checklist. Take the words from the plan and from UNIT8_VIDEO_SCRIPT.md without changing numbers; mark each paragraph so I can reword it. Show the running total time after each item; it must end at 14 minutes 5 seconds or less.

Deliverable 3, a rubric self-check: a table with one row for every row of the presentation rubric (A.1, A.2, A.3, A.4, A.5, B.1, B.2, B.3, presentation delivery, sources and evidence, content organization, time and slide management), the slides or demo steps that earn it, and a verdict (covered, partly covered, gap) with one sentence of reason. Flag every gap or weakness honestly; do not mark a row covered that the slides do not show. Also list, for each slide, the picture file it uses.

Rules:
- Use the exact figures in the plan and the facts sheet; do not add, round or invent numbers. Label mock and live results, and development-set versus independent results. Say "not met" for parallel speed-up; for executability say the 80% target is met only by the mock on the development set (83.3% mock, 55.2% live after the fix; published 38.9% and 33.3%).
- O7 (authoring time) is a figure the author has not measured yet: write "[O7: author's measured ratio, or not measured]" where it appears; do not invent it.
- Title slide placeholders: "[Your full name]" and "[Month year]".
- No client names, employer information, local paths, user names or keys on any slide or in any image. Alt text on every image.

Deliver: the .pptx, a PDF export named PresentationSlides_[FirstName]_[LastName].pdf (leave the placeholders), the Word script, the rubric self-check (in the chat or as a short Word file), and a short report with the slide count (must be exactly 15), the time estimate per slide and in total, any placeholder left, and any statement you could not support from the sources.
```

## 8. After the deck and the script exist

1. Read every slide aloud with the speaker notes; reword any sentence you would not say; keep the numbers. Read the rubric self-check and fix every gap it names.
2. Check every number against `REPORT_ASSEMBLY_KIT.md` section 3 and `RESULTS.md`.
3. Do the O7 stopwatch measurement (`evaluation/AUTHORING_TIME_PROTOCOL.md`) or write "not measured" on slides 3, 13 and 14.
4. Confirm the slide 15 references against your register.
5. Rehearse, record (section 6), export, check the link.
