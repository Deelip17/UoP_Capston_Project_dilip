# Unit 8 video script: 15 slides, then the live demo (14 minutes 5 seconds)

*AI-assisted draft. Say it in your own words; keep the numbers. The sentences are short on purpose, so you can read them aloud without stumbling. Slides are in `UNIT8_PRESENTATION_PLAN.md`; the commands are explained in `docs/user-guide/DEMO_RUNBOOK.md`. Rule of thumb: about 2 spoken words per second.*

## How the demo was checked

Every command in Part B was run in order on a clean folder, with the browser visible (`--headed`), by `scripts/demo_rehearsal.ps1`. All 20 checks passed, and the results are the ones written below. Run the same rehearsal on your laptop before you record (see "Before you record"). If it passes there, the recording will behave the same way.

## Why the time is split 6:00 and 8:05

The rubric allows 10 to 15 minutes in total and at most 15 slides. Fifteen slides plus a 10-minute demo would be about 18 minutes. So the slides get 6:00 (about 24 seconds each) and the demo gets 8:05.

**The two long runs.** With the browser visible, the 21 tests take about 2.5 minutes each time (before the fix and after it). That is too long for the video as it is. Record them in full, then cut in editing: keep the first 25 seconds (the browser visibly working), then jump to the result lines. Details are in steps D5 and D7. The finished video should be 14:05 or less.

## Run of show (the finished video)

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
| 20 | D5 Script, execute (browser visible), diagnose | 1:00 | 8:55 | terminal + Chromium |
| 21 | D6 One test, slowly | 0:25 | 9:20 | Chromium + terminal |
| 22 | D7 The fix and the run after it | 1:10 | 10:30 | code + terminal + Chromium |
| 23 | D8 Report and dashboard | 0:40 | 11:10 | browser |
| 24 | D9 The healer says no | 0:40 | 11:50 | terminal + code |
| 25 | D10 Approval, version 2 | 0:25 | 12:15 | terminal + code |
| 26 | D11 The database | 0:30 | 12:45 | terminal |
| 27 | D12 One live AI call (optional) | 0:35 | 13:20 | terminal |
| 28 | D13 Closing summary | 0:45 | 14:05 | terminal or slide |

If you run long, shorten slide 13 to 20 s and skip D12 first. If you run short, add the one-command run (`aitaf run`, runbook part 6) after D8. Stay under 14:30.

## Part A: the slides (6:00)

### Slide 1 (0:05)
"Hello. This is my capstone project: a tool that uses AI to help test software."

### Slide 2 (0:25)
"Testing software takes a lot of time. Someone reads the requirements, writes test cases, writes scripts, fixes the scripts when a page changes, and then works out why tests failed. AI can help with all of this, but AI can also be wrong. So my question is simple: can AI make testing faster while a person stays in control, and can I measure the result?"

### Slide 3 (0:25)
"Before building anything, I set eight goals I can measure, for example coverage, healing and security. I test the tool on a small practice shop on my own computer. It has five pages, from login to order confirmation. This is a prototype. I did not test it on any real company system."

### Slide 4 (0:35)
"Here is how it fits together. Requirements go in on the left. They pass a safety layer first, which hides sensitive text and blocks tricks aimed at the AI. Then one gateway talks to the AI, and it can use a built-in fake AI, the mock, so runs are free and repeatable. Next come the test cases, a person's approval, then the scripts. The scripts run in a browser. If a page has changed, the healer proposes a fix. Then failures are explained, and a report and a dashboard are made. Everything is saved in one database."

### Slide 5 (0:15)
"Each part does one job. All of them use the same core. The tools are Python, Playwright, PyTest, SQLite and the OpenAI API."

### Slide 6 (0:20)
"Step one. The tool reads plain-English requirements and rates each one. A vague requirement, like 'the checkout should be fast', is flagged and gets no test. Then it writes three test cases per requirement. They all wait for a person to approve them. You will see this live in a moment."

### Slide 7 (0:20)
"Step two. Each approved test case becomes a Playwright script. On the right are the locators, which are the ways a script finds a button. Each has a main one and backups. The generator may only use elements it has really seen on the saved pages, and every file is checked before it is saved."

### Slide 8 (0:20)
"Step three. The scripts run in the browser. I changed the password field on purpose, so the first attempt failed. The healer proposed a new locator, and the tests ran again. Fifteen passed and six still failed. I will show why in the demo."

### Slide 9 (0:25)
"This is the healer on its own. Top: a changed id is repaired by similarity, with confidence 0.92. Middle: asked for an add button, the healer finds a remove button and says no, because remove is the opposite of add. Right: the repair is only a proposal. A person approves it, and the locator becomes version 2."

### Slide 10 (0:20)
"Step four. The failure analyzer gives each failure a cause and a group. All six failures here have one cause. Then the report and the dashboard turn the saved runs into pages anyone can read."

### Slide 11 (0:35)
"Results. I broke 37 locators on purpose. The healer fixed 32, and every fix was correct. It also refused all ten cases that had no right answer. For classifying failures I labelled them myself first. The first rules scored 66 percent. After I tuned the rules it scored 88 percent, but on the same failures, so I do not claim that. On 57 new failures it scored 80.7 percent. That is the fair number."

### Slide 12 (0:40)
"My weakest result was how many scripts could run. Only 38.9 percent with the mock AI and 33.3 percent with a live AI, against a target of 80. I grouped the failures and found one cause. The script opened the cart and then looked for the add button, which is on the product page. Now the generator knows where each link leads and checks the steps in order. The result went up to 83.3 percent with the mock and 55.2 with a live AI. These are the same test cases, so they are development results. Only the mock reaches the target."

### Slide 13 (0:30)
"Five of the first six objectives were met, and the security controls were met. Authoring time is [as measured, or not measured]. Executability is met only with the mock. All 1,509 tests pass, and five runs gave the same results. The speed-up from parallel runs missed its target. I found and fixed twelve defects. The limits: one tester, one practice shop, and mostly a mock AI."

### Slide 14 (0:40)
"To sum up. What is new: the AI drafts and a person decides, and the healer refuses opposite repairs. What I improved: I found one cause behind most failures and fixed it, which more than doubled how many scripts run with the mock. Why it matters: every test traces back to a requirement, and every decision is logged. What I learned: measure first, fix second, and always check what a small model gives you. Next: learn where forms lead, test a second application, and add independent testers."

### Slide 15 (0:05)
Show for a few seconds, say nothing, then switch to the terminal.

## Part B: the live demo (8:05)

### Before you record

Use **three** PowerShell windows. Every window starts the same way:
```powershell
cd C:\path\to\UoP_Capston_Project_dilip
.\.venv\Scripts\Activate.ps1
```
The prompt must begin with `(.venv)`. If it does not, the commands fail.

1. **Terminal B (the shop). Start it first and leave it running:**
   `python -m aitaf.sampleapp serve --open-login --port 8792 --mutation M-password-id --mutation M-password-class --mutation M-password-xpath`
2. **Terminal A (you type here).** Check that the shop answers. It must print `200`:
   `(Invoke-WebRequest http://127.0.0.1:8792/login -UseBasicParsing).StatusCode`
   If it prints an error, the shop is not running. Every test would then fail in about 25 milliseconds. This is the most common mistake.
3. **Rehearse once, off camera:** `.\scripts\demo_rehearsal.ps1 -Headed` (about 10 minutes). It must end with `ALL 20 CHECKS PASSED`. If a check fails, it tells you which step.
4. **Start clean:** `.\scripts\demo_reset.ps1`, then `python scripts/demo_preflight.py` (it must say "ready to record").
5. Terminal font 16 or larger. Hide bookmarks, your user name and personal folders. Put the terminal on the left half of the screen and leave the right half free for the browser.
6. For D12 only, `OPENAI_API_KEY` must already be set in the terminal's environment before you press record (set it from your own secure source, then open a new terminal). Never type or show the key and never put it in a file.
7. Recording tool: use one that records the whole screen (for example OBS or the Clipchamp screen recorder). Press record only after steps 1 to 5.

### D1 Setup and environment (0:25) [rubric B.1]
**Type:** `python scripts/demo_preflight.py`
**You see:** seven OK lines and "ready to record".
**Highlight in the editor:** `README.md` (the install lines) and `pyproject.toml` (Python 3.12, the dependencies).
**Say:** "Now the demo. First, my setup. This is a Windows laptop with Python 3.12 in a virtual environment. The tool is a command-line program. It drives the Chromium browser with Playwright, runs tests with PyTest, and keeps all its data in one SQLite file. The AI is a built-in mock, so nothing leaves this computer and it costs nothing. At the end I will show one real AI call. The app under test is my practice shop, running in another window, with its password field changed on purpose."

### D2 The input (0:10)
**Show:** open `data/requirements/demo_requirements.md`.
**Say:** "These are the eight requirements. The last one, 'the checkout should be fast', is vague on purpose."

### D3 Analyze (0:40) [key workflow, algorithm]
**Type:** `python -m aitaf analyze --input data/requirements/demo_requirements.md --db reports/demo/steps.db`
**You see:** `7 ready, 1 flagged, 0 rejected`; the flagged one says "vague wording: 'fast'".
**Highlight:**
- `src/aitaf/analyzer/analyzer.py` lines 72 to 90, the two rules `_rule_risk` and `_ambiguity_flags`: "plain rules, no AI needed".
- `src/aitaf/analyzer/analyzer.py` lines 144 to 171, `_analyze_one`: "the steps for one requirement".
- `src/aitaf/core/masking/validation.py` lines 27 to 61, `find_injection`: "text that tries to give the AI orders is rejected".
**Say:** "Analyze reads each sentence. It gives it an id and a risk rating using simple rules, and checks the quality. 'Fast' has no number, so that requirement is flagged and gets no test. Before any AI sees the text, this code hides sensitive data and blocks attempts to give the AI orders."

### D4 Generate and the human gate (0:40) [key workflow, database write]
**Type:**
```
python -m aitaf generate --db reports/demo/steps.db
python -m aitaf review --db reports/demo/steps.db --approve TC-EAE9074F-01
```
Then paste the approval loop (it approves the rest; two lines, from runbook part 4.3):
```
$ids = python -m aitaf review --db reports/demo/steps.db --list | ForEach-Object { ($_ -split '\s+')[0] } | Where-Object { $_ -like 'TC-*' }
foreach ($id in $ids) { python -m aitaf review --db reports/demo/steps.db --approve $id 2>$null | Out-Null }
```
**You see:** `21 test cases`, `1 skipped` (the vague requirement); `TC-EAE9074F-01 -> Approved`. (A grey log line may appear above it; ignore it.)
**Highlight:**
- `src/aitaf/generator/generator.py` lines 123 to 159 (`_generate`) and 243 to 259 (`_coverage_gaps`): "it checks each requirement has a normal, an invalid and a boundary case".
- `src/aitaf/generator/review.py` lines 17 to 32: "only Approved cases are ever scripted".
**Say:** "Generate writes three test cases for each accepted requirement: a normal one, an invalid-input one and a boundary one. All of them start as Pending. This code is the gate. Only approved cases move on. I approve one by hand. I approve the rest with a loop to save time. In real use, a person reads them. Each decision is saved in the database."

### D5 Script, execute, diagnose: the first version (1:00) [backend, UI]
**Type:**
```
python -m aitaf script --db reports/demo/steps.db --out-dir reports/demo/before/scripts --base-url http://127.0.0.1:8792 --pages data/dom/shop --no-page-flow
python -m aitaf execute --scripts reports/demo/before/scripts --base-url http://127.0.0.1:8792 --db reports/demo/steps.db --evidence reports/demo/before/runs --heal --baseline data/dom/shop --headed
python -m aitaf diagnose --db reports/demo/steps.db --evidence reports/demo/before/runs
```
**You see:**
- `21 scripts written (playwright), 0 rejected`.
- A **Chromium window opens by itself** and works through the shop: it logs in, opens pages, clicks buttons. It runs twice (a first attempt, then the healed attempt). This takes about 2.5 minutes. Then: `15 passed, 6 failed` and `healing: 7 request(s), 1 repair(s) proposed (14% of requests)`.
- `6 failures analysed in 1 cluster(s); locator=6; 0 model call(s)`.

**Highlight (while the browser runs, or just after):**
- One generated script: `reports/demo/before/scripts/tests/test_tc_5372a273_01.py`, and `.../locators.py`: "buttons by name; each locator stored once".
- `src/aitaf/execution/runner.py` lines 342 to 407 (`_heal`): "when a test fails on a locator, ask the healer, patch a copy, run again".
- `src/aitaf/diagnosis/analyzer.py` lines 81 to 124 (`_analyse_one`): "rules first; the AI only if rules cannot decide".

**Say (talk while the browser works):** "I make the scripts the way my first version did, with the page-flow check switched off, so you can see a real failure. Now I run them, and this time you can watch the browser. The password field of the shop is changed, so the first attempt fails. The healer proposes a new locator and the tests run again. Fifteen pass and six fail. The failure analyzer puts all six in one group, so there is just one problem to understand."

**Editing:** keep about 25 seconds of the browser, cut the middle, and keep the result lines. The browser run is the proof that the tool really drives the app.

### D6 One test, slowly (0:25) [rubric B.2: user interface]
**Off camera, before this step** (after D5), in Terminal A: `.\scripts\demo_prepare_one_test.ps1`. In Terminal C start the unchanged shop: `python -m aitaf.sampleapp serve --open-login --port 8793`. Put the terminal on the left half of the screen.
**Type:** `python -m aitaf execute --scripts reports/demo/one --base-url http://127.0.0.1:8793 --db reports/demo/one.db --evidence reports/demo/oneruns --headed --slow-mo-ms 500 --timeout-ms 3000`
**You see:** Chromium opens. The login form fills in, Log in is pressed, the products appear, the cart is opened and says "Your cart is empty", and after three seconds: `FAILED TC-5372A273-01`.
**Say:** "Here is one failing test in slow motion. It logs in. It opens the cart, which is empty. Then it looks for the add button, which is not there. That is the whole problem. The script is on the wrong page."

### D7 The fix and the run after it (1:10) [algorithm, results]
**Show the code first (0:30):** `src/aitaf/scriptgen/catalogue.py` lines 206 to 245 (`_check_flow`); also line 156 (`render_block`) and the saved page `data/dom/shop/products.html`.
**Say:** "The generator is now told where every link and form leads. This check follows the plan step by step. The plan must start by opening a page. A step on a page the plan has already left is rejected. So the plan that looked for the add button on the cart page is refused, and the generator must try again."
**Type:**
```
python -m aitaf script --db reports/demo/steps.db --out-dir reports/demo/steps/scripts --base-url http://127.0.0.1:8792 --pages data/dom/shop
python -m aitaf execute --scripts reports/demo/steps/scripts --base-url http://127.0.0.1:8792 --db reports/demo/steps.db --evidence reports/demo/steps/runs --heal --baseline data/dom/shop --headed
```
**You see:** `21 scripts written ... 0 rejected`; the browser works through the shop again (about 2.5 minutes); `21 passed, 0 failed`; `healing: 1 request(s), 1 repair(s) proposed (100% of requests)`.
**Say:** "Same requirements, same changed shop. Now all 21 pass. The healer was asked only once, because one repair of the password field fixes it for every test. With the mock, scripts that can run went from 38.9 to 83.3 percent. With a live AI it is 55.2 percent, so I do not claim the target there."
**Editing:** again keep about 25 seconds of the browser, then the result lines.

### D8 Report and dashboard (0:40) [displaying results]
**Type:**
```
python -m aitaf report --db reports/demo/steps.db --evidence reports/demo/steps/runs
Invoke-Item (Get-ChildItem reports\demo\steps\runs\*\report.html | Select-Object -First 1)
python -m aitaf dashboard --db reports/demo/steps.db --out reports/demo/steps/dashboard
Invoke-Item reports\demo\steps\dashboard\dashboard.html
```
**You see:** the report (21 passed, each metric with its basis, the healing event, each test linked to its requirement); the dashboard with two runs (pass rate 71.4% then 100%) and a note that a trend needs three runs.
**Highlight (0:05):** `src/aitaf/dashboard/data.py` lines 49 to 81 (`collect`): "reads the saved runs from the database; nothing is typed in".
**Say:** "The report shows the results, how each number is calculated, the healing event, and a link from every test back to its requirement. The dashboard reads every saved run: the run with failures, then the run after the fix. It says honestly that a trend needs at least three runs."

### D9 The healer says no (0:40) [algorithm]
**Type:**
```
python -m aitaf heal --before data/dom/shop/products.html --after data/dom/shop/cart.html --primary id=add-backpack --name add_backpack --action click --error LookupError --message "no locator strategy matched"
```
**You see:** `rejected ... intent mismatch: expected 'add', found 'remove'` and `NOT HEALED`.
**Highlight:**
- `src/aitaf/healing/engine.py` lines 156 to 165 (`_ladder`): the steps, cheapest first.
- `src/aitaf/healing/validate.py` lines 49 to 62 (`_intent_conflict`) and 111 to 137 (`validate_candidate`).
**Say:** "Now the healer on its own. I ask it for an add button on the cart page. It finds a remove button with a similar id. This rule, the intent guard, says no, because remove is the opposite of add. I added this rule after the tests showed one wrong repair. After it, all ten wrong-answer cases were refused."

### D10 Approval, version 2 (0:25) [database write]
**Type:**
```
python -m aitaf approve-heal --db reports/demo/steps.db
```
Copy the long id at the start of the `shop.password` line (the id changes on every run), then:
```
python -m aitaf approve-heal --db reports/demo/steps.db --event <PASTE_THE_ID> --scripts reports/demo/steps/scripts
```
**You see:** `shop.password  password -> user-secret  confidence 0.62  waiting`; then `shop.password is now version 2` and `scripts updated`.
**Highlight:** `src/aitaf/healing/approval.py` lines 25 to 55 (`update_locator_from_event`).
**Say:** "The real proposal from the run is for the password field, with confidence 0.62. It waits for a person. I approve it, and the stored locator becomes version 2. Nothing changes without a person's approval."

### D11 The database (0:30) [database read]
**Type:**
```
python scripts/demo_db_summary.py reports/demo/steps.db
python scripts/demo_db_summary.py reports/demo/steps.db --table healing_events --limit 3
```
**You see:** the row count of each table; then rows of healing events.
**Highlight:** `src/aitaf/core/storage/sqlite.py` lines 193 to 199 (`_write`) and 407 to 418 (`add_healing_event`, `list_healing_events`).
**Say:** "Everything is in one SQLite file. Every write goes through this one class. The report and the charts read from these tables, so any number can be traced back to rows."

### D12 One live AI call (0:35, optional) [backend: API call]
Use a throw-away database, so the demo database stays untouched.
**Type:**
```
$env:LLM_PROVIDER = "openai"; $env:LLM_CACHE_DIR = "reports/live/cache"; $env:LLM_CALL_CAP = "50"
$env:LLM_PRICE_IN_PER_1K = "0.00015"; $env:LLM_PRICE_OUT_PER_1K = "0.0006"
python -m aitaf analyze --input data/requirements/demo_requirements.md --db reports/live/live.db
python scripts/demo_db_summary.py reports/live/live.db --table llm_audit --limit 4
python -m aitaf metrics --db reports/live/live.db
```
**You see:** "AI-generated output from gpt-4o-mini via OpenAI ...", 7 ready and 1 flagged again; audit rows with provider openai, status ok, mock 0; the metrics with 8 calls, about 2,700 tokens in and 600 out, and the cost.
**Highlight:** `src/aitaf/core/llm/gateway.py` lines 56 to 79 (`complete`) and 93 to 116 (`_audit`).
**Say:** "Here is the same analysis with a real AI model, through the same gateway. Every call is logged, with its tokens and cost. There is a limit on the number of calls, and a repeat run comes from a cache for free. The real model agrees with the mock on all eight requirements. This costs a fraction of a cent."
If the network or the key fails, skip this step; the gateway falls back to the mock and says so. Afterwards clear the variables: `Remove-Item Env:LLM_PROVIDER, Env:LLM_CACHE_DIR, Env:LLM_CALL_CAP, Env:LLM_PRICE_IN_PER_1K, Env:LLM_PRICE_OUT_PER_1K`.

### D13 Closing summary (0:45) [rubric B.3: strengths, design choices, recap, stability, performance, real-world fit]
**Show:** the terminal, or `docs/project-management/TEST_SUMMARY_REPORT.md`.
**Say:** "In a few minutes, this went from eight plain-English requirements to 21 tested scripts, an explanation of every failure, a report and a dashboard. A person approved the cases and the repair. The strengths: the AI drafts and a person decides, and every output is checked and logged. The design choices: simple rules run before any AI, there is one gateway, one database, and a mock for repeatable runs. I found why most scripts failed and fixed it. On stability, 1,509 tests pass and five runs gave identical results. On performance, the report takes about 2 seconds and the dashboard 3, both under the 5-second limit, but the parallel speed-up of 1.78 times missed its target of 2.5. In the real world, this is a prototype, tested on a practice shop by one person. With a live AI, 55 percent of scripts run, so a person must stay in the loop. Thank you."

## Highlight map (all in the repository folder)

| Step | File | Lines | What to point at |
|---|---|---|---|
| D3 | `src/aitaf/analyzer/analyzer.py` | 72 to 90, 144 to 171 | risk and vagueness rules; steps per requirement |
| D3 | `src/aitaf/core/masking/validation.py` | 27 to 61 | injection rules, `find_injection` |
| D4 | `src/aitaf/generator/generator.py` | 123 to 159, 243 to 259 | generate, coverage check |
| D4 | `src/aitaf/generator/review.py` | 17 to 32 | approval gate |
| D5 | `src/aitaf/execution/runner.py` | 342 to 407 | heal and run again |
| D5 | `src/aitaf/diagnosis/analyzer.py` | 81 to 124 | rules first, AI second |
| D7 | `src/aitaf/scriptgen/catalogue.py` | 156 to 181, 206 to 245 | where links lead; the order check |
| D8 | `src/aitaf/dashboard/data.py` | 49 to 81 | data read from the database |
| D9 | `src/aitaf/healing/engine.py` | 156 to 165 | the ladder |
| D9 | `src/aitaf/healing/validate.py` | 49 to 62, 111 to 137 | intent guard |
| D10 | `src/aitaf/healing/approval.py` | 25 to 55 | version 2 |
| D11 | `src/aitaf/core/storage/sqlite.py` | 193 to 199, 407 to 418 | one write path |
| D12 | `src/aitaf/core/llm/gateway.py` | 56 to 79, 93 to 116 | call, cache, audit |

Line numbers are from the current `main` branch. If you edit these files, check them again first.

## If something goes wrong on camera

| What you see | Cause | Fix |
|---|---|---|
| Every test `FAILED` in about 25 ms, `healing: 0 request(s)` | The shop is not running at port 8792 | Start Terminal B (see "Before you record"), check it prints `200`, run `.\scripts\demo_reset.ps1`, record the step again |
| `python` not found, or `No module named aitaf` | The environment is not active | Run `.\.venv\Scripts\Activate.ps1`; the prompt must show `(.venv)` |
| `Address already in use` | An old shop is still running | Close its window, or press Ctrl+C in it, then start it again |
| The browser does not open | `--headed` is missing from the command | Add `--headed` at the end of the command |
| Numbers differ from this script (for example 14 passed) | A run with `--workers 3` or an old, leftover run folder | Do not use `--workers`; run `.\scripts\demo_reset.ps1` and start again |
| `approve-heal` with `--event` fails | The id was copied wrongly | Copy only the long id at the start of the `shop.password` line |

If a command fails on camera, stop, run `.\scripts\demo_reset.ps1`, and record that step again. Cut the mistake in editing. Resetting means you must repeat the steps before it, so rehearse first.

## Checklist before you press record

1. Slides exported; three terminals ready; shop answering `200` on port 8792; `reports\demo` empty after `.\scripts\demo_reset.ps1`.
2. `.\scripts\demo_rehearsal.ps1 -Headed` ended with `ALL 20 CHECKS PASSED` on this laptop today.
3. Terminal font 16 or larger; no bookmarks, user name or personal folders visible.
4. Timer visible to you (not on the recording). Rehearse the slides alone (6:00) and the demo alone. The finished video must be under 15:00.
5. Reword every "Say" paragraph into your own voice. The numbers come from `docs/report-kit/REPORT_ASSEMBLY_KIT.md` section 3.
