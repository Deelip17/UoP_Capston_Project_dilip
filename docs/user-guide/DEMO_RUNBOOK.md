# Demo runbook: how to run the demonstration and what to say

For the recorded demo (Unit 8, Part B) and for anyone who wants to see AITAF work end to end in about ten minutes. Everything runs on one machine against the local demo shop with the mock provider: no network, no API key, no cost. Commands are for Windows PowerShell from the repository folder; on Linux or macOS use the same commands with `source .venv/bin/activate`.

*AI-assisted; rehearse every scene yourself before recording. Output numbers below were observed on 1 Dec 2026 and are deterministic with the mock provider; check yours against them.*

## 0. What the demo must prove (rubric Part B)

| Rubric row | What you show | Scene |
|---|---|---|
| B.1 Setup explanation | Environment, tools, the demo shop, mock provider | 1 |
| B.2 Code demo | A key workflow, results, a user interface, backend operations | 2 to 6 |
| B.3 Closing summary | Strengths, design choices, honest limits | 7 |

Target length for the demo part: 6 to 7 minutes (the whole video is 10 to 15 minutes with the slides first).

## 1. Before you record (15 minutes, once)

1. Open the repository folder in a terminal, then activate the environment: `.venv\Scripts\activate`.
2. Check the machine: `python scripts/demo_preflight.py`. Every line must say OK and the last line must say "ready to record". If Chromium fails, run `python -m playwright install chromium`.
3. Start clean: `.\scripts\demo_reset.ps1`.
4. Screen: terminal font size 16 or larger, a short prompt (`function prompt { "PS> " }`), no bookmarks bar, no personal folders or user name visible, notifications off, one browser window open.
5. Close other programs. The demo shop uses a free local port by itself, so nothing else needs to be started.
6. Keep this file open on a second screen or print it.
7. Do a full dry run once without recording. The whole demo should take under 8 minutes.

## 2. The scenes

### Scene 1: setup (about 60 s) rubric B.1

Show: the repository folder, then `python scripts/demo_preflight.py` output.

Say: "AITAF turns written requirements into automated browser tests, runs them, repairs broken locators with a person's approval, explains failures and reports the results. It has eight components in a pipeline, one command line, and one SQLite database. Today I run it on a small demo web shop on this machine with the mock language-model provider, so the run is repeatable, free and offline. The live model results are in the evaluation slides."

Optional (30 s): in a second terminal run `python -m aitaf.sampleapp serve --open-login`, open the printed address in the browser, show login, product list and cart, then stop it with Ctrl+C. Say: "this is the application under test; it has 37 seeded changes I can switch on to simulate a changing page".

### Scene 2: the human gate (about 60 s)

Run:

```
python -m aitaf run --input data/requirements/demo_requirements.md --db reports/demo/gate.db --out-dir reports/demo/gate_out --demo-shop
```

Expected: `summary: 7 ready, 1 flagged, 0 rejected`; then `21 test cases` and one `SKIPPED ... flagged as ambiguous`; then "stopped at the human gate".

Say: "Eight requirements went in. One, 'the checkout should be fast', is flagged as ambiguous and no test is generated for it: the tool does not guess. The other seven produced 21 test cases. Nothing is scripted or run until a person approves, because generated tests are AI output."

Run: `python -m aitaf review --db reports/demo/gate.db --list` and show the Pending list. Then approve one: `python -m aitaf review --db reports/demo/gate.db --approve TC-EAE9074F-01` (use an ID from your list).

Say: "I approve test cases one by one. For the demo I will now use a shortcut that approves all of them; that is a demonstration option, not a review."

### Scene 3: the whole pipeline (about 2 minutes) rubric B.2 workflow

Run (one command; it takes 95 to 110 seconds, so explain each stage as its output scrolls):

```
python -m aitaf run --input data/requirements/demo_requirements.md --db reports/demo/full.db --out-dir reports/demo/full_out --demo-shop --approve-all --heal --mutation M-password-id --mutation M-password-class --mutation M-password-xpath
```

Say, stage by stage:
- **analyze:** "reads the requirements, rates them, masks sensitive text and screens for prompt injection".
- **generate:** "writes test cases: a normal case, an invalid-input case and a boundary case for each requirement".
- **script:** "turns approved cases into Playwright scripts that may use only elements it has seen on the page; 21 scripts, static validation passed".
- **execute:** "runs them in Chromium. I switched on three changes to the password field, so the saved locators fail. The Self-Healing Engine looks at the page, finds a likely replacement, and only proposes it".
- **diagnose, report, dashboard:** "explain failures, build the report and the dashboard".

Expected at the end: `15 passed, 6 failed`; one repair proposed; `pipeline finished`.

### Scene 4: results and the user interface (about 90 s) rubric B.2 UI and results

Run: `Invoke-Item (Get-ChildItem reports\demo\full_out\runs\*\report.html | Select-Object -First 1)`

Show in the report: the summary with the main problem line, the metrics table (each metric states its basis), the failure analysis (6 locator failures in one cluster, with screenshot and cause), the healing section, and the traceability table.

Then run: `Invoke-Item reports\demo\full_out\dashboard\dashboard.html` and show the tiles and charts. Say: "the dashboard reads every stored run; the trend needs three runs, so with one run it says so instead of drawing a line".

Say (important, honest): "In this small run 15 of 21 generated scripts ran as designed. The formal evaluation over 54 scripts gave 38.9% with the mock and 33.3% with a live model, below my 80% target; I report that as not met."

### Scene 5: human approval of a repair (about 60 s) rubric B.2 workflow

Run: `python -m aitaf approve-heal --db reports/demo/full.db`

Expected: one line, `shop.password  password -> user-secret  confidence 0.62  waiting`.

Say: "the healer proposed a new locator for the password field with a confidence score. It will not change anything on its own. A person decides." Then approve with the event ID printed on that line:

`python -m aitaf approve-heal --db reports/demo/full.db --event EVENT_ID --scripts reports/demo/full_out/scripts`

Expected: `approved ...: shop.password is now version 2` and `scripts updated`.

Show: `Select-String "approved locator update" reports\demo\full_out\scripts\locators\*.py`. Say: "the stored locator moved to version 2 and the script file records who approved it; the originals were never edited during the run".

### Scene 6: the backend (about 45 s) rubric B.2 backend operations

Run: `python scripts/demo_db_summary.py reports/demo/full.db`

Say: "everything is in one SQLite database: requirements, test cases, scripts, results, healing events, failure analyses, and an audit table with every model call. Here are the row counts". Then run `python -m aitaf metrics --db reports/demo/full.db` and say: "latency and cost per run; with the mock provider the cost is zero".

### Scene 7: closing summary (about 45 s) rubric B.3

Show: `docs\project-management\TEST_SUMMARY_REPORT.md` open in the editor or browser (or the slide).

Say: "Technical strengths: a human gate before anything runs; healing proposes and never applies silently; every metric names its basis; the whole pipeline is repeatable, five identical runs of 54 tests; 1,466 tests pass; the report and dashboard respond in under 3.5 seconds at the 95th percentile. Honest limits: executability and parallel speed-up are below target, Selenium was not run in a real browser, I was the only tester, and results come from a demo shop and mostly the mock provider. Real-world use would need a security and data protection review. Future work: better prompts for executability, a second application, and a coverage tile on the dashboard."

## 3. If something goes wrong

| Problem | Do |
|---|---|
| Preflight says Chromium does not start | `python -m playwright install chromium`, run preflight again |
| `ModuleNotFoundError: aitaf` | `pip install -e . --no-deps` inside the activated environment |
| A command hangs more than 3 minutes | Ctrl+C, run `.\scripts\demo_reset.ps1`, repeat the scene; cut the pause when editing |
| Numbers differ from this file | The mock provider is deterministic; check you used the exact commands and `data/requirements/demo_requirements.md` |
| Port or antivirus prompt appears | The shop binds to 127.0.0.1 only; allow it, or re-record the scene |
| JSON log lines appear after `review` or `approve-heal` | Normal: the structured audit log. Say "each decision is also written to the audit log" and carry on |
| You said something wrong | Pause, restart the sentence, cut the mistake in editing |

## 4. Optional: the same run with a live model (only if you want it, costs a few cents)

Set `LLM_PROVIDER=openai` and `OPENAI_API_KEY` in your own shell (never in a file in the repository), run Scene 3 once off camera, and show the cached replay on camera (`LLM_CACHE_DIR` replays identical prompts at no cost). Say clearly which scenes used the live model. The live results are small, one run each, and not statistically meaningful.
