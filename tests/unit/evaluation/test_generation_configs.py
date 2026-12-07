"""The generation evaluation rows: sg-v1, sg-v2 and the page-flow rows sg-v3 (FR-12, FR-16).

``--only`` runs a subset (so the published sg-v1 and sg-v2 rows are not overwritten), sg-v2
rows are produced with ``--no-page-flow`` so they stay comparable, and the sg-v3 rows are
read from their own CSV and labelled as a development-set result.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from test_results import trial  # type: ignore[import-not-found]

from aitaf.cli import main
from aitaf.evaluation import commands
from aitaf.evaluation.generation_eval import write_generation_csv
from aitaf.evaluation.results import build_markdown, write_results


def _capture(monkeypatch: pytest.MonkeyPatch) -> list[tuple[str, bool, bool]]:
    calls: list[tuple[str, bool, bool]] = []

    def fake(name: str, **kw: object):  # type: ignore[no-untyped-def]
        calls.append((name, bool(kw["live"]), bool(kw["page_flow"])))
        return trial(config=name)

    monkeypatch.setattr(commands, "run_generation_trial", fake)
    return calls


@pytest.mark.blackbox
def test_only_selects_the_page_flow_rows_and_turns_the_flow_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls = _capture(monkeypatch)
    out = tmp_path / "g3.csv"
    assert main(["evaluate", "generate", "--only", "sg-v3", "--live", "--out", str(out)]) == 0
    assert calls == [("sg-v3 mock", False, True), ("sg-v3 live", True, True)]
    assert out.is_file()


@pytest.mark.whitebox
def test_the_default_rows_keep_sg_v1_and_sg_v2_without_page_flow(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls = _capture(monkeypatch)
    assert main(["evaluate", "generate", "--out", str(tmp_path / "g.csv")]) == 0
    assert calls == [
        ("sg-v1 mock", False, False),
        ("sg-v2 mock", False, False),
        ("sg-v3 mock", False, True),
    ]


@pytest.mark.blackbox
def test_the_report_reads_the_page_flow_rows_and_says_they_are_not_independent(
    tmp_path: Path,
) -> None:
    rows = [trial(config="sg-v2 mock")]
    write_generation_csv(rows, tmp_path / "generation.csv")
    write_generation_csv(
        [trial(config="sg-v3 mock", executable=45)], tmp_path / "generation_v3.csv"
    )
    # the other inputs are optional; only the generation section is checked here
    text = build_markdown([], {}, rows + [trial(config="sg-v3 mock", executable=45)], [])
    assert "**sg-v3 mock** (provider: mock, page context: yes, page flow: yes" in text
    assert "not independent" in text
    assert "**sg-v2 mock** (provider: mock, page context: yes)" in text
    assert callable(write_results)
