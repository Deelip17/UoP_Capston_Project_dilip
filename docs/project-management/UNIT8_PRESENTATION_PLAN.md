# Unit 8 presentation plan: slides, script, demo and recording

*Written 2 Dec 2026, revised 3 Dec 2026 (17 slides; closing summary rewritten for rubric row B.3). AI-assisted: the author reviews every sentence, rehearses it and changes it into their own words before recording (ADR-009). Figures come from `docs/report-kit/REPORT_ASSEMBLY_KIT.md` section 3 and the files named beside them; do not use a number that is not there.*

## 1. What is required (from the Unit 8 instructions)

| Item | Requirement |
|---|---|
| Slides | PowerPoint saved as **PDF**, file name `PresentationSlides_[FirstName]_[LastName]`. The submission text says **10 to 15 slides excluding the title slide and the reference slide**. The rubric row "Time and slide management" says "does not exceed 15 slides, including the required Title, Overview, Body, Summary and References". **This plan uses 17 in total: 15 content slides plus the title and the references.** That follows the submission text. The rubric sentence can also be read as a limit of 15 in total, so ask the instructor; if you must keep 15 in total, use the merge in section 9. |
| Video | Pre-recorded, **10 to 15 minutes**, you presenting, MP4. Part A (slides) first, then Part B (live demo) in the same video. The link goes in a Word document named `VideoPresentationLink_[FirstName]_[LastName]`. Make the link viewable by anyone with it. |
| Mandatory | A system architecture diagram. |

## 2. Rubric map (what earns the points)

| Rubric row | Points | Where it is earned |
|---|---|---|
| A.1 Introduction and problem statement | 5 | Slides 2, 3 |
| A.2 Objectives and scope | 5 | Slide 4 |
| A.3 System architecture and components | 10 | Slide 5 (architecture diagram), 6 (component diagram), 7 (worked example), 8 (healing ladder, stack) |
| A.4 Results and findings (visuals, code snippets, graphs, tables) | 5 | Slide 9 (code and output), 10 (how it was measured), 11 and 12 (graphs), 13 and 14 (tables) |
| A.5 Conclusion and future work | 10 | Slides 15, 16 |
| B.1 Setup explanation (environment and tools) | 5 | Demo part 1: the tools list and the preflight output, then the requirements and the app tour |
| B.2 Code demo of key features | 15 | Demo parts 4 to 9 |
| B.3 Closing summary and highlights (**innovation, optimizations, real-world value**) | 5 | Demo part 10, rewritten in section 5 below, and slide 16 |
| Presentation delivery | 10 | Section 6 |
| Sources and evidence | 10 | Slide 17; every figure labelled with where it comes from |
| Content organisation | 10 | One story: problem, design, example, evidence, honest limits, summary, demo |
| Time and slide management | 10 | Section 3: about 14 minutes; 17 slides (see section 1) |

## 3. Time budget (target 13 to 14.5 minutes; the limit is 15)

| Block | Time |
|---|---|
| Slides 1 to 17 | about 7 min 15 s |
| Demo (video version of `docs/user-guide/DEMO_RUNBOOK.md`, section 14, trimmed to 6 min 45 s) | about 6 min 45 s |
| **Total** | **about 14 min** |

Rule of thumb: about 75 spoken words per 35 seconds. Time every slide in rehearsal; if the total passes 14 minutes 30 seconds, shorten slide 13 and the database part of the demo first.

## 4. Slides (17), with on-slide text, visual and speaker script

Style: one idea per slide, at most five short bullets, 24 pt or larger, the same colours throughout, every picture captioned with its source, no personal data in any image.

### Slide 1: Title (5 s)
**On slide:** AI-Powered Test Automation Framework for Enterprise Software QA; MSIT Capstone Project; [Your full name]; [Month year].
**Say:** "Hello. This is my capstone project, an AI-powered test automation framework."

### Slide 2: Overview (about 20 s) [A.1]
**On slide:** What it is: requirements in; tests, results, report and dashboard out. How it was built: 8 components, one pipeline, a human gate. What was found: healing 32 of 37 repaired correctly; failure classification 80.7% on unseen failures; script executability 33 to 39%, target 80% not met; 1,466 tests pass.
**Say:** "AITAF turns written requirements into automated browser tests, runs them, repairs broken locators with a person's approval, explains failures and builds a report. I will show the design, a worked example, the evidence including what did not work, and then run it live."

### Slide 3: Problem and context (about 30 s) [A.1]
**On slide:** Purpose: show that AI can speed up test automation while a person stays in control and every claim is measured. Problem: manual test writing is slow; scripts break when pages change (locator drift); triage of failures takes hours; AI output must be controlled. Who is affected: QA engineers, test leads, developers, delivery managers.
**Say:** "The purpose of my project is to find out whether AI can speed up test automation while a person stays in control and every claim is measured. In enterprise software, QA teams read requirements, write test cases, write scripts, run them, and then spend time finding out why tests failed, often only because a button was renamed. Language models can help with every step, but their output can be wrong. That is the problem I address."

### Slide 4: Objectives and scope (about 30 s) [A.2]
**On slide:** objectives and targets. O1 requirement coverage at least 90%. O2 script executability at least 80%. O3 healing at least 70% success, at most 5% false heals. O4 classification at least 75% on 40 or more labelled failures. O5 non-LLM latency under 5 s. O6 coverage at least 80% and CI green. In scope: web UI tests on a practice shop, Playwright, mock and one small live model. Out of scope: client systems and data, production use, Selenium in a real browser.
**Say:** "I set measurable objectives before building: coverage, executability, healing, classification, speed and quality. The scope is a prototype on a local practice shop. It is not tested on client systems, and it is not a production tool." *(Check the wording of objectives O7 and O8 in the research frame in your private workspace; add them only if they were measured.)*

### Slide 5: System architecture (about 40 s) [A.3, mandatory]
**Visual:** `docs/architecture/diagrams/data_flow_overview.png` (large; one-line title and a caption only).
**Say:** "This is the architecture. Requirement text enters the Requirement Analyzer. Before anything reaches the model it passes the masking and validation layer and the single LLM gateway, which can also fall back to a built-in mock. The Test Case Generator and Script Generator write tests, with an approval gate between them. The Execution Engine runs them in a browser and works with the Self-Healing Engine. The Failure Analyzer, the Reporting Engine and the Dashboard follow. Everything is stored in one SQLite database with an audit log. The dashed boxes are trust boundaries: the external AI service, and public demo applications only."

### Slide 6: Component diagram (about 30 s) [A.3]
**Visual:** `docs/architecture/diagrams/component_layers.png` (large; one-line title and caption only).
**Say:** "This is the component view. The command line and the pipeline orchestrator sit on top. The eight components each do one job. They depend only on the shared core: the models, the masking layer, the LLM gateway, the SQLite store and a small interface that lets the execution engine and the healer talk without importing each other. An automated check enforces that rule on every push."

### Slide 7: One requirement, end to end (about 35 s) [A.3, A.4] *(new)*
**Visual:** a left-to-right flow of five boxes, built on the slide (no screenshot needed); the code box is monospaced.
1. **Requirement:** "The system shall allow a registered customer to log in with an email address and a password." Analyzer: `REQ-EAE9074F`, risk High, ready.
2. **Test case:** `TC-EAE9074F-01` "Verify that a system can allow a registered customer to log in with an email address and a password"; 3 steps; starts Pending, a person approves it.
3. **Script (generated):**
```
screen.open('/')
screen.type('password', 'demo.user@example.test')
screen.click('login_button')
screen.assert_visible('cart_link')
```
4. **Result:** passed. With the password field changed, the first attempt fails, the healer proposes a new locator, and the second attempt passes (attempts = 2).
5. **Report:** the test is linked back to its requirement and its script (traceability).
**Say:** "Here is one requirement all the way through. The analyzer gives it an id and a risk rating. The generator writes a test case; a person approves it. The script generator turns it into this short script that finds elements by name, not by raw selectors. When I change the password field of the shop, the first run fails, the healer proposes a new locator, and the test passes on the second attempt. The report links the result back to the requirement, so every claim can be traced."

### Slide 8: Technologies, methods and the healing ladder (about 20 s) [A.3]
**Visual:** `docs/architecture/diagrams/healing_ladder.png` (large). One caption line under it with the stack: Python 3.12, Playwright and PyTest, OpenAI API (gpt-4o-mini) plus a deterministic mock provider, SQLite, Pandas and Matplotlib, GitHub Actions CI, Docker (built in CI).
**Say:** "The stack is Python, Playwright, PyTest, SQLite and the OpenAI API, with a mock provider so tests are repeatable and free. The key method is the healing ladder: check it is a locator failure, try stored fallbacks, compare the page with the original element, optionally ask a model, then validate every candidate, including an intent guard that refuses the opposite action. The result is only a proposal; a person approves it."

### Slide 9: Code and output (about 20 s) [A.4]
**Visuals (three images, left to right):** `evidence/unit06/screenshots/E12_engine_heal.png` (the engine asks the healer on a locator failure), `E10b_run_stages.png` (console output of the stages), `E11_report_top.png` (run report). Caption each with its source.
**Say:** "Here is a key piece of code, the point where the execution engine hands a failed locator to the healer, the console output of a run, and the report it produces. The dashboard and the approval step I will show live."

### Slide 10: How I measured the results (about 30 s) [A.4] *(new)*
**On slide (three columns, each with what I did and how the number is calculated):**
- **Healing:** I broke 37 locators on purpose (10 changed ids, 10 changed classes, 10 moved or wrapped elements, 7 reworded texts) plus 10 cases where the element is truly absent. *Repaired = a repair was proposed. Correct = it points at the right element, checked against a hidden answer.*
- **Failure classification:** I labelled 50 real failures myself before the tool judged them, then 57 new ones. *Accuracy = failures where the tool's category equals my label, divided by labelled failures.*
- **Script generation:** 54 approved test cases turned into scripts and run in Chromium on the unchanged shop. *Executability = scripts that ran as designed (passed, or failed on an assertion), divided by scripts generated.*
Footer: every figure shows its numerator and denominator; mock and live results are labelled; tuned and independent results are kept apart.
**Say:** "Before the numbers, how I measured them. For healing I broke locators on purpose, so I knew the right answer. For classification I labelled failures myself before the tool saw them, and later used a second, fresh set. For generation I ran every script in a real browser and counted the ones that ran as designed. Each figure in this talk is a count divided by a count, and I label mock, live, tuned and independent results."

### Slide 11: Results: healing (about 30 s) [A.4]
**Visual:** `evaluation/results/charts/healing_by_kind.png`.
**On slide:** 37 deliberately broken locators: 32 repaired, all 32 correct (86.5%). Ids, classes, moved elements: 30 of 30. Text rewordings: 2 of 7 (deliberate safety rule). After the Unit 7 intent guard: 0 wrong repairs in 47 trials (Unit 6: 1 of 47). Mock, sample shop.
**Say:** "The healer repaired 32 of the 37 and every repair pointed at the right element. It repaired text rewordings only 2 times in 7, because I made it refuse a candidate whose visible text changed. A test found it had once proposed a remove button for an add button; I added an intent guard, and the re-run had no wrong repairs."

### Slide 12: Results: classification and generation (about 30 s) [A.4]
**Visuals:** `evaluation/results/charts/classification.png`, `generation.png`.
**On slide:** Classification: 66.0% on my first 50 labelled failures; 88.0% after tuning the rules on those same 50 (not independent); 75.4% and 80.7% on 57 new failures (the fair figures). Generation: executability 0% without page context; 38.9% with it (mock); 33.3% with a live model; target 80% not met.
**Say:** "I labelled failures myself, then improved the rules. The 88 percent is on the same failures, so I do not claim it. The honest figure is 80.7 percent on new failures. For script generation, showing the model the page raised executability from zero to 33 to 39 percent. The target was 80, so this objective was not met."

### Slide 13: Objectives against results (about 25 s) [A.4]
**On slide:** table: O1 met (90.0%, 18 of 20). O2 not met. O3 met. O4 met on the independent set (80.7%). O5 met (report build p95 119 ms; commands 2.5 s and 3.5 s). O6 met (94% coverage, CI green). *(Use `UNIT6_HANDOFF.md` section 4 and `TEST_SUMMARY_REPORT.md`; keep mock and live labels.)*
**Say:** "Five of the six objectives were met and one was not. I show them side by side so the result is not hidden."

### Slide 14: Testing evidence (about 25 s) [A.4]
**Visual:** `evidence/unit07/screenshots/E16_01_test_summary_report.png` or a small table.
**On slide:** 1,466 tests at four levels, all passing: unit 1,409; acceptance 35; integration 8; system 14. Acceptance (me as the only acceptor): 34 of 39 requirements met, 5 partly met. Same run five times: identical outcomes. Report p95 2.48 s, dashboard p95 3.47 s (limit 5 s). Parallel speed-up 2.08x against 2.5x: not met. 10 defects found and fixed.
**Say:** "I tested at four levels. Every test passes, the pipeline gives the same result in five runs, and the commands answer in under 3.5 seconds. Parallel speed-up missed its target. Testing found ten defects, all fixed, including a healing rate that printed above 100 percent."

### Slide 15: Findings and limits (about 25 s) [A.5]
**On slide:** Executability below target: in the 54-case mock run all 33 failing scripts come from one cause, a step order that looks for the add or remove button on the wrong page (24 and 9 scripts). The Failure Analyzer calls such a failure a locator failure (limitation L-012). Text rewordings are mostly refused. One tester, who is also the author. Practice shop and mostly mock AI; live results are one small run. Selenium not run in a real browser.
**Say:** "These are the limits I found. Why executability missed its target: in the mock run all 33 failing scripts share one cause. They look for the add or remove button on the wrong page, because the generated steps visit the cart before adding a product. The analyzer calls that a locator failure, which is misleading, and I recorded it as a limitation. The other limits are a single tester, a practice shop and mostly a mock AI."

### Slide 16: Summary: innovation, optimizations, real-world value (about 35 s) [A.5, B.3] *(replaces the old conclusion slide)*
**On slide (three columns, then one future-work line):**
- **Innovation:** AI output is masked, validated and approved by a person before it runs. Self-healing that proposes, checks with an intent guard that refuses opposite actions, and needs approval. Scripts may only use elements seen on real pages (locator validity 100%, against 0% without page context). An evaluation that keeps tuned and independent results apart.
- **Optimizations:** Failure analysis uses rules first and a model only when no rule fits (0 model calls in the demo). Two tests with the same broken locator cost one healing request. A replay cache and a mock provider make runs repeatable and free; all live evaluation cost about USD 0.07. Report p95 2.48 s, dashboard p95 3.47 s.
- **Real-world value:** From 8 requirements to 21 tested scripts and a report in under two minutes (95 to 110 seconds) on a laptop; time saved against manual work was not measured. Every test traces to its requirement; every decision is in an audit log. A safe path to a pilot: public demo applications, no client data, a person approves.
- **Next:** order generated steps by page flow, test a second application, add independent testers.
**Say:** "To sum up. What is new: AI is allowed to draft, never to decide. Its output is masked, validated and approved, and a healer that refuses repairs that mean the opposite. What I optimised: rules before models in failure analysis, one healing request per broken locator, a cache and a mock so runs are repeatable and cost almost nothing. The value: from plain requirements to tested scripts and a traceable report in under two minutes on a laptop, with every decision logged. I did not measure time saved against manual work. Next I would fix the step order, try a second application and ask independent testers."

### Slide 17: References (about 5 s) [Sources and evidence]
**On slide (APA 7, with clickable links):** only references that are Verified in your register and that you used. Candidates from the Unit 7 and 2 readings, copied from the unit instructions (confirm each against the register):
- BrowserStack. (2025, May 29). *What is system testing? (Examples, use cases, types)*. https://www.browserstack.com/guide/what-is-system-testing
- Hrupa, A. (2024, March 19). *What is system testing in software testing*. Testfort. https://testfort.com/blog/what-is-system-testing-in-software-testing
- Oguz, A. (2025). *Project management* (2nd ed.). MSL Academic Endeavors. https://pressbooks.ulib.csuohio.edu/projectmanagement2ndedition/
- Thales. (n.d.). *What is a software maintenance process? 4 types of software maintenance*. https://cpl.thalesgroup.com/software-monetization/four-types-of-software-maintenance
- Add the software-engineering readings you cited in the Unit 5 and Unit 6 documents (for example Summers, 2020) from the register.
**Say:** nothing; show for a few seconds, then switch to the demo.

## 5. The demo (about 6 minutes 45 seconds), and the closing summary (rubric B.3)

Follow `docs/user-guide/DEMO_RUNBOOK.md`, **video version** (section 14): introduce with setup and tools (30 s), requirements file (25 s), app tour (25 s), stages analyze, generate, the gate and execute (100 s), report, dashboard and one evaluation chart (70 s), why six tests failed (40 s), healer step by step (60 s), database (15 s), closing (40 s). Total 6 min 45 s.

**The closing speech must be about innovation, optimizations and real-world value** (rubric B.3), not about future work. Use the version in runbook part 10 (rewritten); it names what the demo proved, three highlights of each kind, a comment on stability, performance and real-world applicability, and one sentence of future work at the very end.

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
9. Rehearse the slides alone twice with a timer: target 7 min 15 s. Rehearse the demo twice: target 6 min 45 s. Do a full run before the take.
10. Record in two blocks (slides, then demo) and join them; trim long waits (the execute stage takes about 90 seconds; talk over it or cut it).

**Delivery of the files**
11. Export the slides to PDF and check that every picture and link works.
12. Export the video to MP4; upload to OneDrive, SharePoint or YouTube (unlisted); set viewing to anyone with the link; test the link in a private window.
13. Put the link in a Word document named `VideoPresentationLink_[FirstName]_[LastName]`.
14. Check the video: audio clear, text readable at 100%, length 10 to 15 minutes, no secrets, no user name, no local path.

## 7. Prompt for Cowork: revise the deck to this plan

Use this when a deck already exists from the first prompt; it keeps the design and changes only what is listed. If you prefer a fresh deck, say so in the first line of the prompt.

```text
Written for: Cowork, revising the Unit 8 final presentation deck for the MSIT Capstone. The author reviews and edits it before recording.

Read first: docs/project-management/UNIT8_PRESENTATION_PLAN.md (all of section 4: the 17 slides with on-slide text, visuals and speaker scripts; section 2: rubric map); docs/report-kit/REPORT_ASSEMBLY_KIT.md section 3 (facts sheet) and docs/report-kit/GLOSSARY.md; reference-library/MASTER_REFERENCES.md (references); 01_UNIT_INSTRUCTIONS/Unit08_Final_Capstone_Project.md (the presentation assignment and rubric; this file holds the presentation, and Unit08_Final_Presentation.md holds the report).

Task: take the existing deck (keep its design, colours, fonts and the slides that already match the plan) and revise it to exactly 17 slides in this order: 1 title; 2 overview; 3 problem and context; 4 objectives and scope; 5 system architecture; 6 component diagram; 7 one requirement end to end (NEW); 8 technologies, methods and healing ladder; 9 code and output; 10 how I measured the results (NEW); 11 results healing; 12 results classification and generation; 13 objectives against results; 14 testing evidence; 15 findings and limits; 16 summary: innovation, optimizations, real-world value (REWRITTEN; it replaces the old conclusion and future work slide); 17 references. That is 15 content slides plus the title and the references.

Build slides 7, 10 and 16 exactly as specified in the plan (slide 7 as a five-box left-to-right flow with the four-line script in a monospaced code box; slide 10 as three short columns with the footer line; slide 16 as three columns, Innovation, Optimizations, Real-world value, and one short "Next" line). Slide 15 must contain the explanation of why executability missed its target (all 33 failing scripts in the 54-case mock run come from one cause: the add or remove button is looked up on the wrong page, 24 and 9 scripts). Update the speaker notes of every slide to the scripts in the plan.

Rules:
- Use the exact figures in the plan and the facts sheet; do not add, round or invent numbers. Label mock and live results. Say "not met" for executability and for parallel speed-up.
- Images (repository folder), each with a short caption naming the source file: docs/architecture/diagrams/data_flow_overview.png (slide 5, large); docs/architecture/diagrams/component_layers.png (slide 6, large); docs/architecture/diagrams/healing_ladder.png (slide 8, large); evidence/unit06/screenshots/E12_engine_heal.png, E10b_run_stages.png and E11_report_top.png (slide 9); evaluation/results/charts/healing_by_kind.png (slide 11); classification.png and generation.png (slide 12); evidence/unit07/screenshots/E16_01_test_summary_report.png (slide 14). If an image is missing use a visible placeholder.
- Text 24 pt or larger, at most five short bullets per slide (slides 4, 10 and 16 use short columns or a table), one idea per slide.
- Slide 17: only references that have a Verified record in the register and that are used; APA 7 with clickable links; "[REFERENCE TO CONFIRM]" if a record is missing; never invent a reference.
- Title slide placeholders: "[Your full name]" and "[Month year]".
- No client names, employer information, local paths, user names or keys on any slide or in any image. Alt text on every image.

Deliver: the revised .pptx, a PDF export named PresentationSlides_[FirstName]_[LastName].pdf (leave the placeholders), and a short report with the slide count (must be 17), the time estimate per slide from the notes (total must be about 7 min 15 s), a list of slides changed, any placeholder left, and any statement you could not support from the sources.
```

## 8. After the deck exists

1. Read every slide aloud with the speaker notes; fix any sentence you would not say.
2. Check every number against `REPORT_ASSEMBLY_KIT.md` section 3.
3. Check slide 4 against objectives O1 to O8 in your research frame.
4. Confirm the slide 17 references against your register.
5. Rehearse, record (section 6), export, check the link.

## 9. If you must keep 15 slides in total

Merge slide 7 into slide 6 (put the five-box example under the component diagram on one slide, shrink the diagram) and merge slide 10 into slide 13 (a one-line method under each result). Keep slide 16 as the summary.
