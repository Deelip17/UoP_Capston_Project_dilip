# Changelog

Format: Keep a Changelog. Versions follow Semantic Versioning.

## [Unreleased]

### Added
- Unit 8 deck material: `scripts/make_deck_assets.py` (pictures of real runs for the slides, in `evidence/unit08/deck/`), `docs/project-management/UNIT8_VIDEO_SCRIPT.md` (full run of show for the video), and a presentation plan of 15 slides that explains every step of the pipeline.

### Changed
- Golden run (`evaluation/golden/golden_run.json`) rewritten from the first pipeline run after the page-flow fix: 54 results, 45 passed, 9 failed (was 21 and 33), because the generated scripts changed (D-011). `TEST_SUMMARY_REPORT.md`, `ACCEPTANCE_MATRIX.md` and the E16 evidence were regenerated (1,508 tests, all passing).

### Fixed
- Defect D-011: generated scripts used elements of a page the browser had already left (the cart link was clicked before the add buttons of the product list), which caused all 33 failures of the 54-case mock run. The page catalogue now records where links and GET forms lead, prompt `sg-v3` tells the model to follow the page the browser is on, `check_plan(flow=True)` rejects a step on a page that was left or a plan that does not start with `open`, and the model is re-asked with the reason. `--no-page-flow` (on `aitaf script` and `aitaf run`) reproduces the earlier behaviour.
- Defect D-012: most live-model plans were rejected for their form, not their content. `normalise_plan` repairs locators written as strings, `data-qa` as a strategy kind, hyphenated names and blank targets before the strict checks; schema errors now name the failing fields; a Markdown code fence is accepted for script plans; the script template writes only the arguments each action takes.
- Executability on the same cases (development set, not independent): mock 38.9% to 83.3% (45 of 54); live gpt-4o-mini 33.3% (8 of 24) to 55.2% (16 of 29). Published sg-v1 and sg-v2 rows are unchanged; the sg-v3 rows are in `evaluation/results/generation_v3.csv` and `RESULTS.md`. Limitation L-013 records what a static snapshot cannot show.

### Added
- `--slow-mo-ms` for `aitaf execute` and `aitaf run` (with `--headed`, pauses after every browser action so the run can be followed on screen); `scripts/demo_db_summary.py --table NAME [--fields ...] [--limit N]` shows the rows of a table, expanding stored records; the demo runbook now covers every stage on its own, the healer step by step, the database and the meaning of the evaluation percentages.
- Demo hardening (U8-1): `data/requirements/demo_requirements.md`, `scripts/demo_preflight.py` (machine check before recording), `scripts/demo_reset.ps1`, `scripts/demo_db_summary.py`, and `docs/user-guide/DEMO_RUNBOOK.md` with scene-by-scene commands and narration; the README quick start now runs the whole pipeline.

### Fixed
- The execute summary prints the evidence folder relative to the working folder when it lies inside it (no user folder names on screen during a demonstration).
- Defect D-010: the healing line of `aitaf execute` could print a success rate above 100% (passed tests divided by requests); the rate is now repairs proposed over requests, and the line states how many tests passed with a proposed repair applied.

### Changed
- Maintenance plan risk table now has probability, impact and a response type (avoid, mitigate, transfer, accept) for each risk; a test checks every row.

## [1.0.0-rc2] - 2026-11-30

Unit 7: testing, maintenance planning and the report kit. No product feature was added; the fixes below change report and healing behaviour.

### Added
- Unit 7 slice U7-8: handoff for the two Unit 7 documents (`UNIT7_HANDOFF.md`, `UNIT7_SCREENSHOT_GUIDE.md`, `UNIT7_EVIDENCE_BRIEF.md`, with two writer prompts) and the test-case listing `evidence/unit07/logs/E16_test_cases_by_level.txt`.
- Unit 7 slice U7-7: report assembly kit in `docs/report-kit/` (chapter map, facts sheet with sources, evidence and appendices maps, Gantt template) and the project glossary with abbreviations; a test checks that the kit only names files that exist.
- Unit 7 slice U7-6: maintenance plan (`docs/maintenance/MAINTENANCE_PLAN.md`), release checklist, Dependabot configuration for pip and GitHub Actions, issue templates for bugs, enhancements and change requests, and a weekly `scheduled-maintenance.yml` (vulnerability audit, outdated list, default tests).
- Unit 7 slice U7-5: the defect log names a commit for every fixed defect, summarises defects by severity and by the test level that found them, and lists the requirements not fully met; `tests/unit/quality/test_defect_log.py` keeps it traceable.
- Unit 7 slice U7-4: `scripts/run_test_levels.py` (logic in `aitaf.quality.levels`) runs the unit, acceptance, integration and system levels, compares a full pipeline run with the committed golden run (`evaluation/golden/golden_run.json`), repeats the pipeline five times (NFR-08), times report and Dashboard over ten runs (NFR-01) and 1 versus 4 workers (NFR-23), and writes `TEST_SUMMARY_REPORT.md`. Result: all 1,466 tests pass, outcomes identical in five runs, p95 3.47 s, speed-up 2.08x (target 2.5x, not met).
- Unit 7 slice U7-3: acceptance tests, one per functional requirement (`tests/acceptance/` and `tests/system/test_acceptance_browser.py`, marker `acceptance`), and the generator `aitaf.quality.acceptance_matrix` that writes `docs/project-management/ACCEPTANCE_MATRIX.md` (34 of 39 requirements met, 5 partly met).
- Unit 7 slice U7-2: system tests `tests/system/` (marker `system`, run with `pytest -m system` and in `integration.yml`): ten scenarios on the demo shop in Chromium: happy path, healing on a changed page, human gate, provider outage, hostile and invalid input, blocked host, killed run, repeatability, approving a repair.

### Fixed
- Defect D-009: when the live provider failed, the output label still said "AI-generated output from <model>"; it now says the mock answered, or how many calls fell back (found by the system scenario S4).
- Unit 7 slice U7-1 (defects D-001 to D-005, see `docs/project-management/DEFECT_LOG.md`): script executability in the report and the Dashboard now counts only a pass or an assertion failure (it counted a missing locator as executable); the healer rejects a candidate with the opposite action of the original (add versus remove and similar pairs); the report summary states the main problem; log excerpts no longer show object memory addresses; the healing and cost metrics say what they count ("Healing repairs proposed").

## [1.0.0-rc1] - 2026-11-16

### Added
- Unit 6 slice U6-11: `UNIT6_HANDOFF.md`, `UNIT6_SCREENSHOT_GUIDE.md` (shot list, coverage matrix, two prompts for the document writers) and `UNIT6_EVIDENCE_BRIEF.md`; evidence for the end-to-end run (`evidence/unit06/E10_pipeline/`), the Dashboard (`E11_dashboard/`), the deployment checks and the tag.
- Unit 6 slice U6-10: `Dockerfile` (Python 3.12, Chromium, report extras, non-root user, mock provider by default), `.dockerignore`, `docs/user-guide/DEPLOYMENT.md` (methods and choice, variables, install, build and run commands), a CI job that builds the image and runs the pipeline inside it, and tests that keep the guide and the settings in step.
- Unit 6 slice U6-9: `aitaf run` runs the whole pipeline (analyze, generate, human gate or `--approve-all`, script, execute, diagnose, report, dashboard), with `--demo-shop` and `--mutation` for a self-contained demonstration; `aitaf approve-heal` closes the approval gap between an execution run and the stored locators; `integration.yml` runs the real-browser tests on pull requests.
- Unit 6 slice U6-7: `aitaf dashboard` writes a static page (`dashboard.html`, `dashboard.csv`, three charts) over every stored run: pass rate, coverage, executability, healing, accuracy, latency, cost and the trend. `Repository.list_runs_with_results`.
- Unit 6 slice U6-8c: `aitaf evaluate generate|latency|results` (script generation with and without page context, mock and live; report latency samples; `RESULTS.md` and charts), a qualitative review rubric, and a second (hold-out) failure corpus for the classifier.

### Changed
- Requirement Analyzer prompt `ra-v2`: an ambiguities rule so clear requirements are no longer flagged.
- Failure Analyzer rules v2: a validation message in the assertion or the page is a test-data failure, a raw wait that ran out of time is a timing failure even if it names a locator, and an assertion on a 4xx or 5xx status is an environment failure.
- The Requirement Analyzer, Test Case Generator and Script Generator reject or skip an item whose model output is invalid twice, with a reason, instead of aborting the run.
- Unit 6 slice U6-8b: `aitaf.evaluation` and `aitaf evaluate heal|corpus|classify`. Healing trials over the seeded mutations are scored against a hidden ground truth with absent-element controls; a corpus of 50 real failures is built in Chromium for the author to label; the Failure Analyzer is scored only against complete labels on a corpus it has not seen. Raw CSV files and the corpus are in `evaluation/`.
- Unit 6 slice U6-8a: the Script Generator can be given the application's baseline page snapshots (`PageCatalogue`, prompt `sg-v2`, `aitaf script --pages DIR`). The model may use only elements found there; a plan that names anything else is asked again once and then rejected. The sample shop gained `--open-login` for measurements that must not depend on a password.
- Unit 6 slice U6-6: Reporting Engine (`aitaf.reporting`) and `aitaf report`. One data model feeds an offline HTML report (summary first, failure analysis with screenshots and logs, healing events, traceability, notes and limits), a Markdown report with identical figures, `metrics.json`, `metrics.csv` and, with `--pdf`, a PDF printed by Chromium (`aitaf.execution.pdf`). The Unit 6 metrics are computed from stored data and each states its basis; traceability queries run from a result to its requirement and back.
- Unit 6 slice U6-5: Failure Analyzer (`aitaf.diagnosis`) and `aitaf diagnose`. Ordered rules classify clear failures (locator, assertion defect, timing, environment, test data); an ambiguous one is explained by the model from a masked, injection-screened prompt, with a labelled fallback when the model is unavailable; similar failures share a cluster ID; every analysis has a cause, a next step, evidence references and a confidence. Test results store the test ID and the masked exception (migration 8); `FailureAnalysis` records are stored per run.
- Unit 6 slice U6-4: healing during execution. `aitaf execute --heal --baseline DIR` offers locator failures to the Self-Healing Engine through the `core` interface, applies a proposed locator to a temporary copy of the scripts and reruns the failing tests; the original scripts are never changed and events stay proposed until approved. New `BaselineSnapshots` recovers the original element's signature from approved DOM snapshots. Generated page objects now raise `LookupError` (naming locator and page) when no strategy matches, so the classifier can recognise a locator failure; the plugin records the exception type and text.
- Unit 6 slice U6-3: Execution Engine (`aitaf.execution`): run configuration, base-URL allow-list checked before anything starts, PyTest plugin (result lines, screenshot and DOM snapshot of a failing test), engine with retries, parallel workers, a time limit and a secret-free environment; `aitaf execute`; test results store attempts and evidence links (schema migration 7); the generated `conftest.py` reads the engine options and blocks Playwright requests to unlisted hosts; test marker `integration` (real browser, excluded by default); pytest and pytest-xdist are runtime dependencies.
- Unit 6 slice U6-2: `aitaf.sampleapp`, a local demo shop (login, products, cart, checkout, confirmation) with 10 target elements and a catalogue of 37 seeded locator mutations (id, class, structure, text), a pure page renderer with a ground-truth oracle mode, a loopback-only standard-library server, DOM fixtures in `data/dom/shop/` and the 20-requirement set `data/requirements/shop_requirements.md`; `python -m aitaf.sampleapp serve|snapshot|list`.
- Fix: the prompt-injection screen no longer rejects ordinary requirements that mention a password, a secret or instructions (rule `prompt-leak` narrowed to real leak targets).
- Unit 6 slice U6-1: OpenAI provider behind the gateway (`aitaf.core.llm.openai_provider`), retry with exponential back-off for transient errors (NFR-06), on-disk response cache (ADR-026), provider factory, settings `LLM_MODEL`, `LLM_MAX_RETRIES`, `LLM_TIMEOUT_S`, `LLM_CACHE_DIR`; cache hits audited as `<provider>+cache` at zero cost; the command line uses the live provider when `LLM_PROVIDER=openai` and labels its output by model. Live smoke test log E04b.
- Unit 6 planning: `docs/project-management/UNIT6_PLAN.md` (decisions, artefact checklist, evaluation design, slices U6-0 to U6-11, three-session workflow) and `docs/project-management/EVIDENCE_SESSION_BRIEF.md` (instructions for the screenshot-only session); Unit 5 screenshots registered (E04 to E17b).
- Unit 5 slice 8: a README for every top-level package (each with a "Not built" section), documentation tests, the Unit 5 handoff document for writing the paper (`docs/project-management/UNIT5_HANDOFF.md`) an updated top-level README with a quick start, and a screenshot guide with the assignment coverage matrix and the Cowork prompt (`docs/project-management/UNIT5_SCREENSHOT_GUIDE.md`).

## [0.5.0] - 2026-11-14

### Added
- Unit 5 slice 4: Test Case Generator (`aitaf.generator`): positive, negative and boundary scenarios, complete traceable test cases, synthetic data with a personal-data check, near-duplicate removal, coverage-gap report, human review gate, and JSON/CSV/Markdown export and re-import. `aitaf generate` and `aitaf review` commands; test cases, scenarios and data persisted (schema migration 3); `TestCase` now carries model and prompt version. 215 tests at 98% coverage.
- Unit 5 slice 5: Script Generator (`aitaf.scriptgen`): structured automation plans rendered by templates into PyTest scripts, page objects and a per-page locator repository for Playwright and Selenium, locators with primary and ordered fallback strategies, AST allow-list static validation (imports, builtins, attributes, URL hosts, secrets) before anything is saved, confined file writes, manifest. `aitaf script` command (Approved cases only unless `--no-review`); scripts and locators persisted (schema migration 4). 297 tests at 97% coverage.
- Unit 5 slice 6: Self-Healing core (`aitaf.healing`, interface in `aitaf.core.healing`): failure classification (locator failure versus application defect), cost-ordered repair ladder (stored fallbacks, DOM-similarity matching, optional LLM suggestion), candidate validation on role, text, context and action fit, bounded attempts, proposed healing events with a human approval gate before any permanent locator change, success rates. DOM snapshot parser and locator resolver, fixtures in `data/dom/`, `aitaf heal` demonstration command; healing events persisted (schema migration 5). 481 tests at 98% coverage.
- Unit 5 slice 7: metrics hooks (`aitaf.core.metrics`): timers, outcome counters, token and cost logging written per run to persistence (schema migration 6) from the LLM gateway, Requirement Analyzer, Test Case Generator, Script Generator and Self-Healing Engine; configurable token prices (`LLM_PRICE_IN_PER_1K`, `LLM_PRICE_OUT_PER_1K`); `aitaf metrics` command. Automated import-rule check for NFR-17 (`aitaf.quality.import_rules`) added to CI. Release workflow (`.github/workflows/release.yml`) that re-verifies, builds the wheel and an evidence bundle and publishes a GitHub Release with notes from this changelog. The package version is now read from `aitaf.__version__`.

## [0.1.0] - 2026-11-14

### Added
- Repository skeleton, README, contributing guide and pull-request template.
- Architecture, requirements and Git strategy documentation (Unit 3 baseline).
- Unit 4 CI workflow (`.github/workflows/ci.yml`): lint, test matrix (Ubuntu, Windows), security audit, build.
- Unit 5 slice 1 thin core: `aitaf.core.errors`, `aitaf.core.config`, `aitaf.core.logging`, `aitaf.core.models` (AnalyzedRequirement, TestCase) with 31 unit tests at 98% coverage. Pydantic 2.14.3 added as a runtime dependency (ADR-032). Pytest `blackbox` and `whitebox` markers added for Unit 5 evidence.
- Unit 5 slice 2: SQLite persistence behind a repository interface with versioned migrations and an in-memory fake (`aitaf.core.storage`); LLM Gateway with provider interface, deterministic mock provider, per-run call cap, mock fallback and one audit record per call (`aitaf.core.llm`); `aitaf` command-line skeleton driven by a JSON configuration file. 82 tests at 97% coverage.
- Unit 5 slice 3: Data Masking and Validation Layer (`aitaf.core.masking`: secret and personal-data redaction, input sanitising with injection screening, LLM-output schema validation) and Requirement Analyzer (`aitaf.analyzer`: plain/Markdown/user-story intake, versioned prompt, deterministic IDs, combined risk rating, ambiguity flags). `aitaf analyze` command, synthetic sample requirements in `data/requirements/`, requirements persisted (schema migration 2). 156 tests at 98% coverage.
