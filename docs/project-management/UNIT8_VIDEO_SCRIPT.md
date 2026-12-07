# Unit 8 video script: slides, then the live demo (14 minutes 15 seconds)

*AI-assisted draft. Reword every "Say" paragraph into your own voice, keep the numbers, rehearse with a timer. Slides are specified in `UNIT8_PRESENTATION_PLAN.md`; the commands are explained in `docs/user-guide/DEMO_RUNBOOK.md`. Rule of thumb: about 2 spoken words per second.*

## Run of show

| # | Item | Time | Running total | On screen | You do |
|---|---|---|---|---|---|
| 1 | Slide 1 Title | 0:05 | 0:05 | slide | speak |
| 2 | Slide 2 Problem, purpose, overview | 0:30 | 0:35 | slide | speak |
| 3 | Slide 3 Objectives and scope | 0:30 | 1:05 | slide + shop pictures | speak, point at the pictures |
| 4 | Slide 4 Architecture | 0:35 | 1:40 | diagram | point along the arrows |
| 5 | Slide 5 Components, technologies | 0:30 | 2:10 | diagram | speak |
| 6 | Slide 6 Step 1 requirements to approved cases | 0:45 | 2:55 | 3 pictures | point at 1, 2, 3 |
| 7 | Slide 7 Step 2 scripts | 0:40 | 3:35 | script and locators | point left, then right |
| 8 | Slide 8 Step 3 execute and healing | 0:40 | 4:15 | output + ladder | point at attempts=2, 15 / 6 |
| 9 | Slide 9 Healing in detail | 0:45 | 5:00 | 3 pictures | repair, refusal, approval |
| 10 | Slide 10 Step 4 failures, report, dashboard | 0:45 | 5:45 | 3 pictures | point at the three |
| 11 | Slide 11 Results healing, classification | 0:35 | 6:20 | 2 charts | speak |
| 12 | Slide 12 Results generation, defect and fix | 0:40 | 7:00 | before and after + chart | point at the two scripts |
| 13 | Slide 13 Objectives, testing, limits | 0:35 | 7:35 | tables | speak |
| 14 | Slide 14 Summary, learned, next | 0:45 | 8:20 | columns | speak |
| 15 | Slide 15 References | 0:05 | 8:25 | slide | switch to the terminal |
| 16 | D1 Setup and tools | 0:25 | 8:50 | terminal | run preflight |
| 17 | D2 The input | 0:10 | 9:00 | editor | open the requirements file |
| 18 | D3 Analyze, generate, gate | 0:50 | 9:50 | terminal | three commands |
| 19 | D4 Script, execute, diagnose (before) | 1:05 | 10:55 | terminal | three commands |
| 20 | D4b A script drives the browser | 0:25 | 11:20 | browser + terminal | one command |
| 21 | D5 The fix and the run after it | 0:45 | 12:05 | terminal | two commands |
| 22 | D6 Report and dashboard | 0:35 | 12:40 | browser | open two files |
| 23 | D7 Healer: refusal and approval | 0:40 | 13:20 | terminal | three commands |
| 24 | D8 The database | 0:15 | 13:35 | terminal | one command |
| 25 | D9 Closing summary | 0:40 | 14:15 | terminal or slide | speak |

If you run long, shorten slides 11 to 13 and D8 first. If you run short, add the app tour (runbook part 3) after D2.

## Part A: the slides

### Slide 1 (0:05)
"Hello. This is my capstone project, an AI-powered test automation framework."

### Slide 2 (0:30)
"Teams spend a lot of time on test automation: reading requirements, writing test cases and scripts, repairing scripts when a page changes, and working out why tests failed. Language models can help with every step, but their output can be wrong. My project, AITAF, asks one question: can AI speed this up while a person stays in control and every claim is measured? It takes written requirements and produces approved test cases, Playwright scripts, results, failure explanations, a report and a dashboard."

### Slide 3 (0:30)
"I set eight measurable objectives before building: coverage, executability, healing, classification, speed, quality, authoring effort and security controls. The scope is a prototype. The application under test is this small practice shop on my computer, with five pages from login to order confirmation. It is not tested on client systems and it is not a production tool."

### Slide 4 (0:35)
"This is the architecture. Requirement text enters the Requirement Analyzer. Before anything reaches the model it passes the masking and validation layer and the single LLM gateway, which can fall back to a built-in mock. The Test Case Generator and the Script Generator write tests, with an approval gate between them. The Execution Engine runs them in a browser and works with the Self-Healing Engine. The Failure Analyzer, the Reporting Engine and the Dashboard follow. Everything is stored in one SQLite database with an audit log. The dashed boxes are trust boundaries."

### Slide 5 (0:30)
"This is the component view. The command line and the pipeline sit on top, the eight components each do one job, and they depend only on the shared core: models, masking, the LLM gateway and the SQLite store. An automated check enforces that rule on every push. The stack is Python, Playwright, PyTest, SQLite and the OpenAI API, with a mock provider so runs are repeatable and free. The next five slides follow one requirement through the pipeline."

### Slide 6 (0:45)
"Step one. The input is plain-English requirements; the last one, 'the checkout should be fast', is vague on purpose. The analyzer gives each requirement an id and a risk rating, checks its quality, and flags the vague one, which gets no test. The generator writes three cases for each accepted requirement: a normal case, an invalid-input case and a boundary case. They all start as Pending. A person approves or rejects each one, and every decision goes to an audit log."

### Slide 7 (0:40)
"Step two. The Script Generator turns each approved case into a Playwright script. On the left is a real generated script; it refers to elements by name. On the right are the locators: one primary and several fallbacks, by id, class, test hook and visible text. The generator is shown saved pictures of the shop's pages and may only use elements it has seen there; a plan with anything else is rejected. Every file is also checked statically, with no forbidden imports and only the allowed host, before it is saved."

### Slide 8 (0:40)
"Step three. The Execution Engine runs the scripts in Chromium. I changed the password field of the shop on purpose, so every first attempt failed at login. The Self-Healing Engine was asked. It works as a ladder: is this a locator failure at all, try stored fallbacks, compare the page with the original element, optionally ask a model, then validate every candidate. It proposed a new locator and the engine re-ran the tests with a temporary patched copy. Fifteen passed. Six still failed, and I come back to those."

### Slide 9 (0:45)
"Here is the healer on its own. On the top, a changed id is repaired by similarity, with a confidence of 0.92. Below it, the healer is asked for an add button on the cart page. It finds a remove button with a similar id and rejects it, because remove is the opposite of add. That rule, the intent guard, is the code in the middle; I added it after the evaluation showed a wrong repair. The repair is only a proposal. On the right a person approves it, and the stored locator moves to version 2. Nothing is changed silently."

### Slide 10 (0:45)
"Step four. The Failure Analyzer reads the error, the log and the page at the moment of failure, and gives each failure a category, a cause, a next step and a cluster. Here all six share one cluster, so there is one problem to understand, and no model was called. The Reporting Engine turns the run into a web report, in the middle, with the failure analysis, the healing events and a link from every test back to its requirement. The dashboard reads every stored run and shows pass rate, coverage, executability, healing and cost, and says plainly when there are too few runs for a trend."

### Slide 11 (0:35)
"Results. For healing I broke 37 locators on purpose, so I knew the right answer. The healer repaired 32 and every repair was correct; it repaired text rewordings only two times in seven, by design. For classification I labelled failures myself before the tool saw them: 66 percent with the first rules, 88 percent after I tuned them on the same failures, which I do not claim, and 80.7 percent on 57 new failures, the fair figure."

### Slide 12 (0:40)
"Script executability was my weakest result: 38.9 percent with the mock and 33.3 percent with a live model, against 80. I grouped the failures and found one cause. On the left, the script opens the cart and then looks for the add button, which is on the product page. On the right, the fix: the generator now knows where links lead and checks the steps page by page. Executability rose to 83.3 percent with the mock and 55.2 with a live model. Same cases, so development results; the target is met only by the mock."

### Slide 13 (0:35)
"Objectives: five of the first six were met, security controls were met, authoring time is [as measured, or not measured], and executability is met only by the mock after the fix. I tested at four levels, following the course readings on system testing. Every test passes, five runs gave identical results, and parallel speed-up missed its target. Twelve defects were found and fixed. The limits: I tested alone, on a practice shop, mostly with a mock AI."

### Slide 14 (0:45)
"To sum up. Innovation: the AI drafts and a person decides; output is masked, validated and approved, and the healer refuses opposite repairs. Optimization: I found one cause behind most failed scripts and fixed it, which more than doubled executability with the mock; rules run before models; runs are repeatable and almost free. Value: every test traces to its requirement and every decision is logged. I learned to measure first and fix second, and that small-model output needs checks. Next: learn where forms lead, test a second application, and add independent testers."

### Slide 15 (0:05)
Show for a few seconds, say nothing, then switch to the terminal.

## Part B: the live demo (steps D1 to D9)

Before you record: activate the environment in two terminals, run `python scripts/demo_preflight.py`, then `.\scripts\demo_reset.ps1`. Terminal B: `python -m aitaf.sampleapp serve --open-login --port 8792 --mutation M-password-id --mutation M-password-class --mutation M-password-xpath` (leave it running). Terminal A is where you type.

### D1 Setup and tools (0:25)
**Type:** `python scripts/demo_preflight.py`
**You see:** seven OK lines and "ready to record".
**Say:** "Now the demo. I am on a Windows laptop with Python 3.12 in a virtual environment. The tool is a command-line program that drives Chromium through Playwright, runs the tests with PyTest and keeps all data in one local SQLite file. The AI is a built-in mock, so nothing leaves this computer and nothing costs money. The application under test is the practice shop, running in the other terminal with the password field changed on purpose."

### D2 The input (0:10)
**Show:** open `data/requirements/demo_requirements.md` in the editor.
**Say:** "These are the eight requirements I will use. The last one is vague on purpose."

### D3 Analyze, generate, the human gate (0:50)
**Type, one after the other:**
```
python -m aitaf analyze --input data/requirements/demo_requirements.md --db reports/demo/steps.db
python -m aitaf generate --db reports/demo/steps.db
python -m aitaf review --db reports/demo/steps.db --approve TC-EAE9074F-01
```
**You see:** `7 ready, 1 flagged`; `21 test cases` and the skipped vague requirement; `TC-EAE9074F-01 -> Approved`.
**Say:** "Analyze reads and rates the requirements: seven are ready, one is flagged as vague. Generate writes 21 test cases, three per requirement, all Pending. Nothing continues until a person approves, so I approve one by hand. To save time I approve the rest with a loop; in real use someone reads them." Then run the three-line approval loop from the runbook (part 4.3).

### D4 Script, execute and diagnose, the way the first version did it (1:05)
**Type:**
```
python -m aitaf script --db reports/demo/steps.db --out-dir reports/demo/before/scripts --base-url http://127.0.0.1:8792 --pages data/dom/shop --no-page-flow
python -m aitaf execute --scripts reports/demo/before/scripts --base-url http://127.0.0.1:8792 --db reports/demo/steps.db --evidence reports/demo/before/runs --heal --baseline data/dom/shop
python -m aitaf diagnose --db reports/demo/steps.db --evidence reports/demo/before/runs
```
**You see:** 21 scripts written; then `15 passed, 6 failed` and the healing line (7 requests, 1 repair proposed); then `6 failures analysed in 1 cluster(s)`.
**Say:** "I generate the scripts the way the first version of the tool did, with the page-flow switch off, so you can see a real failure. Now I run them in Chromium with healing on. The password field is changed, so every first attempt fails; the healer proposes a new locator and the tests re-run. Fifteen pass and six fail. The Failure Analyzer puts all six in one cluster, so there is one problem to understand." (Talk over the run; cut the pause when editing.)

**Pause the recording here and prepare D4b (off camera):**
```
Copy-Item reports\demo\before\scripts reports\demo\one -Recurse
Get-ChildItem reports\demo\one\tests\test_*.py | Where-Object { $_.Name -ne 'test_tc_5372a273_01.py' } | Remove-Item
```
In a third terminal start an unchanged shop: `python -m aitaf.sampleapp serve --open-login --port 8793`. Put the terminal on the left half of the screen and be ready to move the browser window to the right half. Resume recording.

### D4b A script drives the browser (0:25) (rubric B.2: interacting with the user interface)
**Type:** `python -m aitaf execute --scripts reports/demo/one --base-url http://127.0.0.1:8793 --db reports/demo/one.db --evidence reports/demo/oneruns --headed --slow-mo-ms 500 --timeout-ms 3000`
**You see:** a Chromium window: the login form is filled, Log in is pressed, the product list appears, the cart link is clicked, "Your cart is empty" appears, the test fails after three seconds: `FAILED TC-5372A273-01`.
**Say:** "To see the failure, I run one of these tests in a visible browser, slowly. It logs in, opens the cart, which is empty, and then looks for the add button, which is not there. That is the whole defect."

### D5 The fix and the run after it (0:45)
**Type:**
```
python -m aitaf script --db reports/demo/steps.db --out-dir reports/demo/steps/scripts --base-url http://127.0.0.1:8792 --pages data/dom/shop
python -m aitaf execute --scripts reports/demo/steps/scripts --base-url http://127.0.0.1:8792 --db reports/demo/steps.db --evidence reports/demo/steps/runs --heal --baseline data/dom/shop
```
(The changed shop on port 8792 must still be running in Terminal B.)
**You see:** `21 scripts written ... 0 rejected`, then `21 passed, 0 failed` and `healing: 1 request(s), 1 repair(s) proposed`.
**Say:** "That was the cause of every failure in my evaluation: the script opens the cart, then looks for the add button, which is on the product page. The fix is that the generator now knows where each link leads and checks the steps page by page. I regenerate the scripts and run them again: same requirements, same changed shop, and now all 21 pass. The healer is asked once, because one repair fixes the password field for every test."

### D6 The report and the dashboard (0:35)
**Type:** `python -m aitaf report --db reports/demo/steps.db --evidence reports/demo/steps/runs`, then
`Invoke-Item (Get-ChildItem reports\demo\steps\runs\*\report.html | Select-Object -First 1)` and
`python -m aitaf dashboard --db reports/demo/steps.db --out reports/demo/steps/dashboard`, then `Invoke-Item reports\demo\steps\dashboard\dashboard.html`.
**You see:** the report with 21 passed and the metrics (every metric states how it is calculated); the dashboard with two runs in its table, pass rate 71.4% then 100%, and the note that a trend needs three runs.
**Say:** "The report shows the results, the metrics with their bases, the healing event and the trace from each test to its requirement. The dashboard reads every stored run: here the run with failures and the run after the fix, and it says plainly that a trend needs at least three runs."

### D7 The healer, a refusal and the human gate (0:40)
**Type:**
```
python -m aitaf heal --before data/dom/shop/products.html --after data/dom/shop/cart.html --primary id=add-backpack --name add_backpack --action click --error LookupError --message "no locator strategy matched"
python -m aitaf approve-heal --db reports/demo/steps.db
python -m aitaf approve-heal --db reports/demo/steps.db --event <EVENT_ID> --scripts reports/demo/steps/scripts
```
**You see:** `rejected ... intent mismatch: expected 'add', found 'remove'` and `NOT HEALED`; then one proposed repair for `shop.password` with confidence 0.62; then `shop.password is now version 2` and `scripts updated`.
**Say:** "The healer on its own: asked for an add button on the cart page, it finds a remove button and refuses, because the action is the opposite. The one real proposal from the run is for the password field, with a confidence of 0.62. It waits for a person. I approve it, and the stored locator moves to version 2."

### D8 The database (0:15)
**Type:** `python scripts/demo_db_summary.py reports/demo/steps.db`
**You see:** row counts of the tables: requirements, test cases, scripts, locators, results, healing events, failure analyses, audit records.
**Say:** "Everything is in one SQLite file: requirements, cases, scripts, locators, results, healing events and an audit record of every AI call. Any number in the report can be traced to rows."

### D9 Closing summary (0:40) (rubric B.3: innovation, optimizations, real-world value)
**Show:** the terminal, or `docs/project-management/TEST_SUMMARY_REPORT.md`.
**Say:** "In under two minutes this went from eight plain-English requirements to 21 tested scripts, failure explanations, a report and a dashboard, with a person approving the cases and the repair. Innovation: the AI drafts, a person decides, and the healer refuses opposite repairs. Optimization: I found why most scripts failed and fixed it, and rules run before models. Value: every test traces to its requirement and every decision is logged. Five runs gave identical results, every test passes, and the report and dashboard answer in under five seconds. It is a prototype on a practice shop. Next I would learn where forms lead and add independent testers."

## Checklist before you press record

1. Slides exported; both terminals ready; shop running with the changed password field; `reports\demo` empty.
2. Terminal font 16 or larger; no bookmarks, user name or personal folders visible.
3. Timer visible to you (not on the recording). Rehearse the slides alone (8:25) and the demo alone (5:50).
4. If a command fails on camera, stop, run `.\scripts\demo_reset.ps1`, and record that step again; cut the mistake in editing.
