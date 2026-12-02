# Unit 8 presentation plan: slides, script, demo and recording

*Written 2 Dec 2026. AI-assisted: the author reviews every sentence, rehearses it and changes it into their own words before recording (ADR-009). Figures come from `docs/report-kit/REPORT_ASSEMBLY_KIT.md` section 3 and the files named beside them; do not use a number that is not there.*

## 1. What is required (from the Unit 8 instructions)

| Item | Requirement |
|---|---|
| Slides | PowerPoint saved as **PDF**, file name `PresentationSlides_[FirstName]_[LastName]`. The instructions say 10 to 15 slides excluding the title and reference slides; the rubric says no more than 15 **including** title, overview (abstract), body, summary and references. **This plan uses 15 in total**, which satisfies both. |
| Video | Pre-recorded, **10 to 15 minutes**, you presenting, MP4. Part A (slides) first, then Part B (live demo) in the same video. The link goes in a Word document named `VideoPresentationLink_[FirstName]_[LastName]`. Make the link viewable by anyone with it. |
| Mandatory | A system architecture diagram. |
| Note | An earlier note said "5 minutes". The instruction file says 10 to 15; ask the instructor if unsure, otherwise plan 13 to 14 minutes. |

## 2. Rubric map (what earns the points)

| Rubric row | Points | Where it is earned |
|---|---|---|
| A.1 Introduction and problem statement | 5 | Slides 2, 3 |
| A.2 Objectives and scope | 5 | Slide 4 |
| A.3 System architecture and components | 10 | Slide 5 (architecture diagram), slide 6 (component diagram), slide 7 (healing ladder, stack) |
| A.4 Results and findings (visuals, code snippets, graphs, tables) | 5 | Slide 8 (code snippet and its output), 9 and 10 (graphs), 11 and 12 (tables) |
| A.5 Conclusion and future work | 10 | Slides 13, 14 |
| B.1 Setup explanation (environment and tools) | 5 | Demo part 1: the tools list and the preflight output (runbook part 1), then the requirements and the app tour (parts 2 and 3) |
| B.2 Code demo of key features | 15 | Demo parts 4 to 9 |
| B.3 Closing summary and highlights | 5 | Demo part 10 |
| Presentation delivery | 10 | Section 6 below |
| Sources and evidence | 10 | Slide 15; every figure labelled with where it comes from |
| Content organisation | 10 | One story: problem, design, evidence, honest limits, demo |
| Time and slide management | 10 | Section 3: 13 to 14 minutes, 15 slides |

## 3. Time budget (target 13 to 14 minutes in total)

| Block | Time |
|---|---|
| Slides 1 to 15 | about 6 min 40 s |
| Demo (video version of `docs/user-guide/DEMO_RUNBOOK.md`, section 14) | about 7 min |
| **Total** | **about 13 min 40 s** |

Rule of thumb: about 75 spoken words per 35 seconds. Time every slide in rehearsal.

## 4. Slides (15), with on-slide text, visual and speaker script

Style: one idea per slide, at most five short bullets, 24 pt or larger, the same colours throughout, every picture captioned with its source, no personal data in any image.

### Slide 1: Title (5 s)
**On slide:** AI-Powered Test Automation Framework for Enterprise Software QA; MSIT Capstone Project; [Your full name]; [Month year].
**Say:** "Hello. This is my capstone project, an AI-powered test automation framework."

### Slide 2: Overview (about 20 s) [A.1]
**On slide:** What it is: requirements in; tests, results, report and dashboard out. How it was built: 8 components, one pipeline, a human gate. What was found: healing 32 of 37 repaired correctly; failure classification 80.7% on unseen failures; script executability 33 to 39%, target 80% not met; 1,466 tests pass.
**Say:** "AITAF turns written requirements into automated browser tests, runs them, repairs broken locators with a person's approval, explains failures and builds a report. I will show the design, the evidence including what did not work, and then run it live."

### Slide 3: Problem and context (about 35 s) [A.1]
**On slide:** Purpose: show that AI can speed up test automation while a person stays in control and every claim is measured. Problem: manual test writing is slow. Scripts break when pages change (locator drift). Triage of failures takes hours. AI can help, but its output must be controlled. Who is affected: QA engineers, test leads, developers, delivery managers.
**Say:** "The purpose of my project is to find out whether AI can speed up test automation while a person stays in control and every claim is measured. In enterprise software, QA teams read requirements, write test cases, write scripts, run them, and then spend time finding out why tests failed, often only because a button was renamed. Language models can help with every step, but their output can be wrong, so the question of my project is: can AI speed this up while a person stays in control and every claim is measured?"

### Slide 4: Objectives and scope (about 35 s) [A.2]
**On slide:** table of objectives and targets. O1 requirement coverage at least 90%. O2 script executability at least 80%. O3 healing at least 70% success, at most 5% false heals. O4 classification at least 75% on 40 or more labelled failures. O5 non-LLM latency under 5 s. O6 coverage at least 80% and CI green. In scope: web UI tests on a practice shop, Playwright, mock and one small live model. Out of scope: client systems and data, production use, Selenium in a real browser.
**Say:** "I set measurable objectives before building: coverage, executability, healing, classification, speed and quality. The scope is a prototype on a local practice shop. It is not tested on client systems, and it is not a production tool." *(Check the wording of objectives O7 and O8 in the research frame in your private workspace; add them only if they were measured.)*

### Slide 5: System architecture (about 45 s) [A.3, mandatory]
**Visual:** `docs/architecture/diagrams/data_flow_overview.png` (large; nothing else on the slide except a one-line title and a caption).
**Say:** "This is the architecture. Requirement text enters the Requirement Analyzer. Before anything reaches the model it passes the masking and validation layer and the single LLM gateway, which can also fall back to a built-in mock. The Test Case Generator and Script Generator write tests, with an approval gate between them. The Execution Engine runs them in a browser and works with the Self-Healing Engine. The Failure Analyzer, the Reporting Engine and the Dashboard follow. Everything is stored in one SQLite database with an audit log. The dashed boxes are trust boundaries: the external AI service, and public demo applications only."

### Slide 6: Component diagram (about 35 s) [A.3]
**Visual:** `docs/architecture/diagrams/component_layers.png` (large; one-line title and caption only). It shows the four layers (interface, orchestration, the eight components with their packages, the shared core) and the dependency rule.
**Say:** "This is the component view. The command line and the pipeline orchestrator sit on top. The eight components each do one job: analyse requirements, write test cases, write scripts, run them, heal locators, explain failures, report and show a dashboard. They depend only on the shared core: the models, the masking layer, the LLM gateway, the SQLite store and a small interface that lets the execution engine and the healer talk without importing each other. An automated check enforces that rule on every push."

### Slide 7: Technologies and methods, and the healing ladder (about 20 s) [A.3]
**Visual:** `docs/architecture/diagrams/healing_ladder.png` (large). One caption line under it with the stack: Python 3.12, Playwright and PyTest, OpenAI API (gpt-4o-mini) plus a deterministic mock provider, SQLite, Pandas and Matplotlib, GitHub Actions CI, Docker (built in CI).
**Say:** "The stack is Python, Playwright, PyTest, SQLite and the OpenAI API, with a mock provider so tests are repeatable and free. The key method is the healing ladder: check it is a locator failure, try stored fallbacks, compare the page with the original element, optionally ask a model, then validate every candidate, including an intent guard that refuses the opposite action. The result is only a proposal; a person approves it."

### Slide 8: Code and output (about 25 s) [A.4]
**Visuals (three images, left to right):** a key code snippet, the output it produces, and the report: `evidence/unit06/screenshots/E12_engine_heal.png` (engine asks the healer on a locator failure), `E10b_run_stages.png` (console output of the stages), `E11_report_top.png` (run report). Caption each with its source.
**Say:** "Here is a key piece of code, the point where the execution engine hands a failed locator to the healer, the console output of a run, and the report it produces. The dashboard and the approval step I will show live."

### Slide 9: Results: healing (about 30 s) [A.4]
**Visual:** `evaluation/results/charts/healing_by_kind.png`.
**On slide:** 37 deliberately broken locators: 32 repaired, all 32 correct (86.5%). Ids, classes, moved elements: 30 of 30. Text rewordings: 2 of 7 (deliberate safety rule). After the Unit 7 intent guard: 0 wrong repairs in 47 trials (Unit 6: 1 of 47). Mock sample shop.
**Say:** "I broke 37 locators on purpose in four ways. The healer repaired 32 and every repair pointed at the right element. It repaired text rewordings only 2 times in 7, because I made it refuse a candidate whose visible text changed. A test found it had once proposed a remove button for an add button; I added an intent guard, and the re-run had no wrong repairs."

### Slide 10: Results: classification and generation (about 30 s) [A.4]
**Visuals:** `evaluation/results/charts/classification.png`, `generation.png`.
**On slide:** Classification: 66.0% on my first 50 labelled failures; 88.0% after tuning the rules on those same 50 (not independent); 75.4% and 80.7% on 57 new failures (the fair figures). Generation: executability 0% without page context; 38.9% with it (mock); 33.3% with a live model; target 80% not met.
**Say:** "I labelled failures myself, then improved the rules. The 88 percent is on the same failures, so I do not claim it. The honest figure is 80.7 percent on new failures. For script generation, showing the model the page raised executability from zero to 33 to 39 percent. The target was 80, so this objective was not met."

### Slide 11: Objectives against results (about 30 s) [A.4]
**On slide:** table: O1 met (90.0%, 18 of 20). O2 not met. O3 met. O4 met on the independent set (80.7%). O5 met (p95 119 ms for report build; 2.5 s and 3.5 s for the commands). O6 met (94% coverage, CI green). *(Use the figures in `UNIT6_HANDOFF.md` section 4 and `TEST_SUMMARY_REPORT.md`; keep mock and live labels.)*
**Say:** "Five of the six objectives were met and one was not. I show them side by side so the result is not hidden."

### Slide 12: Testing evidence (about 30 s) [A.4]
**Visual:** `evidence/unit07/screenshots/E16_01_test_summary_report.png` or a small table.
**On slide:** 1,466 tests at four levels, all passing: unit 1,409; acceptance 35; integration 8; system 14. Acceptance (me as the only acceptor): 34 of 39 requirements met, 5 partly met. Same run five times: identical outcomes. Report p95 2.48 s, dashboard p95 3.47 s (limit 5 s). Parallel speed-up 2.08x against 2.5x: not met. 10 defects found and fixed.
**Say:** "I tested at four levels. Every test passes, the pipeline gives the same result in five runs, and the commands answer in under 3.5 seconds. Parallel speed-up missed its target. Testing found ten defects, all fixed, including a healing rate that printed above 100 percent."

### Slide 13: Findings and limits (about 30 s) [A.5]
**On slide:** Executability below target. The Failure Analyzer can call a wrong-page failure a locator failure (limitation L-012). Text rewordings are mostly refused. One tester, who is also the author. Practice shop and mostly mock AI; live results are one small run. Selenium not run in a real browser.
**Say:** "These are the limits I found. The most useful one: the demo's six failing tests are caused by a script that opens the cart before adding a product, but the analyzer calls it a locator failure. I found that by explaining my own demo, and I recorded it as a limitation."

### Slide 14: Conclusion and future work (about 25 s) [A.5]
**On slide:** Contributions: a pipeline with a human gate; self-healing that proposes and never applies silently; an evaluation that separates tuned from independent results. Future work: order generated steps by page flow; a second public demo application; prompts to raise executability; independent testers; a coverage tile on the dashboard.
**Say:** "In short, I built a working pipeline with a person in control and measured it honestly. Next I would fix the step order problem, test on a second application, and ask independent testers to review it."

### Slide 15: References (about 5 s) [Sources and evidence]
**On slide (APA 7, with clickable links):** only references that are Verified in your register and that you used. Candidates from the Unit 7 and 2 readings, copied from the unit instructions (confirm each against the register):
- BrowserStack. (2025, May 29). *What is system testing? (Examples, use cases, types)*. https://www.browserstack.com/guide/what-is-system-testing
- Hrupa, A. (2024, March 19). *What is system testing in software testing*. Testfort. https://testfort.com/blog/what-is-system-testing-in-software-testing
- Oguz, A. (2025). *Project management* (2nd ed.). MSL Academic Endeavors. https://pressbooks.ulib.csuohio.edu/projectmanagement2ndedition/
- Thales. (n.d.). *What is a software maintenance process? 4 types of software maintenance*. https://cpl.thalesgroup.com/software-monetization/four-types-of-software-maintenance
- Add the software-engineering readings you cited in the Unit 5 and Unit 6 documents (for example Summers, 2020) from the register.
**Say:** nothing; show for a few seconds, then switch to the demo.

## 5. The demo (about 7 minutes)

Follow `docs/user-guide/DEMO_RUNBOOK.md`, **video version** (section 14): introduce (30 s), requirements file (45 s), app tour (30 s), stages analyze, generate, the gate and execute (2 min), report, dashboard and one evaluation chart (90 s), why six tests failed (60 s), healer step by step (90 s), database (30 s), closing (45 s). The closing speech of the runbook (part 10) is rubric row B.3.

Before recording: `python scripts/demo_preflight.py`, `.\scripts\demo_reset.ps1`, both terminals open, shop for the stages started.

## 6. Delivery and recording checklist (rubric: presentation delivery, 10 points)

**Setup**
1. One tool that records screen, microphone and webcam together (for example PowerPoint's Record feature, Teams or Zoom local recording, or OBS). Show yourself in a small corner picture during the slides; make the demo window large.
2. Quiet room, headset microphone, camera at eye level, even light from the front, plain background, 1080p if possible.
3. Close mail and chat; turn off notifications; hide bookmarks and personal folders.

**Delivery**
4. Look at the camera lens when you say the first and last sentence of each slide; glance at the screen for figures.
5. Speak at a steady pace, a little slower than conversation; pause one second at each slide change; vary your voice on the key result of each slide.
6. Do not read the slide. Say the idea; the slide shows the proof.
7. Sit upright, hands visible, small natural gestures.
8. Never apologise on camera; if you stumble, pause, repeat the sentence, and cut it in editing.

**Rehearsal**
9. Rehearse the slides alone twice with a timer: target 6 min 40 s. Rehearse the demo twice: target 7 min. Do a full run before the take.
10. Record in two blocks (slides, then demo) and join them; trim long waits (the execute stage takes about 90 seconds; talk over it or cut it).

**Delivery of the files**
11. Export the slides to PDF and check that every picture and link works.
12. Export the video to MP4; upload to OneDrive, SharePoint or YouTube (unlisted); set viewing to anyone with the link; test the link in a private window.
13. Put the link in a Word document named `VideoPresentationLink_[FirstName]_[LastName]`.
14. Check the video: audio clear, text readable at 100%, length 10 to 15 minutes, no secrets, no user name, no local path.

## 7. Prompt for Cowork: build the slide deck

```text
Written for: Cowork, building the Unit 8 final presentation deck for the MSIT Capstone. The author reviews and edits it before recording.

Read first: docs/project-management/UNIT8_PRESENTATION_PLAN.md (sections 1 to 4: requirements, rubric map, the 15 slides with on-slide text, visuals and speaker scripts); docs/report-kit/REPORT_ASSEMBLY_KIT.md section 3 (facts sheet) and docs/report-kit/GLOSSARY.md (terms); docs/project-management/UNIT8_PRESENTATION_PLAN.md section 4 slide 15 plus reference-library/MASTER_REFERENCES.md (references); 01_UNIT_INSTRUCTIONS/Unit08_Final_Capstone_Project.md (the presentation assignment and rubric; note this file holds the presentation, and Unit08_Final_Presentation.md holds the report).

Task: create a PowerPoint deck of exactly 15 slides as specified (title; overview; problem; objectives and scope; architecture; component diagram; technologies, methods and healing ladder; code and output; healing results; classification and generation results; objectives against results; testing evidence; findings and limits; conclusion and future work; references). 16:9, one consistent clean design, large text (24 pt or more), at most five short bullets per slide, one idea per slide.

Rules:
- Use the exact figures in the plan and the facts sheet; do not add, round or invent numbers. Label mock and live results. Say "not met" for executability and for parallel speed-up.
- Use these images from the repository folder, with a short caption naming the source file: docs/architecture/diagrams/data_flow_overview.png (slide 5, large and uncluttered); evaluation/results/charts/healing_by_kind.png, classification.png, generation.png (slides 9 and 10); docs/architecture/diagrams/component_layers.png (slide 6, large); docs/architecture/diagrams/healing_ladder.png (slide 7, large); evidence/unit06/screenshots/E12_engine_heal.png, E10b_run_stages.png and E11_report_top.png (slide 8: code, output, report); evidence/unit07/screenshots/E16_01_test_summary_report.png (slide 12). If an image is missing use a visible placeholder.
- Put the speaker script of each slide into its speaker notes, exactly as written in the plan.
- Slide 15: only references that have a Verified record in the register and that are used; APA 7 with clickable links; use "[REFERENCE TO CONFIRM]" if a record is missing; never invent a reference.
- Title slide: use "[Your full name]" and "[Month year]" as placeholders.
- No client names, employer information, local paths, user names or keys on any slide or in any image.
- Accessible: alt text on every image, sufficient contrast, readable fonts.

Deliver: the .pptx, a PDF export named PresentationSlides_[FirstName]_[LastName].pdf (leave the placeholders), and a short report with the slide count, the time estimate per slide from the notes, any placeholder left, and any statement you could not support from the sources.
```

## 8. After the deck exists

1. Read every slide aloud with the speaker notes; fix any sentence you would not say.
2. Check every number against `REPORT_ASSEMBLY_KIT.md` section 3.
3. Check slide 4 against objectives O1 to O8 in your research frame.
4. Rehearse, record (section 6), export, check the link.
