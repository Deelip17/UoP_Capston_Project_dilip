# AI-Powered Test Automation Framework for Enterprise Software Quality Assurance

MSIT Capstone Project, University of the People. A working **prototype** of an AI-assisted quality-assurance pipeline, evaluated on public demonstration web applications only.

> **Status:** all eight components are built and tested (release candidate [v1.0.0-rc2](https://github.com/Deelip17/UoP_Capston_Project_dilip/releases/tag/v1.0.0-rc2)): 1,508 automated tests pass with 94% coverage. By default a deterministic mock provider stands in for the language model, so runs are repeatable and free; an OpenAI provider (retry, cache, call cap, audit log) is available and was used for the live-model results. Results and limits, including the targets that were not met, are in [docs/project-management/TEST_SUMMARY_REPORT.md](docs/project-management/TEST_SUMMARY_REPORT.md) and [docs/project-management/DEFECT_LOG.md](docs/project-management/DEFECT_LOG.md). To run the demo step by step, see [docs/user-guide/DEMO_RUNBOOK.md](docs/user-guide/DEMO_RUNBOOK.md).

## What the framework does

Requirement text → **Requirement Analyzer** → **Test Case Generator** → **Script Generator** → **Execution Engine** ⇄ **Self-Healing Engine** → **Failure Analyzer** → **Reporting Engine** → **Dashboard**, supported by a Data Masking and Validation Layer, SQLite Persistence, Audit Logging and a single LLM Gateway. Two human approval gates keep a person in control of test scope and permanent locator changes.

Technology: Python 3.12, Playwright, Selenium, PyTest, OpenAI API, SQLite, Pandas, GitHub, GitHub Actions.

## Repository layout

| Folder | Contents |
|---|---|
| `src/aitaf/` | Source code: `analyzer`, `generator`, `scriptgen`, `healing`, `execution`, `diagnosis`, `reporting`, the `sampleapp` system under test, a shared `core` and CI tooling in `quality`; each package has a README |
| `tests/` | Unit, integration and end-to-end tests |
| `prompts/` | Versioned LLM prompt templates |
| `sample-apps/` | Pointer to the demonstration application used as the system under test (code in `src/aitaf/sampleapp/`) |
| `evaluation/` | Evaluation scripts, mutation catalogue, labelled data (Unit 6) |
| `docs/architecture/` | **Design files:** architecture, component, data-flow, sequence, security and CI/CD design, with diagrams |
| `docs/requirements/` | Functional and non-functional requirements |
| `docs/project-management/` | Git strategy, schedule, risk register |
| `docs/adr/` | Architecture decision records |
| `evidence/` | Screenshots and logs with an evidence register |
| `scripts/` | Developer helper scripts |
| `.github/` | Pull-request template and the workflows `ci.yml` (checks on every push) and `release.yml` (GitHub Release on a `v*` tag) |

## Try it (mock provider, no API key needed)

```
python -m venv .venv
.venv\Scripts\activate            # Windows; on Linux or macOS: source .venv/bin/activate
pip install -r requirements-dev.txt -r requirements-report.txt
pip install -e . --no-deps
python -m playwright install chromium
python scripts/demo_preflight.py
python -m aitaf run --input data/requirements/demo_requirements.md --db reports/demo/full.db --out-dir reports/demo/full_out --demo-shop --approve-all --heal --mutation M-password-id --mutation M-password-class --mutation M-password-xpath
```

The last command runs the whole pipeline (about 90 seconds) on a local demo shop: requirements in, test cases, Playwright scripts, execution with healing, failure analysis, an HTML and Markdown report and a Dashboard under `reports/demo/full_out`. Without `--approve-all` it stops at the human gate. Approve a proposed locator repair with `python -m aitaf approve-heal --db reports/demo/full.db`. The step-by-step demonstration is in [docs/user-guide/DEMO_RUNBOOK.md](docs/user-guide/DEMO_RUNBOOK.md); setup details, including an optional API key, are in [docs/user-guide/SETUP.md](docs/user-guide/SETUP.md); the tests are described in [tests/README.md](tests/README.md).

## Branching

`main` holds reviewed, tagged work. `develop` integrates completed work. Changes are made on short-lived `feature/*`, `docs/*`, `fix/*` branches and merged by pull request. See [docs/project-management/GIT_STRATEGY.md](docs/project-management/GIT_STRATEGY.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

## Documentation map

- Requirements: [Functional](docs/requirements/FUNCTIONAL_REQUIREMENTS.md), [Non-functional](docs/requirements/NON_FUNCTIONAL_REQUIREMENTS.md)
- Design: [System architecture](docs/architecture/01_SYSTEM_ARCHITECTURE.md), [Component architecture](docs/architecture/02_COMPONENT_ARCHITECTURE.md), [Data flow](docs/architecture/05_DATA_FLOW.md), [Sequence flow](docs/architecture/06_SEQUENCE_FLOW.md)

## Licence and confidentiality

Academic coursework; licence to be decided. This repository contains no client names, client data or secrets, and is tested only against public demonstration applications.
