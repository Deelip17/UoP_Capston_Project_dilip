# Demo runbook: run AITAF yourself and explain it

A step-by-step script for the recorded demo (Unit 8, Part B) and for anyone who is new to the tool. Follow the parts in order. Each part says **what to do**, **what you should see**, and **what to say**. The full walk-through takes 12 to 15 minutes; section 12 shows which parts to cut for a 7-minute version.

Everything runs on one computer, against a small practice web shop that ships with the project, using a pretend ("mock") AI. There is no internet use, no API key and no cost.

*AI-assisted; rehearse every part yourself before recording. The numbers in this guide were observed on 1 Dec 2026 and are the same on every run, because the mock AI is deterministic.*

## 1. Words used in this guide (say them the same way every time)

| Word | Plain meaning |
|---|---|
| **Requirement** | A sentence describing what the application must do, for example "the system shall add a product to the cart". |
| **Test case** | A written check for a requirement: steps and the expected result. |
| **Script** | A small program (Playwright, Python) that performs a test case in a real browser. |
| **Locator** | How a script finds a button or field on a page, for example by its id. |
| **Self-healing** | When a locator stops working because the page changed, the tool looks for the likely new one and proposes it. |
| **Human gate** | A point where nothing continues until a person approves. |
| **Mock provider** | A built-in pretend AI that gives fixed answers. It makes the demo repeatable and free. A real AI model (OpenAI) can be switched on instead. |
| **Pipeline** | The chain of steps run by one command: analyze, generate, script, execute, diagnose, report, dashboard. |

## 2. What "the repository folder" means, and where everything is

The **repository folder** is the folder on your computer that holds the whole project. You get it by cloning the GitHub repository (`https://github.com/Deelip17/UoP_Capston_Project_dilip`), and the folder is named `UoP_Capston_Project_dilip`. For example: `C:\Users\<your name>\repos\UoP_Capston_Project_dilip`. You know you are in the right folder when you can see `README.md`, `pyproject.toml`, and the sub-folders `src`, `data`, `docs`, `scripts` and `tests`. Every command in this guide is typed with the terminal opened **in that folder**.

How to open it: in Visual Studio Code choose **File > Open Folder** and select `UoP_Capston_Project_dilip`, then **Terminal > New Terminal**. The terminal starts in that folder. Check with `dir` (you should see `README.md`).

The files you will point at during the demo:

| What | File or folder (inside the repository folder) | Used in part |
|---|---|---|
| The requirements for the demo (the input) | `data/requirements/demo_requirements.md` | 2 |
| The full project requirements (39 functional) | `docs/requirements/FUNCTIONAL_REQUIREMENTS.md` | 2, optional |
| Architecture diagram | `docs/architecture/diagrams/data_flow_overview.png` | 2, optional |
| The practice shop (application under test) | started by command; code in `src/aitaf/sampleapp/` | 3 |
| Everything the demo produces | `reports/demo/` (created by the demo, safe to delete) | 4 to 7 |
| The report for a run | `reports/demo/full_out/runs/<run id>/report.html` | 6 |
| The dashboard and its charts | `reports/demo/full_out/dashboard/dashboard.html` and `charts/` | 6 |
| The measured evaluation results and charts | `evaluation/results/RESULTS.md` and `evaluation/results/charts/` | 6 |
| The test summary (1,466 tests) | `docs/project-management/TEST_SUMMARY_REPORT.md` | 8 |

## 3. Before you start

**First time on a new computer** (once; about 10 minutes): in the repository folder run

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt -r requirements-report.txt
pip install -e . --no-deps
python -m playwright install chromium
```

**Before every take:**

1. Open the repository folder in a terminal (section 2) and activate the environment: `.venv\Scripts\activate`. The prompt now starts with `(.venv)`.
2. Check the machine: `python scripts/demo_preflight.py`. Every line must say OK and the last line must say "ready to record".
3. Start clean: `.\scripts\demo_reset.ps1` (it deletes only `reports\demo`).
4. Screen: terminal font size 16 or larger; short prompt (`function prompt { "PS> " }`); no bookmarks bar; no personal folders, user name or other client windows visible; notifications off.
5. Open in editor tabs, ready to show: `data/requirements/demo_requirements.md`, `docs/requirements/FUNCTIONAL_REQUIREMENTS.md`, `docs/project-management/TEST_SUMMARY_REPORT.md`.
6. Optional, to make the Dashboard show a trend: run the pipeline command of part 5 two extra times off camera before recording (see part 6, "Trend").
7. Do one full dry run without recording.

## 4. Part 1: introduce the tool (about 1 minute)

**Show:** the repository folder in the editor (the file tree on the left).

**Say:** "This is AITAF, an AI-powered test automation framework. Testing a web application by hand means people read requirements, write test cases, write automation scripts, run them, and then spend hours working out why tests failed. AITAF does this as one pipeline of eight components: it reads requirements, writes test cases, writes scripts, runs them in a browser, repairs broken locators with a person's approval, explains failures, and produces a report and a dashboard. Everything is stored in one SQLite database. In this demo I use a practice web shop on this computer and a built-in pretend AI, so every run is repeatable, free and offline. Results from a real AI model are in my evaluation slides."

## 5. Part 2: where the requirements are written (about 2 minutes)

**Show:** open `data/requirements/demo_requirements.md`.

**What you see:** eight sentences under headings Accounts, Catalogue and cart, Checkout. Seven start with "The system shall…". The last one is "The checkout should be fast."

**Say:** "This is the input. These are requirements written the way a customer or business analyst would write them: login with email and password, an error message for wrong credentials, a product list with names and prices, add to cart, remove from cart, a full name required at checkout, and a confirmation message. The last one, 'the checkout should be fast', is deliberately vague. I want to show that the tool does not guess: it flags it instead of inventing a test."

**Optional (30 seconds):** open `docs/requirements/FUNCTIONAL_REQUIREMENTS.md` and say: "The tool itself has 39 functional requirements, each with an acceptance criterion; I used them for the acceptance tests." Optionally show `docs/architecture/diagrams/data_flow_overview.png` and name the stages left to right.

## 6. Part 3: quick tour of the application under test (about 2 minutes)

**Do:** in the terminal run

```
python -m aitaf.sampleapp serve --open-login
```

**You see:** `Demo shop at http://127.0.0.1:8765; log in as demo@example.com / demo-pass` and `Press Ctrl+C to stop it`.

**Do:** open that address in a browser and click through it slowly:
1. **Welcome to the Demo Shop:** type the email `demo@example.com` and password `demo-pass` (with the sign-in switch used here, any text is accepted) and press **Log in**.
2. **Products:** three products, Backpack ($39.00), Desk Lamp ($24.50) and Notebook ($6.90), each with an "Add … to cart" button. Press **Add Backpack to cart**.
3. **View shopping cart** (link at the top): "Your cart" lists the Backpack with a **Remove Backpack** button and **Proceed to checkout**.
4. **Checkout:** type a full name, press **Place order**.
5. **Order complete:** "Thank you for your order" and a **Back to products** link.

**Say:** "This is the application I test: a small web shop with five pages: login, products, cart, checkout and confirmation. It is a local practice application, not a real shop. It also has 37 built-in changes I can switch on, such as renaming a button's id, to simulate a page that changes between releases. The tool never edits this application; it only uses it through the browser."

**Do:** go back to the terminal and press **Ctrl+C** to stop the shop. (The pipeline in part 5 starts its own copy of the shop automatically.)

## 7. Part 4: the human gate (about 2 minutes)

**Do:** run

```
python -m aitaf run --input data/requirements/demo_requirements.md --db reports/demo/gate.db --out-dir reports/demo/gate_out --demo-shop
```

**You see:** `7 ready, 1 flagged, 0 rejected`, then `21 test cases`, one line `SKIPPED … flagged as ambiguous; clarify before generation`, and finally `stopped at the human gate`.

**Say:** "Eight requirements went in. Seven were accepted and produced 21 test cases: for each requirement a normal case, an invalid-input case and a boundary case. The vague one was flagged and skipped. The tool stopped here: nothing is turned into scripts or run until a person approves, because generated tests are AI output."

**Do:** `python -m aitaf review --db reports/demo/gate.db --list` and show the list (all **Pending**). Then approve one: `python -m aitaf review --db reports/demo/gate.db --approve TC-EAE9074F-01` (use an ID from your list).

**You see:** `TC-EAE9074F-01 -> Approved` and a line of JSON text (the audit log; say "every decision is also written to an audit log").

**Say:** "A reviewer approves or rejects cases one at a time. To save time in this demo I will use a shortcut that approves all of them; that is a demonstration option, not a real review."

## 8. Part 5: run the whole pipeline (about 3 minutes)

**Do:** run this single command and keep talking while it runs (it takes 95 to 110 seconds):

```
python -m aitaf run --input data/requirements/demo_requirements.md --db reports/demo/full.db --out-dir reports/demo/full_out --demo-shop --approve-all --heal --mutation M-password-id --mutation M-password-class --mutation M-password-xpath
```

What the options mean (say it once): `--approve-all` is the shortcut approval; `--heal` lets the Self-Healing Engine work during the run; the three `--mutation` options change the password field of the shop so its saved locators stop working.

**Say, as each heading appears in the output:**

| Heading you see | What to say |
|---|---|
| `== analyze` | "Reads the requirements, rates their quality, masks sensitive text and screens for prompt injection." (`7 ready, 1 flagged`) |
| `== generate` | "Writes the 21 test cases. No real personal data: test data is synthetic." |
| `== approval` line | "All approved automatically, the demonstration shortcut." |
| `== script` | "Turns the cases into 21 Playwright scripts. The scripts may only use elements the tool has seen on the page; validation passed for every file." |
| `== execute` | "Runs the scripts in Chromium. I changed the password field, so the saved locator fails. The Self-Healing Engine looks at the page, finds a likely replacement and only proposes it." You see `15 passed, 6 failed` and a `healing:` line: `7 request(s), 1 repair(s) proposed (14% of requests), 15 test(s) passed with a proposed repair applied`. |
| `== diagnose` | "The Failure Analyzer explains the 6 failures: all locator failures in one cluster, each with a cause and a suggested next step." |
| `== report`, `== dashboard` | "Builds the report and the dashboard." Finish: `pipeline finished`. |

**Say at the end:** "Fifteen of 21 scripts passed, but note that the passes depend on one proposed repair that a person has not yet approved. The six failures are real findings, and the tool explains them."

## 9. Part 6: the reports and graphs (about 3 minutes)

**Where they are:** in the repository folder, under `reports\demo\full_out`. **How to open them:**

- The run report (a web page): `Invoke-Item (Get-ChildItem reports\demo\full_out\runs\*\report.html | Select-Object -First 1)`. Or open File Explorer, go to `reports\demo\full_out\runs\<long id>\` and double-click `report.html`.
- The dashboard: `Invoke-Item reports\demo\full_out\dashboard\dashboard.html`.
- The three dashboard charts are also saved as pictures in `reports\demo\full_out\dashboard\charts\`.

**Tour of the report (top to bottom; say one sentence each):**
1. **Summary and Main problem:** "The first lines say what happened and what the biggest problem is: here, locator failures."
2. **Metrics:** "Pass rate 71.4%, requirement coverage 87.5%, script executability, healing repairs proposed, latency and cost. Every metric states how it is calculated, and cost is zero with the mock."
3. **Results:** "One row per test with its status."
4. **Failure analysis:** "For each failure the category, the cause, a screenshot of the page when it failed, and a log excerpt."
5. **Healing events:** "The repair that was proposed, with its confidence. It says 'needs approval'."
6. **Traceability:** "Each test is linked to its requirement and script, so I can prove every requirement was checked."
7. **Notes and limits:** "The report says what it does not show."

**Tour of the dashboard:** "The dashboard reads every run stored in the database. Top: tiles for the latest run. Then a table of runs. Then three charts: pass rate over runs, quality metrics over runs (coverage, executability), and cost and latency."

**Trend:** a trend needs at least three runs. With one run the dashboard says so instead of drawing a line (that is intended). To show a trend, run the part 5 command two more times before recording; because the mock AI gives the same answers every time, the lines will be flat. Say so: "flat, because the mock is deterministic".

**Show the measured evaluation (about 1 minute):** open `evaluation/results/RESULTS.md` and the pictures in `evaluation/results/charts/`:
- `healing_by_kind.png`: "In 37 seeded changes the healer repaired 32 correctly (86.5%); ids, classes and xpaths 30 of 30; text rewordings only 2 of 7, because I made the healer refuse a candidate whose visible text changed."
- `classification.png`: "Failure classification agreed with my own labels on 66.0% of the first 50 failures; after I improved the rules, 80.7% on 57 new failures. I report both and I do not call the tuned figure independent."
- `generation.png`: "Script executability: 38.9% with the mock and 33.3% with a live model, against my 80% target. That target was not met, and I say so."

## 10. Part 7: approve a repair, then look at the database (about 2.5 minutes)

**Do:** `python -m aitaf approve-heal --db reports/demo/full.db`

**You see:** `1 proposed locator repair(s)` and a line like `… shop.password  password -> user-secret  confidence 0.62  waiting`. The first word is the **event id**.

**Say:** "The healer proposes a new locator for the password field with a confidence of 0.62. It will not change anything by itself. A person decides."

**Do:** approve it, pasting the event id from your screen:

```
python -m aitaf approve-heal --db reports/demo/full.db --event EVENT_ID --scripts reports/demo/full_out/scripts
```

**You see:** `approved …: shop.password is now version 2` and `scripts updated`.

**Do:** `Select-String "approved locator update" reports\demo\full_out\scripts\locators\*.py`

**Say:** "The stored locator moved to version 2 and the script file records that it was an approved update. During the run the original scripts were never edited; only a copy was patched."

**Backend:** run `python scripts/demo_db_summary.py reports/demo/full.db` and say: "Everything is in one SQLite database: requirements, test cases, scripts, results, healing events, failure analyses, and an audit table with every AI call." Then run `python -m aitaf metrics --db reports/demo/full.db` and say: "Time and cost per component; total cost is zero with the mock."

## 11. Part 8: closing summary (about 1 minute) and the test evidence

**Show:** `docs/project-management/TEST_SUMMARY_REPORT.md`.

**Say:** "Technical strengths: a human gate before anything runs; healing proposes and never applies silently; every metric states its basis; the pipeline is repeatable, five identical runs of 54 tests; 1,466 tests pass at four levels; report and dashboard answer in under 3.5 seconds at the 95th percentile. Honest limits: script executability and parallel speed-up are below target; Selenium scripts were not run in a real browser; I was the only tester; results come from a practice shop and mostly the mock AI. Using it on real systems would need a security and data protection review first. Future work: better prompts to raise executability, a second application to test, and a coverage tile on the dashboard."

## 12. Timing: full version and 7-minute cut

| Part | Full (12 to 15 min) | 7-minute cut |
|---|---|---|
| 1 Introduce | 1 min | 30 s |
| 2 Requirements | 2 min | 45 s (show the file only) |
| 3 App tour | 2 min | 30 s (login, products, cart only) |
| 4 Human gate | 2 min | 60 s |
| 5 Pipeline | 3 min | 2 min (talk over the run, cut the wait in editing) |
| 6 Reports and graphs | 3 min | 90 s (report summary, dashboard, one evaluation chart) |
| 7 Approval and backend | 2.5 min | 60 s (approval only) |
| 8 Closing | 1 min | 45 s |

The video must be 10 to 15 minutes in total including the slides, so choose the cut that fits your slide time.

## 13. If something goes wrong

| Problem | Do |
|---|---|
| Preflight says Chromium does not start | `python -m playwright install chromium`, then run preflight again |
| `ModuleNotFoundError: aitaf` | You are not in the activated environment, or run `pip install -e . --no-deps` in it |
| `README.md` not found when you type `dir` | You are in the wrong folder; open the repository folder (section 2) |
| A command hangs for more than 3 minutes | Ctrl+C, run `.\scripts\demo_reset.ps1`, repeat the part; cut the pause when editing |
| Numbers differ from this guide | Use the exact commands and `data/requirements/demo_requirements.md`; the mock AI is deterministic |
| The shop port is busy | Add `--port 8777` to the `serve` command of part 3 |
| Windows or antivirus asks about network access | The shop binds to 127.0.0.1 (this computer only); allow it or re-record the part |
| JSON log lines appear after `review` or `approve-heal` | Normal audit logging; say "each decision is also written to an audit log" |
| You said something wrong | Pause, restart the sentence, cut the mistake in editing |

## 14. Optional: show a live AI model (a few cents)

Set `LLM_PROVIDER=openai` and `OPENAI_API_KEY` in your own terminal (never in a file in the repository), run the part 5 command once off camera, then show on camera that the same command replays the cached answers at no cost (`LLM_CACHE_DIR`). Say clearly which scenes used a live model. The live results are small, one run each, and not statistically meaningful.
