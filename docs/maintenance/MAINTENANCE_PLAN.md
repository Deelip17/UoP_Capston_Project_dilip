# Maintenance plan

*Version 1.0, 30 Nov 2026. Covers AITAF from release candidate `1.0.0-rc1`. Decision record: ADR-049. Written by the author with AI assistance; to be reviewed by the author before it is quoted in the Unit 7 documents.*

## Executive summary

AITAF is a single-maintainer prototype, so the plan is deliberately small and automated. Four kinds of maintenance are covered with examples from this project: corrective (the nine defects in `DEFECT_LOG.md`), adaptive (platform and provider changes seen in CI), perfective (the open limitations) and preventive (Dependabot, a weekly audit, the golden run). Every change goes through an issue, a branch or direct commit on `develop` with CI, a changelog line and, when the architecture changes, an ADR. The main risks are a changing model provider, dependency and browser drift, and having one maintainer; each has a control below.

## 1. Four types of maintenance

| Type | Meaning | Examples in this project | Trigger | Where it is tracked |
|---|---|---|---|---|
| Corrective | Fix a defect | D-001 executability counted a missing locator as executable; D-002 healer repaired a locator to its opposite action; D-009 wrong output label after a provider outage | Failed test, review finding, user report | Issue template "Bug report", `DEFECT_LOG.md`, regression test per fix |
| Adaptive | Keep working when the environment changes | CI notices that the Node 20 runtime for GitHub Actions is being retired and that `ubuntu-latest` will move to a newer Ubuntu image; Playwright and browser updates; the model name in `LLM_MODEL` | Notice from the platform, Dependabot pull request, failed scheduled run | Issue template "Change request", changelog |
| Perfective | Improve or extend | Dashboard coverage tile and run links (L-002); Selenium in a real browser (L-001); better prompts to raise executability from 33.3% to the 80% target (L-006); faster parallel start-up (L-011) | Limitation list, new requirement | Issue template "Enhancement", requirement table, ADR if the design changes |
| Preventive | Reduce the chance of future failure | Dependabot weekly pull requests; weekly vulnerability audit and test run (`scheduled-maintenance.yml`); golden-run regression check; ruff, mypy and the import-rule check on every push | Calendar | Workflows, `TEST_SUMMARY_REPORT.md` |

## 2. Schedule

| Frequency | Task | Owner | Evidence |
|---|---|---|---|
| Every push | CI: lint, types, import rules, tests on Ubuntu and Windows, coverage gate 80% | Automated | CI run |
| Every pull request to `develop` or `main` | Integration workflow: real Chromium tests, system tests, container build | Automated | Integration run |
| Weekly (Monday) | Dependabot pull requests; scheduled workflow: `pip-audit`, outdated list, default tests | Automated, maintainer merges | Pull requests, `maintenance-findings` artifact |
| Before each release | `scripts/run_test_levels.py`, release checklist | Maintainer | `TEST_SUMMARY_REPORT.md`, `RELEASE_CHECKLIST.md` |
| Quarterly | Re-run the live-model evaluation (cost about USD 0.07 per full pass in this project), check the model name and prices, review limitations | Maintainer | `evaluation/results/` |
| On a provider or browser notice | Change request issue, test on a branch, update pins | Maintainer | Issue, changelog |

## 3. Version, defect and enhancement management

- **Versioning:** semantic versions (`MAJOR.MINOR.PATCH`, release candidates as `-rcN`). The package version, the changelog section and the tag must match; the release workflow refuses a tag that does not (this caught a real mistake, D-007).
- **Defects:** raise a bug issue, reproduce it with a test first, fix, record it in `DEFECT_LOG.md` with the commit and the regression test. A fix that changes a metric definition keeps the earlier published figure and says so (ADR-048).
- **Enhancements and change requests:** raise an issue with the requirement and the tier; a change to the approved architecture needs an ADR in `docs/adr/` first. Work is done on `develop` (ADR-028); `main` changes only by pull request at submission.
- **Configuration management:** Git holds the source, tests, documents and prompts (versioned prompt files such as `ra-v2`, `sg-v2`, `fa-v1`); dependencies are pinned in `requirements*.txt`; settings come from environment variables and `.env.example`; database changes use numbered schema migrations; `evaluation/golden/golden_run.json` fixes the expected pipeline outcome and is changed only with a reason in the commit.
- **Rollback:** check out the previous tag; published tags are not moved (the single exception, ADR-044, is recorded).

## 4. Risks after deployment

Probability and impact are rated Low, Medium or High by the author (a judgement, not a measurement). The response is one of avoid, mitigate, transfer or accept, as in the course reading on project risk (Oguz, 2025, Chapter 10).

| Risk | Probability | Impact | Consequence | Response | Control | Residual |
|---|---|---|---|---|---|---|
| The model provider changes a model, price or behaviour | Medium | High | Output quality or cost changes without a code change | Mitigate | Model name and prices are settings; replay cache; mock provider for tests; quarterly live evaluation; labelled fallback when calls fail (D-009) | Quality drift between evaluations goes unnoticed |
| A dependency has a known vulnerability or a breaking release | Medium | High | Security exposure or failing build | Mitigate | Pinned versions, `pip-audit` in CI and weekly, Dependabot | A new vulnerability is open until the next Monday |
| Platform images or action runtimes are retired | High (already seen) | Medium | CI fails or warns | Mitigate | Weekly scheduled run on the current image, Dependabot for actions | Short outage of CI possible |
| A browser update changes behaviour | Medium | Medium | Execution tests fail | Mitigate | Playwright pinned, integration and system tests on every pull request | Selenium is untested in a real browser (L-001) |
| The tested application changes | High | Medium | Locators break | Mitigate | Self-Healing Engine proposes repairs; a person approves; intent guard refuses opposite actions | Text rewordings repaired in 2 of 7 trials (L-004) |
| Personal or secret data reaches a prompt or a report | Low | High | Privacy breach | Avoid | Use only public demo applications and synthetic data; masking layer, injection screen, no secrets in the repository, `.env` ignored | Needs review by the data protection function before any use on real data |
| One maintainer, no independent reviewer | High | Medium | Unreviewed changes, lost knowledge | Accept | Documented handoff (`RESUME_HERE.md`), CI as a second pair of eyes, ADR log | Judgement is the author's alone (ADR-047) |
| Documentation drifts from the code | Medium | Low | Misleading guidance | Accept | Matrix and test summary are generated; defect-log test; release checklist | Narrative documents need manual review |

Transfer (insurance, a vendor service level) is not used: the project has no contract or support agreement, so no risk can be passed to a third party.

## 5. Limits of this plan

It assumes a small prototype used by its author. It does not give a service-level target, an on-call process or a support desk. Use on real client systems would need a security review and a data protection assessment by the responsible internal functions first.
