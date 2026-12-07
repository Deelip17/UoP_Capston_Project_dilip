# Demo runbook: run AITAF yourself and explain it

A step-by-step script for the recorded demo (Unit 8, Part B) and for teaching a new person how the tool works. Each part says **what to do**, **what you should see**, and **what to say**. Everything runs on one computer, against a small practice web shop that ships with the project, using a pretend ("mock") AI: no internet, no API key, no cost.

*AI-assisted; rehearse every part yourself before recording. The numbers in this guide were observed on 3 to 4 Dec 2026 and are the same on every run, because the mock AI is deterministic.*

**Two ways to use this guide**

| Version | Parts | Length |
|---|---|---|
| **Teaching tour** (a new person learns the tool, you can pause and explain) | all parts | about 35 minutes |
| **Video version** (rubric Part B, inside a 10 to 15 minute video that also has slides) | the parts marked **[video]**, see section 14; the exact commands and words are in `docs/project-management/UNIT8_VIDEO_SCRIPT.md` (steps D1 to D9) | about 5 min 45 s |

## 1. Words used in this guide (say them the same way every time)

| Word | Plain meaning |
|---|---|
| **Requirement** | A sentence saying what the application must do, for example "the system shall add a product to the cart". |
| **Test case** | A written check for a requirement: steps and the expected result. |
| **Script** | A small program (Playwright, Python) that performs a test case in a real browser. |
| **Locator** | How a script finds a button or field on a page, for example by its id. |
| **Self-healing** | When a locator stops working because the page changed, the tool looks for the likely new one and proposes it. |
| **Page flow** | Which click opens which page. A script must follow it: after the cart link is clicked, only the cart page's buttons exist. |
| **Human gate** | A point where nothing continues until a person approves. |
| **Mock provider** | A built-in pretend AI that gives fixed answers, so every run is repeatable and free. A real AI model (OpenAI) can be switched on instead. |
| **Pipeline** | The chain of stages: analyze, generate, review, script, execute, diagnose, report, dashboard. |
| **Run** | One execution of a stage or of the whole pipeline; it gets an id and is stored in the database. |

## 2. What "the repository folder" means, and where everything is

The **repository folder** is the folder on your computer that holds the whole project. You get it by cloning the GitHub repository (`https://github.com/Deelip17/UoP_Capston_Project_dilip`); the folder is named `UoP_Capston_Project_dilip`, for example `C:\Users\<your name>\repos\UoP_Capston_Project_dilip`. You are in the right folder when you can see `README.md`, `pyproject.toml` and the sub-folders `src`, `data`, `docs`, `scripts` and `tests`. Every command below is typed in a terminal opened **in that folder**.

How to open it: in Visual Studio Code choose **File > Open Folder** and select `UoP_Capston_Project_dilip`, then **Terminal > New Terminal**. Check with `dir` (you should see `README.md`).

| What | File or folder (inside the repository folder) | Part |
|---|---|---|
| The requirements for the demo (the input) | `data/requirements/demo_requirements.md` | 2 |
| The full project requirements (39 functional) | `docs/requirements/FUNCTIONAL_REQUIREMENTS.md` | 2, optional |
| Architecture diagrams | `docs/architecture/diagrams/` | 1, optional |
| The practice shop (application under test) | started by a command; code in `src/aitaf/sampleapp/` | 3 |
| Saved pictures of the shop's pages, used as the "before" page | `data/dom/shop/` | 4, 8 |
| Everything the demo produces | `reports/demo/` (created by the demo, safe to delete) | 4 to 9 |
| The database | `reports/demo/steps.db` (stage by stage) or `reports/demo/full.db` (one command) | 9 |
| Generated scripts, original behaviour ("before") | `reports/demo/before/scripts/tests/` | 4, 5 |
| Generated scripts, with page flow ("after") | `reports/demo/steps/scripts/tests/` | 5, 8 |
| The report for a run | `reports/demo/before/runs/<run id>/report.html` and `reports/demo/steps/runs/<run id>/report.html` | 7 |
| The dashboard and its charts | `reports/demo/steps/dashboard/dashboard.html` and `charts/` | 7 |
| The measured evaluation results and charts | `evaluation/results/RESULTS.md` and `evaluation/results/charts/` | 7 |
| The test summary | `docs/project-management/TEST_SUMMARY_REPORT.md` | 10 |

## 3. Before you start

**First time on a new computer** (once; about 10 minutes), in the repository folder:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt -r requirements-report.txt
pip install -e . --no-deps
python -m playwright install chromium
```

**Before every take:**
1. Open the repository folder in a terminal and activate the environment: `.venv\Scripts\activate` (the prompt starts with `(.venv)`).
2. Check the machine: `python scripts/demo_preflight.py`. Every line must say OK and the last line "ready to record".
3. Start clean: `.\scripts\demo_reset.ps1` (deletes only `reports\demo`).
4. Screen: terminal font 16 or larger; short prompt (`function prompt { "PS> " }`); no bookmarks bar, personal folders or user name visible; notifications off.
5. Open in editor tabs: `data/requirements/demo_requirements.md`, `docs/requirements/FUNCTIONAL_REQUIREMENTS.md`, `docs/project-management/TEST_SUMMARY_REPORT.md`, `evaluation/results/RESULTS.md`.
6. Two terminals side by side: **Terminal A** for the tool, **Terminal B** for the shop (part 4). Activate the environment in both.
7. Do one full dry run without recording.

## 4. Part 1: introduce the tool (about 1 minute) [video]

**Show:** the repository folder in the editor (file tree); optionally `docs/architecture/diagrams/data_flow_overview.png`. Then in Terminal A run `python scripts/demo_preflight.py` and leave its output on screen while you read the setup list below.

**Say:** "This is AITAF, an AI-powered test automation framework. Testing a web application by hand means people read requirements, write test cases, write automation scripts, run them, and then spend hours working out why tests failed. AITAF does this as one pipeline of eight components: it reads requirements, writes test cases, writes scripts, runs them in a browser, repairs broken locators with a person's approval, explains failures, and produces a report and a dashboard. Everything is stored in one SQLite database. In this demo I use a practice web shop on this computer and a built-in pretend AI, so every run is repeatable, free and offline. Results from a real AI model are in my evaluation slides."

**Setup and tools (say this as the preflight output appears; rubric B.1):** "The environment is a Windows 11 laptop. The tool is a Python 3.12 command-line program installed in a virtual environment from this repository. It drives Chromium through Playwright, runs the generated tests with PyTest, and keeps all data in a local SQLite file. The AI is a deterministic mock provider, so nothing leaves this computer and nothing costs money; a real OpenAI model can be switched on with one setting. The application under test is a small practice web shop that I start locally. The checks you see are: Python version, the installed package and its version, the provider set to mock, the demo input files, and that Chromium starts. All of them say OK, so the machine is ready."

## 5. Part 2: where the requirements are written (about 2 minutes) [video, short]

**Show:** open `data/requirements/demo_requirements.md`.

**You see:** eight sentences under the headings Accounts, Catalogue and cart, Checkout. Seven start with "The system shall…". The last is "The checkout should be fast."

**Say:** "This is the input, written the way a customer or business analyst writes requirements: log in with email and password, an error message for wrong credentials, a product list with names and prices, add to cart, remove from cart, a full name required at checkout, and a confirmation message. The last one, 'the checkout should be fast', is deliberately vague. I want to show that the tool does not guess: it flags it instead of inventing a test."

**Optional (30 seconds):** open `docs/requirements/FUNCTIONAL_REQUIREMENTS.md` and say: "The tool itself has 39 functional requirements, each with an acceptance criterion; I used them for the acceptance tests."

## 6. Part 3: quick tour of the application under test (about 2 minutes) [video, short]

**Do (Terminal B):** `python -m aitaf.sampleapp serve --open-login`

**You see:** `Demo shop at http://127.0.0.1:8765; log in as demo@example.com / demo-pass` and `Press Ctrl+C to stop it`.

**Do:** open that address in a browser and click through it slowly:
1. **Welcome to the Demo Shop:** email `demo@example.com`, password `demo-pass` (with the open-login switch used here, any text is accepted), press **Log in**.
2. **Products:** Backpack ($39.00), Desk Lamp ($24.50) and Notebook ($6.90), each with an "Add … to cart" button. Press **Add Backpack to cart**.
3. **View shopping cart** (link at the top): "Your cart" lists the Backpack with **Remove Backpack** and **Proceed to checkout**.
4. **Checkout:** type a full name, press **Place order**.
5. **Order complete:** "Thank you for your order" and **Back to products**.

**Say:** "This is the application I test: a small shop with five pages: login, products, cart, checkout and confirmation. It is a local practice application, not a real shop. It has 37 built-in changes I can switch on, such as renaming a button's id, to simulate a page that changes between releases. The tool never edits it; it only uses it through the browser. Remember one fact: the add buttons are on the **Products** page, not on the cart page."

**Do:** press **Ctrl+C** in Terminal B to stop the shop.

## 7. Part 4: run the pipeline one stage at a time (about 9 minutes) [video: stages 4.1 to 4.3, 4.5 and 4.6]

Each stage is its own command. Use the same database file for all of them: `reports/demo/steps.db`. First start the shop that will be tested, **with the password field changed**, in Terminal B and leave it running:

```
python -m aitaf.sampleapp serve --open-login --port 8792 --mutation M-password-id --mutation M-password-class --mutation M-password-xpath
```

Say: "I switched on three changes to the password field of the shop, so any saved locator for it will fail. This is how I simulate a page that changed since the tests were written."

### 4.1 analyze: read and rate the requirements

**Do (Terminal A):** `python -m aitaf analyze --input data/requirements/demo_requirements.md --db reports/demo/steps.db`

**Note:** the database file `reports/demo/steps.db` does not exist yet; this command creates it (and any missing folders), and every later stage adds rows to the same file. Check with `dir reports\demo`. If it is not there, your terminal was not opened in the repository folder (section 2).

**You see:** one line per requirement: `READY REQ-… High …` (seven), one `FLAGGED REQ-19FA39BD High` with `- vague wording: 'fast'`, and `summary: 7 ready, 1 flagged, 0 rejected`.

**Say:** "The Requirement Analyzer breaks each sentence into who does what and the expected outcome, gives it an id and a risk rating (High, Medium), and checks quality. 'Fast' is vague wording, so that requirement is flagged and will get no test. It also masks sensitive text and screens for prompt injection before anything goes to a model. The line at the top says the output came from the mock provider and must be reviewed."

### 4.2 generate: write the test cases

**Do:** `python -m aitaf generate --db reports/demo/steps.db`

**You see:** a list of `TC-… M Pending <title>`, then `SKIPPED REQ-19FA39BD: flagged as ambiguous`, then `summary: 21 test cases, 21 scenarios, 1 skipped …` and `all new cases are Pending`.

**Say:** "The Test Case Generator writes three cases for each of the seven accepted requirements: a normal case, an invalid-input case and a boundary case, with synthetic test data and no real personal data. All start as Pending: a person has to approve them."

### 4.3 review: the human gate

**Do:** `python -m aitaf review --db reports/demo/steps.db --list` (all **Pending**). Approve one: `python -m aitaf review --db reports/demo/steps.db --approve TC-EAE9074F-01` (use an ID from your list).

**You see:** `TC-EAE9074F-01 -> Approved` and a line of JSON text (the audit log).

**Say:** "A reviewer approves or rejects cases one at a time; each decision is also written to an audit log. To save time I now approve all the others with a short loop; in real use someone reads them."

**Do (PowerShell):**

```
$ids = python -m aitaf review --db reports/demo/steps.db --list | ForEach-Object { ($_ -split '\s+')[0] } | Where-Object { $_ -like 'TC-*' }
foreach ($id in $ids) { python -m aitaf review --db reports/demo/steps.db --approve $id 2>$null | Out-Null }
python -m aitaf review --db reports/demo/steps.db --list | Select-Object -First 3
```

**You see:** the first three cases now say **Approved** (21 were found and approved).

### 4.4 script: turn approved cases into scripts (first, the way the original version did it)

**Say first:** "Early versions of the Script Generator did not follow which click opens which page. To show you a real failure, and then the fix, I first generate the scripts with the old behaviour, using the switch `--no-page-flow`."

**Do:** `python -m aitaf script --db reports/demo/steps.db --out-dir reports/demo/before/scripts --base-url http://127.0.0.1:8792 --pages data/dom/shop --no-page-flow`

**You see:** 21 lines `SCR-TC-… tests/test_tc_….py` and `summary: 21 scripts written (playwright), 0 rejected, 12 locators, static validation passed for every saved file`.

**Say:** "The Script Generator turns each approved case into a Playwright script. `--pages` gives it the saved pictures of the shop's pages: it may only use elements it has seen there, and a plan with anything else is rejected. Each script is checked statically: no forbidden imports, no hidden network calls, only the allowed host. The 12 locators are stored in the database once, and every script uses them through a page object."

**Show (30 seconds):** open `reports/demo/before/scripts/tests/test_tc_eae9074f_01.py` (a short script), then `reports/demo/before/scripts/locators/shop_locators.py` and say: "each element has a primary locator and fallbacks: id, css class, test hook and visible text".

### 4.5 execute: run the scripts in a browser, with healing

**Do:** `python -m aitaf execute --scripts reports/demo/before/scripts --base-url http://127.0.0.1:8792 --db reports/demo/steps.db --evidence reports/demo/before/runs --heal --baseline data/dom/shop`

**You see:** `run … (playwright headless … healing on)`, one line per test with `PASSED` or `FAILED` and `attempts=2`, `summary: 15 passed, 6 failed`, and `healing: 7 request(s), 1 repair(s) proposed (14% of requests), 15 test(s) passed with a proposed repair applied; events are proposed and need approval`.

**Say:** "The Execution Engine runs the scripts in Chromium. Because I changed the password field, every first attempt failed at login. The Self-Healing Engine was asked, looked at the page, proposed a replacement locator, and the engine re-ran the tests with a temporary patched copy of the scripts. That is why many tests say attempts=2. Fifteen passed. Six still failed, and I will explain why in part 5. The healer only proposes; nothing is saved until a person approves."

**Show the browser on the side (optional, about 60 seconds):** first make a folder that holds one test, then run it with the browser visible. In PowerShell:

```
Copy-Item reports\demo\before\scripts reports\demo\one -Recurse
Get-ChildItem reports\demo\one\tests\test_*.py | Where-Object { $_.Name -ne 'test_tc_5372a273_01.py' } | Remove-Item
```

Stop the changed shop (Ctrl+C in Terminal B) and start an unchanged one: `python -m aitaf.sampleapp serve --open-login --port 8793`. Put the terminal on the left half of the screen (Windows key + Left). Run, and move the browser window that opens to the right half (Windows key + Right):

```
python -m aitaf execute --scripts reports/demo/one --base-url http://127.0.0.1:8793 --db reports/demo/one.db --evidence reports/demo/oneruns --headed --slow-mo-ms 500 --timeout-ms 3000
```

**You see (in the browser, slowly):** the login page is filled in, Log in is pressed, the product list appears, the script clicks the cart link, the page "Your cart is empty" appears, the script looks for an add button, finds none and the test fails after 3 seconds: `FAILED TC-5372A273-01 … attempts=1`.

**Say:** "This is what the script does. Watch the order of its steps: it logs in, then goes to the cart, and only then looks for the Add Backpack button. On the cart page there is no such button. That is the failure." (`--headed` shows the browser; `--slow-mo-ms 500` pauses half a second after every action so people can follow it. The same two options work with `python -m aitaf run`.) Stop that shop afterwards (Ctrl+C) and start the changed shop of the start of part 4 again on port 8792 if you want to run more stages.

### 4.6 diagnose: explain the failures

**Do:** `python -m aitaf diagnose --db reports/demo/steps.db --evidence reports/demo/before/runs`

**You see:** for each failure a block: `TC-… locator conf=0.90 CL-… [rules]` with `cause:`, `next:` and `evidence:`; and `summary: 6 failures analysed in 1 cluster(s); locator=6; 0 model call(s)`.

**Say:** "The Failure Analyzer reads the error, the log, a screenshot and the page at the moment of failure, and gives each failure a category, a cause, a suggested next step and a cluster id. All six share one cluster, so I only need to understand one problem. It used rules, not a model: zero model calls."

### 4.7 report: the report of the run with failures

**Do:** `python -m aitaf report --db reports/demo/steps.db --evidence reports/demo/before/runs`

**You see:** `Tests: 21 (15 passed, 6 failed …)`, `Pass rate: 71.4%`, `Requirement coverage: 87.5%`, `Script executability: 71.4%`, `Healing repairs proposed: 14.3%`, and the files written (`report.html`, `report.md`, `metrics.json`, `metrics.csv`).

**Say:** "The Reporting Engine builds a web report, a Markdown copy and the numbers as JSON and CSV. I open it in part 7. First, why did six tests fail, and how did I fix it?"

## 8. Part 5: why the 6 tests failed, and the fix (about 4 minutes) [video, short]

The report says "The element 'add_backpack' on page 'shop' was not found". These are the tests for two requirements: **add a product to the cart** and **remove a product from the cart** (three cases each).

**Do:** show one failing script: `Get-Content reports\demo\before\scripts\tests\test_tc_5372a273_01.py`. Show its screenshot: `Invoke-Item (Get-ChildItem reports\demo\before\runs\*\*tc_5372a273_01*a2.png | Select-Object -First 1)`.

**You see** the script steps: open the shop, type the username, type the password, click the login button, **click the cart link**, then **click add_backpack**, add_lamp, add_notebook and check that remove_backpack is visible. The screenshot shows the page "Your cart / Your cart is empty / Back to products".

**Explain, in order:**
1. "On the first attempt the test failed at login, because I changed the password field."
2. "The healer proposed a new locator for the password field, the test re-ran, and login worked."
3. "The next step is to click the cart link, which opens the cart page. Then the script looks for the Add Backpack button. But the add buttons are on the Products page. On the cart page there is no such element, so the script stops with 'element not found'."
4. "The remove tests fail for the same reason: the same step order."
5. "So the cause is not a changed locator. The generated script visits the cart before adding a product. The healer was asked, found nothing that looks like an add button on the cart page, and correctly refused to invent one."
6. "The other 15 tests do not need the add button, so they passed."

**Be honest about the analyzer's limit:** "The Failure Analyzer labels this a 'locator' failure because the error says an element was not found. It cannot tell a changed locator from a script on the wrong page, so its suggestion, 'review the proposed locator', points the wrong way. I recorded this as limitation L-012."

**The fix (the story of the defect, D-011):** "This one cause was behind all 33 failures of my 54-case evaluation run: 24 looked for the add button and 9 for the remove button on the wrong page. It is the main reason the script executability objective was missed. I fixed it in four steps. One: the page catalogue now records where a link or form leads. Two: the prompt tells the model that the browser is on one page at a time and must use only that page's elements. Three: a check follows the steps page by page and rejects a plan that uses an element of a page it has left, and it asks the model again with the reason. Four: the mock stand-in follows the same rule."

**Do (Terminal A, shop on port 8792 running):** generate the scripts again, this time with the fix on (the default):

```
python -m aitaf script --db reports/demo/steps.db --out-dir reports/demo/steps/scripts --base-url http://127.0.0.1:8792 --pages data/dom/shop
python -m aitaf execute --scripts reports/demo/steps/scripts --base-url http://127.0.0.1:8792 --db reports/demo/steps.db --evidence reports/demo/steps/runs --heal --baseline data/dom/shop
```

**You see:** `21 scripts written … 0 rejected`, then `summary: 21 passed, 0 failed` and `healing: 1 request(s), 1 repair(s) proposed (100% of requests), 21 test(s) passed with a proposed repair applied`.

**Say:** "Same requirements, same shop, same changed password field. Now all 21 pass. Notice also that the healer was asked once, not seven times: the other six requests were only the wrong-page failures. One proposed repair fixed the password field for every test." Then run `python -m aitaf report --db reports/demo/steps.db --evidence reports/demo/steps/runs` (shows `Pass rate: 100.0%`, `Script executability: 100.0%`) and `python -m aitaf dashboard --db reports/demo/steps.db --out reports/demo/steps/dashboard` (shows `2 run(s) with results` and `the trend needs at least 3 runs`).

**Be honest about how far the fix goes:** "On all 54 cases of my evaluation, the same fix raised script executability from 38.9% to 83.3% with the mock and from 33.3% to 55.2% with a live model. Both figures are on the same requirements I used to find the problem, so they are development-set results, not independent ones, and the 80% target is met only by the mock. The remaining failures need knowledge a snapshot cannot give, such as where a form posts to, and I recorded that as limitation L-013."

## 9. Part 6: the same thing as one command (about 2 minutes)

Everything in part 4 can run as a single command, with an optional shortcut that approves all cases (a demonstration option, not a real review). It takes 95 to 110 seconds and uses the page-flow fix:

```
python -m aitaf run --input data/requirements/demo_requirements.md --db reports/demo/full.db --out-dir reports/demo/full_out --demo-shop --approve-all --heal --mutation M-password-id --mutation M-password-class --mutation M-password-xpath
```

Without `--approve-all` it stops at the human gate. Add `--no-page-flow` to generate scripts the old way, and `--headed --slow-mo-ms 300` to watch the browser through the whole run (slower). The output folders are `reports/demo/full_out/...` instead of `reports/demo/steps/...`.

## 10. Part 7: the reports and graphs (about 5 minutes) [video: report, dashboard, one evaluation chart]

**Where they are:** in the repository folder, under `reports\demo\before` (the run with failures), `reports\demo\steps` (the run after the fix). **How to open them:**

- The run report with failures: `Invoke-Item (Get-ChildItem reports\demo\before\runs\*\report.html | Select-Object -First 1)`; the report after the fix: `Invoke-Item (Get-ChildItem reports\demo\steps\runs\*\report.html | Select-Object -First 1)`. Or in File Explorer open the `runs\<long id>\` folder and double-click `report.html`.
- The dashboard: `Invoke-Item reports\demo\steps\dashboard\dashboard.html`. Its charts are also saved as pictures in `reports\demo\steps\dashboard\charts\`.

**Tour of the report (open the one with failures first; one sentence each):**
1. **Summary and Main problem:** "What happened, and the biggest problem: locator failures."
2. **Metrics:** "Every metric states how it is calculated, see below."
3. **Results:** "One row per test with its status."
4. **Failure analysis:** "For each failure the category, cause, a screenshot of the page when it failed, and a log excerpt."
5. **Healing events:** "The repair proposed, its confidence, and that it needs approval."
6. **Traceability:** "Each test is linked to its requirement and script."
7. **Notes and limits:** "What the report does not show."
Then open the report after the fix: "the same sections, now with no failures."

**The numbers on the two reports, in plain words:**

| Number | Run with failures | Run after the fix | Meaning and how it is calculated |
|---|---|---|---|
| Pass rate | 71.4% | 100.0% | Share of tests that passed: 15 of 21, then 21 of 21 |
| Requirement coverage | 87.5% | 87.5% | Requirements with at least one approved test: 7 of 8; the vague requirement has none, on purpose |
| Script executability | 71.4% | 100.0% | Share of scripts that ran as designed (passed, or failed on an assertion): 15 of 21, then 21 of 21 |
| Healing repairs proposed | 14.3% | 100.0% | Share of healing requests that got a proposed repair, "proposed, not verified": 1 of 7 requests, then 1 of 1 |
| API cost | $0.0000 | $0.0000 | Cost of AI calls; the mock provider is free |

**Say:** "These figures are for this small demo only. The formal evaluation over 54 scripts is below."

**Tour of the dashboard:** "It reads every run in the database. Top: tiles for the latest run. Then a table of runs: here the run with failures and the run after the fix, so you can see the pass rate move from 71 to 100. Then charts: pass rate over runs, quality metrics over runs, and cost and latency." **Trend:** a trend line needs at least three runs; with two the dashboard says so instead of drawing one. To show a trend, run the `execute` command of part 5 once more with `--evidence reports/demo/steps/runs3` before recording. Say: "flat after the fix, because the mock is deterministic".

### The evaluation charts and what their percentages mean [video: one chart]

Open `evaluation/results/RESULTS.md` and the pictures in `evaluation/results/charts/`. These figures come from a separate evaluation, not from this demo run.

**Healing** (`healing_by_kind.png`). Test: I deliberately broke 37 locators on the shop (10 changed ids, 10 changed classes, 10 moved or wrapped elements, 7 reworded texts) and asked the healer to repair each one. I also gave it 10 "control" cases where the element is genuinely not on the page, where the right answer is to refuse.

| Figure | Meaning |
|---|---|
| 86.5% (32/37) repaired | 32 of the 37 broken locators received a proposed repair, and all 32 pointed at the right element (checked against a hidden ground truth). |
| 100% (32/32) precision | Of the repairs it proposed, every one was right. |
| 10/10 controls refused | When the element was truly absent it proposed nothing (after the Unit 7 intent guard; the Unit 6 results file shows 9/10 and one wrong repair, "add backpack" mended to "remove backpack"). |
| Median 0.6 ms | Time of one healing decision, without a browser. |

By kind: ids 10 of 10, classes 10 of 10, wrapped elements 10 of 10, **text rewordings only 2 of 7**, because the healer refuses a candidate whose visible text changed (a deliberate safety rule, L-004).

**Failure classification** (`classification.png`). Test: 50 real failures from the shop, each labelled by me with one of five categories (locator, assertion defect, timing, environment, test data), then compared with what the Failure Analyzer said.

| Figure | Meaning |
|---|---|
| 66.0% (33/50) | The first version of the rules agreed with my label on 33 of 50 failures. |
| 88.0% (44/50) | After I improved the rules on those same failures: **tuned, not independent**, so I do not claim it. |
| 75.4% and 80.7% | On 57 new failures labelled before scoring: first rules 43/57, improved rules 46/57. **80.7% is the fair number.** |
| Precision (locator 100%) | When the tool says "locator", how often it is right. |
| Recall (locator 75%) | Of the real locator failures, how many the tool found. |

**Script generation** (`generation.png`). Test: turn the approved test cases into scripts and run them in Chromium on the unchanged shop. Six bars: three versions of the generator, each with the mock and with a live model.

| Figure | Meaning |
|---|---|
| sg-v1: 0% | Without being shown the pages, the generator's scripts guess elements that do not exist. |
| sg-v2: 38.9% (21/54) mock, 33.3% (8/24) live | With the saved pages as a catalogue, locators are right (100%), but the scripts visit pages in the wrong order. These two are the **published** results. |
| sg-v3: 83.3% (45/54) mock, 55.2% (16/29) live | With the page flow (part 5). **Development-set results**: the fix was built from the failures on the same requirements, so they are not independent. In the live run only 29 of 60 test cases became scripts; the rest were rejected for form errors or step-order errors. One run, a small model. |
| Locator validity 100% | Every locator the generator wrote exists on the real page. |
| Target 80% | Met only by the mock on the development set; **not met** with the live model. |

## 11. Part 8: how the healer works, step by step (about 6 minutes) [video: 8.3 and 8.4]

This shows the Self-Healing Engine on its own, on pictures of pages, without a browser or the full pipeline.

### 8.1 The idea

**Say:** "A script finds a field by a locator. When a developer changes the page, the locator breaks and a test fails, although the application still works. Rewriting locators by hand is slow. The healer works in a ladder, cheapest first. One: is it really a locator failure? An assertion failure is a real defect and is left alone. Two: try the stored fallback locators. Three: compare every element of the new page with the original element's description, using tag, attributes, visible text and neighbours, and take the best match above a threshold. Four, off by default: ask a model with a short, masked list of candidates. Every candidate is then validated: same role, similar text, same context, suitable for the action, and the **intent guard**: it must not mean the opposite (add versus remove, open versus close, and so on). The result is only a proposal." (The picture is `docs/architecture/diagrams/healing_ladder.png`.)

### 8.2 Make a changed page and see exactly what changed

**Do:**

```
python -m aitaf.sampleapp snapshot --out reports/demo/heal/id --mutation M-username-id
Compare-Object (Get-Content data\dom\shop\login.html) (Get-Content reports\demo\heal\id\login.html) | Format-List
```

**You see** two lines: the original `<input id="username" …>` (marked `<=`, before) and the changed `<input id="user-email" …>` (marked `=>`, after). Only the id was renamed.

**Say:** "`data/dom/shop` holds the original pages, the baseline. `snapshot` writes the same pages with one change switched on. A script that looks for `#username` will now fail."

### 8.3 Ask the healer, by kind of change

Each command gives the healer the original page (`--before`), the changed page (`--after`), the stored locator that broke (`--primary`), and the error. Nothing is stored in a run folder, nothing is changed.

**Changed id:**

```
python -m aitaf heal --before data/dom/shop/login.html --after reports/demo/heal/id/login.html --primary id=username --name username --action type --error LookupError --message "no locator strategy matched"
```

**You see:** `baseline: input id="username" type="text" …`, `attempt fallback … no_candidate`, `attempt similarity id=user-email proposed confidence 0.92`, `result: HEALED via id=user-email (confidence 0.92); proposed, awaiting human approval`.

**Say:** "No stored fallback was available, so it went to similarity: the element with the same tag, name, type and placeholder, now with id user-email. Confidence 0.92."

Repeat with the other kinds (create each page first with `snapshot`):

| Kind of change | Switch | Command differences | Expected result |
|---|---|---|---|
| **class renamed** | `--mutation M-username-class` | `--primary css=input.field-username` | HEALED via `id=username`, confidence 0.92 |
| **moved or wrapped** (test hook renamed, new container) | `--mutation M-username-xpath` | `--primary "xpath=//input[@data-qa='login-user']"` | HEALED via `id=username`, confidence **0.75**: lower, because the surroundings changed too |
| **text reworded** | `--mutation M-login_submit-text` | `--primary "text=Log in" --name login_submit --action click` | HEALED via `id=login-button`, confidence 0.88 |

**The refusal, with the intent guard (a control case: the element is truly absent):**

```
python -m aitaf heal --before data/dom/shop/products.html --after data/dom/shop/cart.html --primary id=add-backpack --name add_backpack --action click --error LookupError --message "no locator strategy matched"
```

**You see:** `attempt similarity id=remove-backpack rejected confidence 0.65 [intent mismatch: expected 'add', found 'remove']` and `result: NOT HEALED: no candidate passed validation; the step still fails`.

**Say:** "On the cart page there is a button called Remove Backpack whose id looks like the missing Add Backpack. Before the intent guard, the healer proposed it, which would have made the test click the wrong thing and could hide a defect. Now it is rejected because the action is the opposite. This is why a refusal is a feature."

### 8.4 What the healer changes, and what it never changes

| When | What changes | Where to see it |
|---|---|---|
| During the run | Only a **temporary copy** of the scripts is patched for a re-run. The original scripts and stored locators are never edited. | `reports/demo/steps/runs/<id>/healed_scripts/` |
| After the run | Each attempt is stored as a **healing event**: outcome (proposed, rejected or no candidate), the strategy used, the confidence, and `approved = False`. | `python scripts/demo_db_summary.py reports/demo/steps.db --table healing_events --limit 6` |
| After a person approves | The stored locator moves to **version 2**: the new locator becomes primary and the old one is kept as a fallback. The script's locator file is rewritten with a note. The event shows `approved = True`. | the commands below |

**Do:**

```
python -m aitaf approve-heal --db reports/demo/steps.db
```

**You see:** one line: `… shop.password  password -> user-secret  confidence 0.62  waiting`. The first word is the event id.

```
python -m aitaf approve-heal --db reports/demo/steps.db --event EVENT_ID --scripts reports/demo/steps/scripts
python scripts/demo_db_summary.py reports/demo/steps.db --table locators --limit 3
Get-Content reports\demo\steps\scripts\locators\shop_locators.py -TotalCount 8
```

**You see:** `approved …: shop.password is now version 2` and `scripts updated`; the `locators` table row with version 2 and primary `user-secret`; and the locator file with primary `('id', 'user-secret')` and the old `('id', 'password')` as the first fallback.

**Say:** "Healing never rewrites anything silently. A person looked at the proposal and approved it; the change is versioned and visible. In the evaluation, healing was right in every proposal it made, and it refuses when unsure."

## 12. Part 9: the database (about 3 minutes) [video, short]

**Where it is:** one file, `reports/demo/steps.db` (the one-command run uses `reports/demo/full.db`). It is a SQLite database; no server is needed.

**Do:** `python scripts/demo_db_summary.py reports/demo/steps.db` (row counts) and then look inside the main tables:

```
python scripts/demo_db_summary.py reports/demo/steps.db --table requirements
python scripts/demo_db_summary.py reports/demo/steps.db --table test_cases --limit 4
python scripts/demo_db_summary.py reports/demo/steps.db --table test_results --limit 8
python scripts/demo_db_summary.py reports/demo/steps.db --table healing_events --limit 6
python scripts/demo_db_summary.py reports/demo/steps.db --table failure_analyses --limit 3
python scripts/demo_db_summary.py reports/demo/steps.db --table llm_audit --limit 4
```

| Table | What it holds |
|---|---|
| `runs` | One row per stage run: id, status, which provider |
| `requirements` | The analysed requirements with risk rating and flags |
| `test_cases` | The generated cases and their review status (Pending, Approved) |
| `scripts` | One row per generated script and its validation result, and which prompt version made it (sg-v2 for the "before" scripts, sg-v3 after the fix) |
| `locators` | The stored locators, with a version number (the healer's approvals) |
| `test_results` | One row per executed test: status, attempts, error |
| `healing_events` | Every healing attempt: outcome, strategy, confidence, approved or not |
| `failure_analyses` | The Failure Analyzer's category, cause and cluster for each failure |
| `llm_audit` | Every AI call: component, model, status, whether it was the mock |
| `metric_samples` | Time and cost samples per component |

Then run `python -m aitaf metrics --db reports/demo/steps.db` for time and cost per component.

**Say:** "Everything the tool decides is stored in this one file, so any number in the report can be traced to rows. The audit table records every AI call, and it says mock here because I used the pretend provider."

## 13. Part 10: closing summary (about 1 minute in the teaching tour; 45 s in the video) [video] (rubric B.3: innovation, optimizations, real-world value)

**Show:** `docs/project-management/TEST_SUMMARY_REPORT.md`, or stay on the terminal with the last report open.

**Say, in this order (innovation, optimizations, real-world value; future work only in the last sentence):**

1. **What the demo proved:** "In under two minutes this ran from eight plain-English requirements to 21 tested scripts, an explanation of every failure, a report and a dashboard, with a person approving the test cases and the repair. I also showed a real defect, found by the tool's own failure analysis, and its fix."
2. **Innovation:** "What is new is that the AI drafts and a person decides. Model output is masked, validated and approved before anything runs. The healer proposes repairs, checks them with an intent guard that refuses opposite actions, and a person approves each one. Scripts may only use elements seen on the real pages and must follow the page flow. And the evaluation keeps tuned and independent results apart."
3. **Optimizations and design choices:** "The page-flow check and format repairs raised script executability on my cases from 39 to 83 percent with the mock and from 33 to 55 percent with a live model, same cases, so not independent. Failure analysis uses rules first and a model only when no rule fits: zero model calls here. Two tests with the same broken locator cost one healing request. A cache and a mock provider make runs repeatable and almost free. The report builds in under 2.5 seconds and the dashboard in under 3.5 at the 95th percentile."
4. **Real-world value and stability:** "Every test traces back to its requirement, and every decision is in an audit log, which is what QA audits need. The same run gave identical results five times, and every test passes. It is a prototype tested on a practice shop, mostly with the mock AI; a real pilot would need a security and data protection review first, and I did not measure time saved against manual work."
5. **Last sentence:** "Next I would learn where forms lead, test a second application and add independent testers."

## 14. Timing

| Part | Teaching tour | Video version |
|---|---|---|
| 1 Introduce | 1 min | 25 s |
| 2 Requirements | 2 min | 10 s |
| 3 App tour | 2 min | skip (slide 3 shows the shop) |
| 4 Stages | 9 min | 120 s (4.1 to 4.3 in 55 s; 4.4 script, 4.5 execute talking over the run, 4.6 diagnose in 65 s) |
| 5 Why 6 failed, and the fix | 4 min | 55 s (the cause, the fix, the run after the fix) |
| 6 One command | 2 min | skip |
| 7 Reports, graphs, numbers | 5 min | 35 s (report and dashboard; the charts are on slides 11 and 12) |
| 8 Healer step by step | 6 min | 40 s (8.3 the refusal; 8.4 approval) |
| 9 Database | 3 min | 15 s (counts and the healing table) |
| 10 Closing | 1 min | 45 s (the short version, step D9 of the video script) |

The video demo is 8 min 5 s (steps D1 to D13 in `docs/project-management/UNIT8_VIDEO_SCRIPT.md`, with the code to highlight at each step). With 6 min of slides the video is 14 min 5 s; it must be 10 to 15 minutes in total.

## 15. If something goes wrong

| Problem | Do |
|---|---|
| Preflight says Chromium does not start | `python -m playwright install chromium`, run preflight again |
| `ModuleNotFoundError: aitaf` | You are not in the activated environment, or run `pip install -e . --no-deps` in it |
| `README.md` not found when you type `dir` | You are in the wrong folder; open the repository folder (section 2) |
| A stage hangs for more than 3 minutes | Ctrl+C, run `.\scripts\demo_reset.ps1`, repeat from the start of part 4; cut the pause when editing |
| Everything fails at the first attempt in stage 4.5 | The shop in Terminal B is not running or uses another port; check the address in the command |
| After the fix some scripts still fail | Check that `script` ran **without** `--no-page-flow`, and that `execute` points at `reports/demo/steps/scripts` |
| `execute` says the host is not allowed | The base URL must be `http://127.0.0.1:<port>` (this computer); the allow-list blocks other hosts |
| Numbers differ from this guide | Use the exact commands and `data/requirements/demo_requirements.md`; the mock AI is deterministic |
| The shop port is busy | Use another port, e.g. `--port 8800`, in both the `serve` and the `--base-url` of the later commands |
| Windows or antivirus asks about network access | The shop binds to 127.0.0.1 (this computer only); allow it or re-record the part |
| JSON log lines appear after `review` or `approve-heal` | Normal audit logging; say "each decision is also written to an audit log" |
| You said something wrong | Pause, restart the sentence, cut the mistake in editing |

## 16. Optional: show a live AI model (a few cents)

Set `LLM_PROVIDER=openai` and `OPENAI_API_KEY` in your own terminal (never in a file in the repository), run the stages once off camera, then show on camera that the same commands replay the cached answers at no cost (`LLM_CACHE_DIR`). Say clearly which scenes used a live model. The live results are small, one run each, and not statistically meaningful.
