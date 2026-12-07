# GLOSSARY AND CANONICAL TERMINOLOGY

Version 1.0 · 14 Nov 2026 · Authority: ADR-002 (components), ADR-013 (terminology governance). Use these terms, with this capitalisation, in every unit paper, the final report, slides and code comments. Resolves audit finding X-TERM (SOURCE_ALIGNMENT_REVIEW C3; AUDIT §4.2).

## 1. The system
| Canonical term | Rule |
|---|---|
| **AI-Powered Test Automation Framework** | Full name at first use in each document; afterwards "the framework". |
| **AI-powered** | Describes the system. Do not use "AI-driven", "AI-enabled", "AI-based". |
| **AI-assisted** | Only for steps where a human reviews or approves an AI output (for example "AI-assisted test case review"). |
| **Software quality assurance (QA)** | Define once per document; then "QA". |
| **Prototype** | What this capstone builds and evaluates (ADR-001). Never "production system" or "enterprise deployment". |
| **Enterprise** | Describes the *problem context* and the design target, not a deployed claim. |

## 2. Components (ADR-002)
| # | Canonical name | One-line definition | Deprecated variants (do not use) |
|---|---|---|---|
| 1 | **Requirement Analyzer** | Parses requirements (user stories, specifications) into structured, testable statements with IDs. | requirements engine, requirement parser, requirements module |
| 2 | **Test Case Generator** | Produces structured test cases (steps, data, expected results) linked to requirement IDs. | Test Case Generation Module, test generator (alone), AI Analysis Engine (for generation) |
| 3 | **Script Generator** | Converts approved test cases into executable Playwright and Selenium PyTest scripts. | script builder, code generator |
| 4 | **Execution Engine** | Runs generated scripts through PyTest and captures results and artefacts. | test runner, executor |
| 5 | **Self-Healing Engine** | Detects locator failures and proposes or applies alternative locators, with a confidence score and human approval for permanent changes. | healing module, auto-fix, self-repair |
| 6 | **Failure Analyzer** | Classifies failures (for example locator, data, environment, product defect, flaky) and suggests likely causes. | AI Analysis Engine, defect analyzer, root-cause engine |
| 7 | **Reporting Engine** | Builds HTML, Markdown and PDF reports and metrics from stored results. | report generator, reporter |
| 8 | **Dashboard** | Presents run history and metrics from SQLite and the Reporting Engine outputs. | metrics dashboard (acceptable as long form), UI |

Shorthand allowed only where stated: **Test Generator** = Test Case Generator + Script Generator (use it in the abstract and slides only, never as a component name).

### Cross-cutting services
| Canonical name | Definition | Deprecated variants |
|---|---|---|
| **Data Masking and Validation Layer** | Redacts sensitive values before any external call and validates inputs and outputs against schemas. | Data Management Layer, sanitiser |
| **LLM Gateway** | The single path for all OpenAI API calls: redact → versioned prompt template → provider with retry → schema validation → audit; mock/cache fallback. | LLM wrapper, AI service |
| **SQLite Persistence** | The single local store for requirements, test cases, runs, results, healing events and metrics. | database layer, DB |
| **Audit Logging** | Append-only record of LLM calls, approvals and healing decisions. | logging (alone) |
| **Pipeline Orchestrator** and **CLI** | Coordinates module order and exposes commands. | controller, main script |

Processing order: Requirement Analyzer → Test Case Generator → Script Generator → Execution Engine ⇄ Self-Healing Engine → Failure Analyzer → Reporting Engine → Dashboard.

## 3. Control status vocabulary (ADR-015)
Use one label per control in Chapters 3 and 5 and in every security discussion.
| Label | Meaning |
|---|---|
| **Implemented (P)** | Built in the prototype and evidenced (test or screenshot). |
| **Designed-only (D)** | Specified for a production deployment; not built. |
| **Inherited (I)** | Provided by a platform the prototype uses (for example GitHub, OpenAI service terms, TLS in the client library). |
| **Out of scope (X)** | Not addressed in this project. |
Rule: AES-256 at rest, MFA, SSO and RBAC are **Designed-only** unless and until code and evidence exist.

## 4. Metrics (use these exact names)
| Metric | Definition |
|---|---|
| Requirement coverage ratio | Requirements with at least one approved generated test ÷ total requirements in the evaluation set. |
| Script executability rate | Generated scripts that run to a pass or a genuine assertion failure without syntax, import or framework errors ÷ scripts generated. |
| Healing success rate | Seeded locator mutations repaired so the test passes ÷ mutations seeded (FR-38). |
| False-heal rate | Healings that pass but target the wrong element ÷ healings applied (manual review). |
| Classification accuracy | Failure Analyzer labels matching the manually assigned label ÷ labelled failures. |
| Test pass rate; code coverage % | Standard definitions; coverage by PyTest coverage tooling. |
| Non-LLM latency; LLM latency | Reported separately (ADR-007). NFR-01 applies to non-LLM operations. |
| Cost per run | OpenAI usage cost ÷ pipeline runs. |
| Authoring-time ratio | Time with the framework ÷ time for manual authoring of the same requirements. |

## 5. Abbreviations
AA assignment (Unit assessment type) · ADR architecture decision record · CI/CD continuous integration and continuous delivery/deployment · CLI command-line interface · DF discussion forum · DPO Data Privacy Officer · FR/NFR functional/non-functional requirement · GDPR General Data Protection Regulation · LLM large language model · QA software quality assurance · RQ research question · SMART specific, measurable, achievable, relevant, time-bound.

## 6. Writing conventions
- Use "framework" for the whole system and "module" or the component name for parts; do not mix "engine", "module", "layer" for the same component.
- Spell out "Self-Healing Engine" (hyphenated). "Self-healing locators" (lower case) is the technique.
- "Unit" = the course week (8 weeks).
- Use "targets" for planned numbers and "results" only for measured numbers.
