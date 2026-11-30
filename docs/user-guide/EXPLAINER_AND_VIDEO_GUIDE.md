# AITAF explained for a new person, and how to record a demo video

Audience: someone who has never seen the project. Diagrams are Mermaid (render in GitHub and in the VS Code Markdown preview with a Mermaid extension).

## 1. The idea in one paragraph

Testing a web application normally means people read requirements, write test cases, write automation scripts, run them, and then spend hours working out why tests failed (often only because a button's name changed). AITAF automates that chain with an AI model, and keeps a human in control at two points.

**Analogy:** a factory line. Raw material (requirements text) goes in; checked, finished goods (a test report and dashboard) come out. Each station does one job, and two inspectors (you) can stop the line.

## 2. The pipeline (the picture to show first)

```mermaid
flowchart LR
    R[/"Requirements<br/>(plain text)"/] --> A["1 Requirement<br/>Analyzer<br/>what must the app do?"]
    A --> G["2 Test Case<br/>Generator<br/>what should we check?"]
    G --> H1{{"HUMAN GATE 1<br/>approve / reject cases"}}
    H1 --> S["3 Script Generator<br/>writes Playwright or<br/>Selenium code"]
    S --> E["4 Execution Engine<br/>runs scripts in a<br/>real browser"]
    E <--> SH["5 Self-Healing Engine<br/>repairs broken<br/>element locators"]
    SH -.-> H2{{"HUMAN GATE 2<br/>approve permanent<br/>locator change"}}
    E --> F["6 Failure Analyzer<br/>why did it fail?<br/>app bug / script / flaky"]
    F --> RP["7 Reporting Engine<br/>HTML + Markdown report"]
    RP --> D["8 Dashboard<br/>charts and trends"]
```

| # | Module (package in `src/aitaf/`) | In plain words |
|---|---|---|
| 1 | Requirement Analyzer (`analyzer`) | Reads requirement text and pulls out structured, testable statements |
| 2 | Test Case Generator (`generator`) | Turns them into test cases (positive, negative, edge) |
| 3 | Script Generator (`scriptgen`) | Writes runnable Playwright or Selenium scripts from approved cases |
| 4 | Execution Engine (`execution`) | Runs the scripts with PyTest in a browser; keeps screenshots and logs as evidence |
| 5 | Self-Healing Engine (`healing`) | When a button's id/class/text changed, finds the same element again and proposes a fix |
| 6 | Failure Analyzer (`diagnosis`) | Classifies each failure and explains the likely cause |
| 7 | Reporting Engine (`reporting`) | Produces the run report |
| 8 | Dashboard (`dashboard`) | Charts of pass rate, healing, cost, accuracy |

## 3. The supporting layers

```mermaid
flowchart TB
    subgraph Modules["The 8 modules (above)"]
        M1[Analyzer] --- M2[Generator] --- M3[Script Gen] --- M4[Execution] --- M5[Healing] --- M6[Diagnosis] --- M7[Reporting] --- M8[Dashboard]
    end
    subgraph Core["Shared core (src/aitaf/core)"]
        MASK["Data Masking and<br/>Validation<br/>(hides sensitive text<br/>before it reaches the AI)"]
        LLM["LLM Gateway<br/>(the ONLY door to OpenAI:<br/>retry, cache, call cap,<br/>mock fallback)"]
        DB[("SQLite persistence<br/>modules pass records<br/>through the database")]
        AUD["Audit log + metrics<br/>(latency, tokens, cost)"]
    end
    Modules --> MASK --> LLM
    Modules <--> DB
    LLM --> AUD
    LLM -->|"live mode only"| OAI(("OpenAI API"))
    LLM -->|"default"| MOCK(("Mock provider<br/>(offline, free)"))
    Modules -->|"tests run against"| SUT["Sample shop app<br/>(src/aitaf/sampleapp)"]
```

Design rules worth saying out loud:
- Only `core/llm` talks to OpenAI; only `core/storage` touches the database. Modules do not import each other's internals.
- Default is the **mock** AI, so everything runs offline for free. Live OpenAI calls are explicit, capped (ADR-026: $5) and labelled in the output.
- The system under test is a small built-in demo shop with a login, cart and checkout, which can be deliberately "broken" (mutations) to show healing.

## 4. Tech stack

| Layer | Technology | Role |
|---|---|---|
| Language | Python 3.12 | Everything |
| Browser automation | Playwright (primary), Selenium | Drive the browser |
| Test runner | PyTest (+ xdist for parallel runs) | Execute generated tests |
| AI | OpenAI API (default model `gpt-4o-mini`), mock provider | Analyse, generate, heal, diagnose |
| Data models | Pydantic | Validated records |
| Storage | SQLite (standard library) | Runs, cases, results, audit |
| Analysis | Pandas, Matplotlib | Metrics and dashboard charts |
| Quality gates | ruff, mypy (strict), pytest-cov, pip-audit | The "five checks" |
| Delivery | GitHub, GitHub Actions (`ci.yml`, `integration.yml`, `release.yml`), Docker | CI/CD and packaging |

## 5. What a new person should be able to answer

1. **Problem:** test automation is slow to build and brittle to maintain.
2. **Solution:** an AI-assisted pipeline, requirement to dashboard, with humans approving scope and permanent changes.
3. **Why trust it:** masking, human gates, audit log, cost cap, mock-versus-live labelling.
4. **Evidence:** unit, integration, system and acceptance tests; the Unit 6 evaluation numbers (read them from `evaluation/` and `reports/`, and always say whether a figure is mock or live).
5. **Limits:** prototype, public demo app only, AI output must be reviewed.

## 6. Making the demo video

### 6.1 Preparation (once)

```powershell
cd C:\Users\dchennap\repos\UoP_Capston_Project_dilip
.venv\Scripts\activate
pip install -r requirements-dev.txt
pip install -e . --no-deps
playwright install chromium
```

Check that the demo works before you record, and rehearse once. Use the mock provider unless you deliberately want a live demo; for live, set `LLM_PROVIDER=openai` in that terminal only and never show the key on screen.

### 6.2 Suggested video structure (8 to 10 minutes)

| Time | Show | Say |
|---|---|---|
| 0:00 | Section 2 diagram | The problem and the eight-station pipeline |
| 1:30 | Section 3 diagram | Gateway, masking, database, mock versus live |
| 2:30 | Terminal: stage-by-stage commands (6.3) | Each step's output, the human gate |
| 5:30 | Terminal: healing demo (6.4) | The "button renamed" story |
| 7:00 | Browser: report and dashboard | Reading the results |
| 8:30 | Terminal: `pytest` and CI badge | Quality evidence, limits |

### 6.3 Stage-by-stage run (best for explaining)

```powershell
python -m aitaf analyze  --input data/requirements/shop_requirements.md --db demo.db
python -m aitaf generate --db demo.db
python -m aitaf review   --db demo.db --list
python -m aitaf review   --db demo.db --approve <TC-ID>      # human gate 1
python -m aitaf script   --db demo.db --out-dir generated_tests --pages data/dom/shop
python -m aitaf metrics  --db demo.db
```

`execute`, `diagnose`, `report` and `dashboard` are the later stages; run `python -m aitaf <command> --help` to confirm their exact options before recording.

### 6.4 One-command run, with a broken button healed

```powershell
python -m aitaf run --input data/requirements/shop_requirements.md --demo-shop --approve-all --heal --mutation M-login_submit-id --out-dir reports/pipeline
```

- `--demo-shop` starts the built-in shop; `--mutation M-login_submit-id` renames the login button's id (other IDs follow `M-<element>-<id|class|xpath|text>`; elements include `username`, `password`, `login_submit`, `add_backpack`, `place_order`).
- `--approve-all` skips human gate 1. It is a demo shortcut and the output says so; tell viewers that.
- Run once without `--mutation` (all pass) and once with it (a locator breaks, healing repairs it) to make the contrast obvious. Add `--headed` to the execute stage, if you use stages separately, to show the browser.
- To show the shop by hand: `python -m aitaf.sampleapp serve --port 8765`, then open http://localhost:8765.

### 6.5 Recording tools (Windows 11)

| Tool | Use |
|---|---|
| **Xbox Game Bar** (`Win + Alt + R`) | Quickest; records one window with audio |
| **Snipping Tool** (video mode, `Win + Shift + S`) | Region recording, no audio from some setups |
| **OBS Studio** (free) | Best quality, multiple scenes, microphone and screen together |
| **Microsoft Teams / Stream recording** | Record yourself presenting slides plus terminal |

Tips: increase terminal and VS Code font size (Ctrl `+`), clear the terminal between steps (`cls`), close notifications, hide any API key or email, and record in short takes you can join afterwards. Evidence screenshots from the run go in `evidence/` and are registered in `evidence/EVIDENCE_REGISTER.md`.

### 6.6 Before sharing

This is an academic project: have the narration and any on-screen figures reviewed by you, and use only the public demo app (no client names, data or internal information in the video).
