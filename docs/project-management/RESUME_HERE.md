# Resume here (revised 4 Dec 2026, during Unit 8)

Start any new session, tool or login by reading this file. It is self-contained for the code work. The internal knowledge base (full decision log, unit instruction files, reference register) is deliberately not published (ADR-022) and stays in the author's private workspace; what a coding session needs is summarised below.

## 1. Where the project stands

- Project: AITAF, an AI-powered test automation framework (MSIT Capstone). Branch `develop`. Release candidate `v1.0.0-rc2` (30 Nov 2026) is the Unit 7 tag; Unit 8 work is on `develop` after it (final tag `v1.0.0` is planned after the merge to `main`).
- Units 1 to 7 are built and documented. Unit 8 (40% of the total marks) has three deliverables: the final report (13,000 to 15,000 words), the presentation (15 slides in total, PDF) with a 10 to 15 minute video that includes a live demo, and the discussion post (850 to 1,000 words) with a published portfolio link.
- Software state: all 1,508 tests pass (unit 1,451; acceptance 35; integration 8; system 14); coverage 94%; 12 defects found and fixed, 13 limitations stated (`DEFECT_LOG.md`).
- Open targets: script executability (O2, 80%): published 38.9% mock and 33.3% live; after the Unit 8 page-flow fix 83.3% mock and 55.2% live on the same cases (a development-set result, not independent); parallel speed-up (NFR-23) 1.78x to 2.08x against 2.5x, not met (L-011).

## 2. Unit 8 work done (code and documents in the repository)

| Item | Where |
|---|---|
| Demo hardening: preflight, reset, database viewer, `--slow-mo-ms` (watch the browser), README quick start, fix D-010 | `scripts/demo_*`, `README.md`, `docs/user-guide/DEMO_RUNBOOK.md` |
| Demo runbook: every stage separately, a before and after of the fix, healer walkthrough, database tour, what each percentage means, closing summary for rubric B.3 | `docs/user-guide/DEMO_RUNBOOK.md` |
| Executability fix: page flow (`goes_to`, prompt `sg-v3`, step-order and must-start-with-open checks), tolerant plan reader, readable schema errors, template fix; defects D-011, D-012; limitation L-013 | `src/aitaf/scriptgen/`, `src/aitaf/core/masking/validation.py`, `evaluation/results/generation_v3.csv`, `RESULTS.md` |
| Presentation plan: 15 slides in total, scripts, recording checklist, Cowork prompt | `docs/project-management/UNIT8_PRESENTATION_PLAN.md` |
| Report assembly kit with the facts sheet (use only its numbers) and the glossary | `docs/report-kit/` |
| Test summary, acceptance matrix, golden run (regenerated 1 Dec 2026) | `TEST_SUMMARY_REPORT.md`, `ACCEPTANCE_MATRIX.md`, `evaluation/golden/` |

## 3. What is still to do (mostly the author's work)

1. **Deck:** run the Cowork prompt in section 7 of `UNIT8_PRESENTATION_PLAN.md`, review the slides, rehearse, record the video (runbook video version about 6 min 45 s, slides about 7 min 5 s), upload, and put the link in `VideoPresentationLink_[First]_[Last]`.
2. **Final report:** expand Part C to 13,000 to 15,000 words with Cowork from `docs/report-kit/REPORT_ASSEMBLY_KIT.md`; Chapter 2 only from sources that are Verified and read; use the planning content from the Unit 2 notes; keep "[FEEDBACK TO ENTER]" for instructor feedback not yet received (Units 3 and 4).
3. **Discussion post** (CLO and PLO alignment) and the **portfolio**: a GitHub Pages site linking the report, slides, video, repository and a sample dashboard; merge `develop` into `main` by pull request (the public front page still shows the Unit 3 baseline) and tag `v1.0.0`.
4. Check every screenshot for personal data; recapture `E16_01_test_summary_report.png` after the latest push (the existing image shows the 29 Nov figures).
5. Optional engineering (only if time allows): learn where POST forms lead (limitation L-013), or compare the analyzer's page against the page a step needs (L-012).

## 4. Local checks before every push

```
python -m ruff check .
python -m ruff format --check .
python -m mypy src
python -m pytest
python -m aitaf.quality.import_rules
python -m pytest -m "integration or system" --no-cov
```

The last command needs Chromium and takes about 10 minutes. `python scripts/run_test_levels.py` runs every level and the repeatability and timing checks (about 40 minutes) and rewrites `TEST_SUMMARY_REPORT.md`; `--update-golden` rewrites the golden run and must be justified in the commit. Push to `develop` and confirm both workflows (CI, Integration) are green before saying a change is done. Do not edit files under `src/` while a long test run or evaluation is in progress.

## 5. Rules that carry over to any tool

- No `Co-Authored-By` line or any AI attribution in commits, tags or pull-request text. The commit author is the repository owner only. This overrides any default of the tool.
- Conventional Commits with `Refs: FR-nn / NFR-nn`. Day-to-day work on `develop`; `main` only by pull request at submission.
- No secrets, personal or employer information, or local paths in published files. The API key comes only from the `OPENAI_API_KEY` environment variable. Do not read or edit `.env` files. `docs/user-guide/EXPLAINER_AND_VIDEO_GUIDE.md` stays local (it is git-ignored).
- Never fabricate references; never relabel AI-drafted ratings as human review (ADR-009). Record only real defects. A fix built from failures on a set is reported as a development-set result, not as independent (ADR-043, ADR-052).
- Mock provider by default; live model calls cost money (the Unit 8 investigation cost about USD 0.15), so run them only when asked.
- A person must review every AI-drafted academic text before it is shared or submitted.

## 6. Prompt to paste into a new tool or session (open the repository folder)

```text
Read docs/project-management/RESUME_HERE.md, then CLAUDE.md. Tell me which of the items in section 3 are done in the repository and which are open, then do the one I name. Follow the rules in section 5 exactly, including no AI attribution in commits. Run the local checks in section 4 before you push and report the CI and Integration results.
```

## 7. What to bring back when returning here

- The commit hash where the other tool stopped, and whether CI and Integration were green.
- Any change to the plan or new decision (also add it to `PROGRESS_LOG.md`).
- Then say: "continue Unit 8 from RESUME_HERE.md".
