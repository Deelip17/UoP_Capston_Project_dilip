# Release checklist

Use for every tagged version (release candidates included). Tick each line in the pull request or in the commit message body; a release that skips a line says which and why.

1. `develop` is up to date and the working tree is clean.
2. Local checks pass: `ruff check .`, `ruff format --check .`, `mypy src`, `python -m aitaf.quality.import_rules`, `pytest` (coverage gate 80%), `pytest -m "integration or system"`.
3. `python scripts/run_test_levels.py` was run; `docs/project-management/TEST_SUMMARY_REPORT.md` is regenerated and any difference from the golden run is explained (never update the golden run just to make a difference go away).
4. `aitaf.__version__` and the new `CHANGELOG.md` section match the tag (the release workflow refuses a mismatch).
5. `DEFECT_LOG.md`, `ACCEPTANCE_MATRIX.md` and `evidence/EVIDENCE_REGISTER.md` are current.
6. Push to `develop`; CI and Integration are green on that commit.
7. Create the tag on that commit (`vMAJOR.MINOR.PATCH` or `-rcN`) and push it; the release workflow publishes the wheel and the evidence bundle.
8. Check the release page: assets are present and the notes come from the changelog.
9. Rollback if needed: check out the previous tag, open a change request issue, record the reason in the progress log. Published tags are never moved except by an explicit decision recorded as an ADR (see ADR-044 for the one exception).
