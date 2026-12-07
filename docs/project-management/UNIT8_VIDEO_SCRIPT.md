# Unit 8 video script: 15 slides, then the live demo (14 minutes 5 seconds)

*AI-assisted draft. Reword every "Say" paragraph into your own voice, keep the numbers, rehearse with a timer. Slides are specified in `UNIT8_PRESENTATION_PLAN.md`; the commands are explained in `docs/user-guide/DEMO_RUNBOOK.md`. Rule of thumb: about 2 spoken words per second.*

## Why the time is split 6:00 and 8:05

The rubric allows a video of 10 to 15 minutes in total and at most 15 slides. A 15-slide talk plus a 10-minute demo would be about 18 minutes, which is over the limit and would lose the time-management points. So the 15 slides are kept (about 24 seconds each on average, many of them are pictures you point at) and the demo gets about 8 minutes. Because steps 1 to 4 of the pipeline are shown live in the demo, their slides (6 to 10) are short.

## Run of show

| # | Item | Time | Total | On screen |
|---|---|---|---|---|
| 1 | Slide 1 Title | 0:05 | 0:05 | slide |
| 2 | Slide 2 Problem, purpose | 0:25 | 0:30 | slide |
| 3 | Slide 3 Objectives, scope | 0:25 | 0:55 | slide + shop pictures |
| 4 | Slide 4 Architecture | 0:35 | 1:30 | diagram |
| 5 | Slide 5 Components, technologies | 0:15 | 1:45 | diagram |
| 6 | Slide 6 Step 1 requirements to cases | 0:20 | 2:05 | 3 pictures |
| 7 | Slide 7 Step 2 scripts | 0:20 | 2:25 | script + locators |
| 8 | Slide 8 Step 3 execute, healing | 0:20 | 2:45 | output + ladder |
| 9 | Slide 9 Healing in detail | 0:25 | 3:10 | 3 pictures |
| 10 | Slide 10 Step 4 failures, report, dashboard | 0:20 | 3:30 | 3 pictures |
| 11 | Slide 11 Results healing, classification | 0:35 | 4:05 | 2 charts |
| 12 | Slide 12 Results generation, defect and fix | 0:40 | 4:45 | before/after + chart |
| 13 | Slide 13 Objectives, testing, limits | 0:30 | 5:15 | tables |
| 14 | Slide 14 Summary, learned, next | 0:40 | 5:55 | columns |
| 15 | Slide 15 References | 0:05 | 6:00 | slide, then switch to terminal |
| 16 | D1 Setup and environment | 0:25 | 6:25 | terminal |
| 17 | D2 The input | 0:10 | 6:35 | editor |
| 18 | D3 Analyze | 0:40 | 7:15 | terminal + code |
| 19 | D4 Generate, human gate | 0:40 | 7:55 | terminal + code |
| 20 | D5 Script, execute, diagnose (before) | 1:00 | 8:55 | terminal |
| 21 | D6 A script drives the browser | 0:25 | 9:20 | browser + terminal |
| 22 | D7 The fix and the run after it | 1:10 | 10:30 | code + terminal |
| 23 | D8 Report and dashboard | 0:40 | 11:10 | browser |
| 24 | D9 The healer and its refusal | 0:40 | 11:50 | terminal + code |
| 25 | D10 Approval, version 2 | 0:25 | 12:15 | terminal + code |
| 26 | D11 The database | 0:30 | 12:45 | terminal |
| 27 | D12 One live AI call (optional, see below) | 0:35 | 13:20 | terminal |
| 28 | D13 Closing summary | 0:45 | 14:05 | terminal or slide |

If you run long, cut slide 13 to 20 s and D12 first. If you run short, add the one-command run (`aitaf run`, runbook part 6) after D8. Stay under 14:30 so there is margin below the 15-minute limit.

## Part A: the slides (6:00)

### Slide 1 (0:05)
"Hello. This is my capstone project, an AI-powered test automation framework."

### Slide 2 (0:25)
"Teams spend a lot of time on test automation: reading requirements, writing tests and scripts, repairing scripts when a page changes, and working out why tests failed. Language models can help, but their output can be wrong. My project, AITAF, asks whether AI can speed this up while a person stays in control and every claim is measured."

### Slide 3 (0:25)
"I set eight measurable objectives before building: coverage, executability, healing, classification, speed, quality, authoring effort and security controls. The application under test is this small practice shop on my computer, five pages from login to order confirmation. It is a prototype, not tested on client systems."

### Slide 4 (0:35)
"Requirement text enters the Requirement Analyzer. Before anything reaches the model it passes the masking and validation layer and one LLM gateway, which can fall back to a built-in mock. The Test Case Generator and the Script Generator write the tests, with an approval gate between them. The Execution Engine runs them in a browser and works with the Self-Healing Engine. The Failure Analyzer, the Reporting Engine and the Dashboard follow. Everything is stored in one SQLite database with an audit log."

### Slide 5 (0:15)
"Each component does one job and depends only on the shared core, and an automated check enforces that. The stack is Python, Playwright, PyTest, SQLite and the OpenAI API, with a mock provider so runs are repeatable and free."

### Slide 6 (0:20)
"Step one: plain-English requirements in; each gets an id, a risk rating and a quality check, and the vague one is flagged. Three cases are written for each accepted requirement, all Pending until a person approves. You will see this live in a moment."

### Slide 7 (0:20)
"Step two: each approved case becomes a Playwright script. On the right are the locators: one primary and several fallbacks. The generator may only use elements it has seen on the saved pages, and every file is checked statically before it is saved."

### Slide 8 (0:20)
"Step three: the engine runs the scripts. I changed the shop's password field on purpose. The healer proposed a new locator, the tests re-ran, fifteen passed and six still failed. I will show why in the demo."

### Slide 9 (0:25)
"The healer on its own: a changed id is repaired by similarity with a confidence of 0.92. Asked for an add button on the cart page, it finds a remove button and refuses, because remove is the opposite of add. The repair is only a proposal; a person approves it and the stored locator moves to version 2."

### Slide 10 (0:20)
"Step four: the Failure Analyzer gives each failure a category, a cause and a cluster; all six here share one cluster. The report and the dashboard turn the stored runs into pages anyone can read."

### Slide 11 (0:35)
"Results. I broke 37 locators on purpose: the healer repaired 32, every repair was correct, and all ten wrong-answer controls were refused. For classification I labelled failures before the tool saw them: 66 percent with the first rules, 88 percent after tuning on the same failures, which I do not claim, and 80.7 percent on 57 new failures, the fair figure."

### Slide 12 (0:40)
"Script executability was my weakest result: 38.9 percent with the mock and 33.3 with a live model, against a target of 80. I grouped the failures and found one cause: the script opens the cart, then looks for the add button, which is on the product page. The generator now knows where links lead and checks the steps page by page. Executability rose to 83.3 percent with the mock and 55.2 with a live model. Same cases, so these are development results, and the target is met only by the mock."

### Slide 13 (0:30)
"Objectives: five of the first six were met, security controls were met, authoring time is [as measured, or not measured], and executability is met only by the mock. I tested at four levels. All 1,509 tests pass, five runs gave identical results, and the parallel speed-up missed its target. Twelve defects were found and fixed. The limits: one tester, a practice shop, mostly a mock AI."

### Slide 14 (0:40)
"Innovation: the AI drafts and a person decides; output is masked, validated and approved, and the healer refuses opposite repairs. Optimization: one cause behind most failed scripts was found and fixed, which more than doubled executability with the mock, and rules run before models. Value: every test traces to its requirement and every decision is logged. I learned to measure first and fix second. Next: learn where forms lead, test a second application, add independent testers."

### Slide 15 (0:05)
Show for a few seconds, say nothing, then switch to the terminal.

## Part B: the live demo (8:05)

### Before you record

1. Open the repository folder (`UoP_Capston_Project_dilip`) in VS Code and in two PowerShell terminals; activate the environment in both: `.\.venv\Scripts\Activate.ps1`.
2. `python scripts/demo_preflight.py` (must say "ready to record"), then `.\scripts\demo_reset.ps1`.
3. Terminal B (leave running): `python -m aitaf.sampleapp serve --open-login --port 8792 --mutation M-password-id --mutation M-password-class --mutation M-password-xpath`. Terminal A is where you type.
4. Terminal font 16 or larger; hide bookmarks, user name and personal folders.
5. For D12 only: the key must already be in the terminal's environment as `OPENAI_API_KEY` before you press record (set it from your own secure source, for example a user-level Windows environment variable, then open a new terminal). Never type or show the key on camera and never put it in a file.

### D1 Setup and environment (0:25) [rubric B.1]
**Type:** `python scripts/demo_preflight.py`
**You see:** seven OK lines and "ready to record".
**Highlight in the editor:** `README.md` (the install lines) and `pyproject.toml` (Python 3.12, dependencies).
**Say:** "Now the demo. Setup: a Windows laptop, Python 3.12 in a virtual environment, installed with pip from the repository. The tool is a command-line program that drives Chromium through Playwright, runs tests with PyTest and keeps all data in one local SQLite file. The AI is a built-in mock, so nothing leaves this computer and nothing costs money; I will show one live model call at the end. The application under test is the practice shop in the other terminal, with its password field changed on purpose."

### D2 The input (0:10)
**Show:** open `data/requirements/demo_requirements.md`.
**Say:** "These are the eight requirements. The last one, 'the checkout should be fast', is vague on purpose."

### D3 Analyze (0:40) [key workflow, algorithm execution]
**Type:** `python -m aitaf analyze --input data/requirements/demo_requirements.md --db reports/demo/steps.db`
**You see:** `7 ready, 1 flagged, 0 rejected`; the flagged one lists "vague wording: 'fast'".
**Highlight (while it runs or right after):**
- `src/aitaf/analyzer/analyzer.py` lines 72 to 90, the two rule functions `_rule_risk` and `_ambiguity_flags`: "plain rules, no model needed for these".
- `src/aitaf/analyzer/analyzer.py` lines 144 to 171, `_analyze_one`: the order of steps for one requirement.
- `src/aitaf/core/masking/validation.py` lines 27 to 61, the injection rules and `find_injection`: "text that tries to give the model orders is rejected before any call".
**Say:** "Analyze reads each sentence and gives it an id and a risk rating from simple rules, and checks quality. 'Fast' has no measurable limit, so that requirement is flagged and gets no test. Before any model sees the text, this code screens for prompt injection and masks sensitive data."

### D4 Generate and the human gate (0:40) [key workflow, database write]
**Type:**
```
python -m aitaf generate --db reports/demo/steps.db
python -m aitaf review --db reports/demo/steps.db --approve TC-EAE9074F-01
```
Then the approval loop for the rest (runbook part 4.3, two lines; paste it ready).
**You see:** `21 test cases`, three kinds per requirement, and the skipped vague one; `TC-EAE9074F-01 -> Approved`.
**Highlight:**
- `src/aitaf/generator/generator.py` lines 123 to 159 (`_generate`) and 243 to 259 (`_coverage_gaps`): "it checks that each requirement has a normal, an invalid and a boundary case".
- `src/aitaf/generator/review.py` lines 17 to 32: `set_review_status` and `cases_for_scripting`: "only Approved cases are ever scripted".
**Say:** "Generate writes three cases per accepted requirement: normal, invalid input and boundary, with synthetic data. All start as Pending. This function is the gate: only approved cases go on. I approve one by hand and the rest with a loop; in real use someone reads them. Each decision is a row in the database and in the audit log."

### D5 Script, execute, diagnose: the first version (1:00) [backend processes]
**Type:**
```
python -m aitaf script --db reports/demo/steps.db --out-dir reports/demo/before/scripts --base-url http://127.0.0.1:8792 --pages data/dom/shop --no-page-flow
python -m aitaf execute --scripts reports/demo/before/scripts --base-url http://127.0.0.1:8792 --db reports/demo/steps.db --evidence reports/demo/before/runs --heal --baseline data/dom/shop
python -m aitaf diagnose --db reports/demo/steps.db --evidence reports/demo/before/runs
```
**You see:** 21 scripts written; `15 passed, 6 failed` and the healing line (7 requests, 1 repair proposed); `6 failures analysed in 1 cluster(s)`.
**Highlight:**
- Open one generated script, `reports/demo/before/scripts/tests/test_tc_5372a273_01.py`, and `.../locators.py`: "elements by name; the locator is stored once".
- `src/aitaf/execution/runner.py` lines 342 to 407 (`_heal`): "when a test fails on a locator, ask the healer, patch a temporary copy, re-run".
- `src/aitaf/diagnosis/analyzer.py` lines 81 to 124 (`_analyse_one`): "rules first; a model only if the rules cannot decide".
**Say:** "I generate the scripts the way the first version did, with the page-flow switch off, so you can see a real failure. The engine runs them in Chromium. The password field is changed, so first attempts fail; the healer proposes a new locator and the engine re-runs on a patched copy. Fifteen pass, six fail. The Failure Analyzer puts all six in one cluster: one problem."
(Talk over the run; cut the pause when editing.)

**Pause and prepare D6 off camera:**
```
Copy-Item reports\demo\before\scripts reports\demo\one -Recurse
Get-ChildItem reports\demo\one\tests\test_*.py | Where-Object { $_.Name -ne 'test_tc_5372a273_01.py' } | Remove-Item
```
In a third terminal start an unchanged shop: `python -m aitaf.sampleapp serve --open-login --port 8793`. Terminal on the left half of the screen; be ready to place the browser on the right half.

### D6 A script drives the browser (0:25) [rubric B.2: interacting with the user interface]
**Type:** `python -m aitaf execute --scripts reports/demo/one --base-url http://127.0.0.1:8793 --db reports/demo/one.db --evidence reports/demo/oneruns --headed --slow-mo-ms 500 --timeout-ms 3000`
**You see:** Chromium opens: the login form fills, Log in is pressed, the products appear, the cart link is clicked, "Your cart is empty", then after three seconds `FAILED TC-5372A273-01`.
**Say:** "Here is one failing test in a visible browser, slowly. It logs in, opens the cart, which is empty, then looks for the add button, which is not there. That is the whole defect."

### D7 The fix and the run after it (1:10) [algorithm execution, results]
**Show first (code, 0:30):** `src/aitaf/scriptgen/catalogue.py` lines 206 to 245 (`_check_flow`); also line 156 (`render_block`) and the saved page `data/dom/shop/products.html`.
**Say:** "The generator is now shown where each link and form leads. This check walks the plan step by step: it must start with an open step, and a step on a page the plan has already left is rejected. The plan that looked for the add button on the cart page is now refused and the model, or the mock, is asked again."
**Type:**
```
python -m aitaf script --db reports/demo/steps.db --out-dir reports/demo/steps/scripts --base-url http://127.0.0.1:8792 --pages data/dom/shop
python -m aitaf execute --scripts reports/demo/steps/scripts --base-url http://127.0.0.1:8792 --db reports/demo/steps.db --evidence reports/demo/steps/runs --heal --baseline data/dom/shop
```
**You see:** `21 scripts written ... 0 rejected`; `21 passed, 0 failed`; `healing: 1 request(s), 1 repair(s) proposed`.
**Say:** "Same requirements, same changed shop: now all 21 pass. The healer is asked once, because one repair of the password field serves every test. This is the improvement from 38.9 to 83.3 percent executability with the mock; with a live model it is 55.2, so I do not claim the target there."

### D8 Report and dashboard (0:40) [displaying results]
**Type:**
```
python -m aitaf report --db reports/demo/steps.db --evidence reports/demo/steps/runs
Invoke-Item (Get-ChildItem reports\demo\steps\runs\*\report.html | Select-Object -First 1)
python -m aitaf dashboard --db reports/demo/steps.db --out reports/demo/steps/dashboard
Invoke-Item reports\demo\steps\dashboard\dashboard.html
```
**You see:** the report (21 passed, metrics each with its basis, the healing event, test to requirement trace); the dashboard with two runs (pass rate 71.4% then 100%) and the note that a trend needs three runs.
**Highlight (0:05):** `src/aitaf/dashboard/data.py` lines 49 to 81 (`collect`): "reads stored runs from the database, nothing is typed in".
**Say:** "The report shows results, metrics with their bases, the healing event and the trace from each test to its requirement. The dashboard reads every stored run: the run with failures, then the run after the fix, and it says plainly that a trend needs at least three runs."

### D9 The healer and its refusal (0:40) [algorithm execution]
**Type:**
```
python -m aitaf heal --before data/dom/shop/products.html --after data/dom/shop/cart.html --primary id=add-backpack --name add_backpack --action click --error LookupError --message "no locator strategy matched"
```
**You see:** `rejected ... intent mismatch: expected 'add', found 'remove'` and `NOT HEALED`.
**Highlight:**
- `src/aitaf/healing/engine.py` lines 156 to 165 (`_ladder`): fallbacks, similarity, optional model.
- `src/aitaf/healing/validate.py` lines 49 to 62 (`_intent_conflict`) and 111 to 137 (`validate_candidate`).
**Say:** "The healer on its own. Asked for an add button on the cart page, it finds a remove button with a similar id. This rule, the intent guard, refuses it because the action is the opposite. I added it after the evaluation showed one wrong repair; with it all ten wrong-answer controls were refused."

### D10 Approval, version 2 (0:25) [database write]
**Type:**
```
python -m aitaf approve-heal --db reports/demo/steps.db
python -m aitaf approve-heal --db reports/demo/steps.db --event <EVENT_ID> --scripts reports/demo/steps/scripts
```
**You see:** one proposed repair for `shop.password`, confidence 0.62; then `shop.password is now version 2` and `scripts updated`.
**Highlight:** `src/aitaf/healing/approval.py` lines 25 to 55 (`update_locator_from_event`).
**Say:** "The real proposal from the run is for the password field, confidence 0.62. It waits for a person. I approve it and the stored locator becomes version 2. Nothing is changed silently."

### D11 The database (0:30) [database read]
**Type:**
```
python scripts/demo_db_summary.py reports/demo/steps.db
python scripts/demo_db_summary.py reports/demo/steps.db --table healing_events --limit 3
```
**You see:** row counts for requirements, test cases, scripts, locators, results, healing events, failure analyses, audit and metrics; then rows of the healing events.
**Highlight:** `src/aitaf/core/storage/sqlite.py` lines 193 to 199 (`_write`) and 407 to 418 (`add_healing_event`, `list_healing_events`).
**Say:** "Everything is in one SQLite file. Every write goes through this one repository class, and every report and chart reads from these tables, so any number can be traced to rows."

### D12 One live AI call (0:35, optional) [backend: API call]
Use a throw-away database so the demo database is untouched. The key must already be in the terminal's environment (see "Before you record").
**Type:**
```
$env:LLM_PROVIDER = "openai"; $env:LLM_CACHE_DIR = "reports/live/cache"; $env:LLM_CALL_CAP = "50"
$env:LLM_PRICE_IN_PER_1K = "0.00015"; $env:LLM_PRICE_OUT_PER_1K = "0.0006"
python -m aitaf analyze --input data/requirements/demo_requirements.md --db reports/live/live.db
python scripts/demo_db_summary.py reports/live/live.db --table llm_audit --limit 4
python -m aitaf metrics --db reports/live/live.db
```
**You see:** the line "AI-generated output from gpt-4o-mini via OpenAI ...", 7 ready and 1 flagged again; audit rows with provider openai, status ok, mock 0; the metrics table with 8 calls, about 2,700 tokens in, 600 out, and the cost in cents.
**Highlight:** `src/aitaf/core/llm/gateway.py` lines 56 to 79 (`complete`) and 93 to 116 (`_audit`).
**Say:** "The same analysis with a real model through the one gateway. Every call is logged with its tokens and cost, there is a hard cap on calls, and a repeat run is served from a cache for free. The model agrees with the mock on all eight requirements. This costs a fraction of a cent."
If the network or key fails, skip the step; the gateway falls back to the mock and says so. Clear the variables afterwards: `Remove-Item Env:LLM_PROVIDER, Env:OPENAI_API_KEY`.

### D13 Closing summary (0:45) [rubric B.3: strengths, design choices, recap, stability, performance, real-world fit]
**Show:** the terminal, or `docs/project-management/TEST_SUMMARY_REPORT.md`.
**Say:** "In a few minutes this went from eight plain-English requirements to 21 tested scripts, failure explanations, a report and a dashboard, with a person approving the cases and the repair. Strengths: the AI drafts and a person decides; every output is masked, validated and logged. Design choices: rules run before models, one gateway, one database, a mock for repeatable runs. I found why most scripts failed and fixed it. Stability: 1,509 tests pass and five runs gave identical results. Performance: report in 3.5 seconds, dashboard in 4.3, but the parallel speed-up of 1.78 times missed its target of 2.5. Real world: it is a prototype on a practice shop with one tester, and live-model executability is 55 percent, so it needs a person in the loop. Thank you."

## Highlight map (all in the repository folder)

| Step | File | Lines | What to point at |
|---|---|---|---|
| D3 | `src/aitaf/analyzer/analyzer.py` | 72 to 90, 144 to 171 | risk and vagueness rules; per-requirement steps |
| D3 | `src/aitaf/core/masking/validation.py` | 27 to 61 | injection rules, `find_injection` |
| D4 | `src/aitaf/generator/generator.py` | 123 to 159, 243 to 259 | generate, coverage check |
| D4 | `src/aitaf/generator/review.py` | 17 to 32 | approval gate |
| D5 | `src/aitaf/execution/runner.py` | 342 to 407 | heal and re-run |
| D5 | `src/aitaf/diagnosis/analyzer.py` | 81 to 124 | rules first, model second |
| D7 | `src/aitaf/scriptgen/catalogue.py` | 156 to 181, 206 to 245 | where links lead; flow check |
| D8 | `src/aitaf/dashboard/data.py` | 49 to 81 | data read from the database |
| D9 | `src/aitaf/healing/engine.py` | 156 to 165 | the ladder |
| D9 | `src/aitaf/healing/validate.py` | 49 to 62, 111 to 137 | intent guard |
| D10 | `src/aitaf/healing/approval.py` | 25 to 55 | version 2 |
| D11 | `src/aitaf/core/storage/sqlite.py` | 193 to 199, 407 to 418 | one write path |
| D12 | `src/aitaf/core/llm/gateway.py` | 56 to 79, 93 to 116 | call, cache, audit |

Line numbers are from the current `develop` branch; if you edit these files, re-check them first.

## Checklist before you press record

1. Slides exported; both terminals ready; shop running with the changed password field; `reports\demo` empty.
2. Terminal font 16 or larger; no bookmarks, user name or personal folders visible.
3. Timer visible to you (not on the recording). Rehearse the slides alone (6:00) and the demo alone (8:05); the total must stay under 15:00.
4. If a command fails on camera, stop, run `.\scripts\demo_reset.ps1`, and record that step again; cut the mistake in editing.
5. Review every "Say" paragraph and reword it; the numbers come from `docs/report-kit/REPORT_ASSEMBLY_KIT.md` section 3.
