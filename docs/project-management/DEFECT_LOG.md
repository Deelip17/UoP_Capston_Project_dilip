# Defect log (ADR-048)

Every entry comes from a real finding and names the commit or the stated limitation. Severity: **high** wrong or misleading result, **medium** misleading wording or missing information, **low** noise. Figures published in the Unit 6 documents stay as published; a fix that changes a metric definition is recorded here and in the changelog (Unit 6 values are shown for comparison).

## Defects

| ID | Found | Found by | Description | Severity | Status | Fix | Regression test |
|---|---|---|---|---|---|---|---|
| D-001 | Unit 6, 16 Nov | Reading the report against the evaluation | The report and the Dashboard counted a script as "executable" if its test passed or failed with any error other than a runtime error, so a missing locator counted as executable (100%) while the evaluation figure was 38.9% (mock) and 33.3% (live) | high | fixed (Unit 7) | `script_executability_rate` now counts only a pass or a failure on an assertion, the rule the evaluation uses; Unit 6 value 100.0% kept as published (commit aef6da3) | `tests/unit/reporting/test_report_metrics.py::test_a_script_is_executable_only_if_it_passed_or_failed_on_an_assertion` |
| D-002 | Unit 6, 16 Nov | Demonstration run and the absent-element control of the healing evaluation | The healer proposed a replacement with the opposite action (a "remove" locator repaired to the "add" button, confidence 0.65; and in the control `add_backpack` repaired to `remove-backpack`) because the ids look alike | high | fixed (Unit 7) | Validation rejects a candidate whose identifying words name the opposite of the original (add/remove, open/close, show/hide, enable/disable, login/logout, create/delete and others). Healing evaluation re-run (seed 42, `evaluation/results/healing_u7_intent_guard.csv`): success 86.5% (32/37) unchanged; false-heal rate 2.1% (1/47) became 0.0% (0/47); control rejection 90% became 100%. **Not independent: the guard was written after seeing this case** (commit aef6da3) | `tests/unit/healing/test_validate.py` (intent tests) |
| D-003 | Unit 6, 16 Nov | Self-review of the report (Q1) | The report summary did not state the main problem; a reader had to scroll to the failure analysis | medium | fixed (Unit 7) | A "Main problem" line (largest category and cluster) under the summary in the HTML and Markdown reports (commit aef6da3) | `tests/unit/reporting/test_report.py::test_the_summary_states_the_main_problem_in_both_formats` |
| D-004 | Unit 6, 16 Nov | Self-review of the report (Q2) | Log excerpts carried raw object reprs with memory addresses (`<ShopPage object at 0x...>`) | low | fixed (Unit 7) | Excerpts in HTML and Markdown drop the address; the full log file stays unchanged as evidence (commit aef6da3) | `tests/unit/reporting/test_report.py::test_object_addresses_are_removed_from_log_excerpts_but_kept_in_the_log_file` |
| D-005 | Unit 6, 16 Nov | Self-review of the report (Q4) | "Healing success rate" counted steps with a proposed locator, not verified repairs, and "API cost per run" divided by two runs without saying which | medium | fixed (Unit 7) | Label "Healing repairs proposed" with the basis "proposed, not verified"; the cost basis names the analysis run and the execution run (commit aef6da3) | `tests/unit/reporting/test_report_metrics.py::test_healing_and_cost_labels_say_what_they_count` |
| D-006 | Unit 6, 16 Nov | CI: `aitaf run` inside the container | `execute` failed ("pytest could not find its config file") because the evidence folder was a relative path and pytest runs from inside the scripts folder | high | fixed (Unit 6) | `RunConfig` makes the scripts and evidence folders absolute (commit 47ed15f) | `tests/unit/execution/test_allowlist_and_config.py::test_relative_folders_are_made_absolute_so_pytest_can_find_its_files` |
| D-007 | Unit 6, 16 Nov | Release workflow on the first `v1.0.0-rc1` tag | The release guard refused the tag: the package version was still 0.5.0 and the changelog had no `1.0.0-rc1` section | medium | fixed (Unit 6) | Version `1.0.0-rc1`, changelog section, tag re-created at 86a6095 | `tests/unit/quality/test_release.py` |
| D-008 | Unit 6, 16 Nov | CI lint job on three commits | mypy failed in CI (optional charts library and pandas stubs missing there) while it passed locally | low | fixed (Unit 6) | mypy override for both libraries (commit 90cc1ed) | CI lint job |
| D-009 | Unit 7, 16 Nov | System scenario S4 (provider outage), tried by hand before the test was written | When the live provider was down, `aitaf analyze` printed "AI-generated output from gpt-4o-mini via OpenAI" although every call had fallen back to the mock; the label was fixed from the settings and ignored the audit (NFR-30) | high | fixed (Unit 7) | The label is computed from the audit: all calls fell back gives "mock-generated output: the live provider failed on all N call(s)..."; some gives "k of N call(s) fell back to the mock"; applied to analyze, generate, script, diagnose and heal (commit af69a81) | `tests/unit/test_cli.py::test_output_is_not_labelled_live_when_every_call_fell_back_to_the_mock`, `::test_output_says_how_many_calls_fell_back_when_only_some_did`, system scenario S4 |
| D-010 | Unit 8, 1 Dec | Demonstration run for the video (read the console line, not a test) | The execute command printed "healing: 7 requested, 15 test(s) passed after healing, success rate 214%": the rate divided passed tests by healing requests, and one repair can fix many tests, so it could exceed 100% | medium | fixed (Unit 8) | The rate is now requests answered with a proposed repair over all requests, never above 100%; the line also states the number of tests that passed with a proposed repair applied (commit shown in the progress log) | `tests/unit/execution/test_runner_healing.py::test_one_repair_that_fixes_two_tests_never_gives_a_rate_above_one_hundred_percent` |
| D-011 | Unit 8, 3 Dec | Explaining the six failing demo tests, then grouping the 33 failures of the 54-case mock run | Generated scripts used elements of a page the browser had already left: the plan clicked the cart link and then looked for the add buttons of the product list. All 33 failing scripts of the 54-case mock run failed at one of two elements (`add_backpack` 24, `remove_backpack` 9). This was the main reason script executability (O2) was 38.9% | high | fixed (Unit 8) | The page catalogue records where a link or GET form leads (`goes_to`); prompt `sg-v3` tells the model to follow the page the browser is on; `check_plan` rejects a step on a page that was left, and the model is re-asked with the reason. The mock responder honours the same rule. Published sg-v1 and sg-v2 rows are unchanged (`--no-page-flow` reproduces sg-v2) | `tests/unit/scriptgen/test_page_flow.py` |
| D-012 | Unit 8, 3 Dec | Replaying the cached live-model plans to see why 44 of 54 plans were rejected | Most live plans were rejected for their form, not their content: a locator written as a string (`"id=add-backpack"`), `data-qa` used as a strategy kind, hyphens in names, a blank `target` on `open`; the re-ask only said "N errors"; and a click with a value, or an open with a target, gave a script that raised a TypeError. Of 98 cached plan replies 10 were valid as written and 73 after the repair | medium | fixed (Unit 8) | `normalise_plan` repairs only these format variants before the strict schema, the catalogue check and the static validator decide; the error now names the failing fields (not the model's text); a Markdown code fence is accepted; the script template writes only the arguments each action takes | `tests/unit/scriptgen/test_plan_tolerance.py` |

## Known limitations (not fixed; stated in the documents)

| ID | Limitation | Reason | Planned |
|---|---|---|---|
| L-001 | Selenium scripts never ran in a real browser (FR-13, FR-17 partly) | Time; Playwright was the evaluated driver | Future work |
| L-002 | The Dashboard shows no code coverage and has no link to each run report (FR-33 partly) | Dashboard was a minimal slice | Should tier of Unit 7, else future work |
| L-003 | The Dashboard uses the latest analysis run as the source of coverage, executability and cost for every run | The repository does not link an execution run to its analysis run | Future work |
| L-004 | Text rewordings are repaired in 2 of 7 trials | The healer refuses a candidate whose visible text changed; a deliberate safety rule | Kept |
| L-005 | The classifier's hold-out recall for locator failures drops to 75% because the two label sets disagree on raw "waiting for locator" timeouts | Labelling consistency, not tuned away (ADR-043) | Independent second labeller |
| L-006 | Script executability against the 80% target: not met in the published evaluation (38.9% mock, 33.3% live). After the Unit 8 fixes (D-011, D-012), on the **same cases, so a development-set result, not independent**: mock 83.3% (45 of 54); live gpt-4o-mini 55.2% (16 of 29 scripts accepted, from 60 cases; one run). Counted over all cases the live figure is 26.7% (16 of 60), against 14.8% (8 of 54) before. The 80% target is met only by the mock on the development set | The remaining failures depend on state the pages do not show (see L-013); half of the live plans were still rejected (31 of 60) | Larger evaluation on unseen applications; learn POST redirects at run time |
| L-007 | Docker was verified only by CI (image build and in-container pipeline run) | Docker is not installed on the author's machine | Optional local run |
| L-008 | Contradictory requirements are detected only when the same requirement contains both "always" and "never" (found while writing the FR-05 acceptance test) | The ambiguity rules are keyword based | Future work: a model-assisted contradiction check |
| L-009 | The FR-32 acceptance test makes the PDF with a stub renderer; the real PDF through Chromium is exercised only by `tests/integration/test_report_pdf.py` | Keeps the fast acceptance group browser-free | Kept |
| L-010 | The FR-20 acceptance test proves that timeout and headed settings reach the tests through the plugin options, using a fake browser fixture; real-browser behaviour of these settings is exercised by the system and integration tests only | Keeps the fast acceptance group browser-free | Kept |
| L-011 | NFR-23 is not met: 4 workers gave a 2.08x speed-up (90.0 s to 43.2 s on the 54-script demo suite, 12 logical CPUs), target 2.5x | Measured by `scripts/run_test_levels.py --scaling`, one sample on a shared machine. Likely start-up cost per worker (browser launch, plugin set-up) on a short suite; not yet investigated | A longer suite or a lighter start-up; repeat on a 4-core reference machine |
| L-012 | The Failure Analyzer calls a missing element a locator failure even when the script is on the wrong page. In the demo, 6 add and remove cart tests fail because the generated script opens the cart before adding a product (the add buttons are on the product page), not because a locator changed; the report suggests reviewing a locator | The rules classify from the error text and do not compare the page the script reached with the page the step needs. The Self-Healing Engine behaved correctly: it found no candidate | Future work: compare the page URL or title with the step's expected page, and order generated steps by the application's page flow |
| L-013 | Where a POST form leads, and what a page contains afterwards, cannot be read from a static snapshot. In the 54-case mock run 9 scripts still fail: they add products (a POST) and then look for the cart's remove button on the product page. In the live run 14 of 29 accepted scripts still fail (7 look for the checkout button, 3 for the login field, 3 for the confirmation, 1 assertion); most look for an element that exists only after earlier steps (a product in the cart, an order). Not every live failure was traced | The page flow knows GET links and forms only; a POST destination is left unknown, so the step-order check accepts the next page | Future work: record redirects while the baseline pages are captured, or feed run-time failures back to the model |

## Summary (30 Nov 2026, after U7-4)

| Measure | Count |
|---|---|
| Defects logged | 12 (D-001 to D-012) |
| By severity | 5 high (D-001, D-002, D-006, D-009, D-011), 5 medium (D-003, D-005, D-007, D-010, D-012), 2 low (D-004, D-008) |
| Open defects | 0 |
| Known limitations | 13 (L-001 to L-013) |

## Where each defect was found

| Source | Defects | Limitations |
|---|---|---|
| Unit 6 evaluation and demonstration (before system testing) | D-001, D-002 | L-004, L-005, L-006 |
| Self-review of the report (rubric Q1 to Q5) | D-003, D-004, D-005 | none |
| CI and the release workflow | D-006, D-007, D-008 | L-007 |
| System tests (U7-2) | D-009 | none |
| Acceptance tests (U7-3) | none | L-008, L-009, L-010 |
| Test-level runner (U7-4) | none | L-011 (NFR-23 not met) |
| Demo preparation (U8-1) | D-010 | L-012 (found while explaining the demo failures) |
| Explaining the demo failures and the live evaluation (U8-3) | D-011, D-012 | L-013 |

Reading the table honestly: the acceptance and runner levels found limits, not new defects, and only one defect came from the system tests. The fixes came mainly from reviewing the output as a user; that is also a reason the five partly-met requirements in `ACCEPTANCE_MATRIX.md` matter more than the defect count.

## Requirements not fully met

| Requirement | State | Entry |
|---|---|---|
| FR-12 Playwright scripts | Partly met (published: 38.9% mock, 33.3% live, target 80%; after the Unit 8 fixes on the same cases: 83.3% mock, 55.2% live) | L-006, L-013 |
| FR-13, FR-17 Selenium | Partly met (fake driver only) | L-001 |
| FR-32 PDF | Partly met in the fast test (stub) | L-009 |
| FR-33 Dashboard | Partly met (no coverage tile, no run links) | L-002 |
| NFR-23 parallel speed-up | Not met (2.08x against 2.5x) | L-011 |
