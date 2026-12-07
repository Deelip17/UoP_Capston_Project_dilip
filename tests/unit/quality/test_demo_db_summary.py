"""The demo database viewer expands stored records and refuses unknown tables (read-only)."""

from __future__ import annotations

import importlib.util
import json
import sqlite3
from pathlib import Path
from types import ModuleType

import pytest

SCRIPT = Path(__file__).resolve().parents[3] / "scripts" / "demo_db_summary.py"


def load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("demo_db_summary", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def db(tmp_path: Path) -> Path:
    path = tmp_path / "d.db"
    with sqlite3.connect(path) as conn:
        conn.execute(
            "CREATE TABLE healing_events (id INTEGER, run_id TEXT, event_id TEXT, record TEXT)"
        )
        record = {
            "loc_id": "shop.password",
            "outcome": "proposed",
            "confidence": 0.62,
            "approved": False,
        }
        conn.execute("INSERT INTO healing_events VALUES (1, 'r', 'e1', ?)", (json.dumps(record),))
    return path


@pytest.mark.blackbox
def test_a_table_view_shows_the_fields_stored_inside_the_record(
    db: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert load().main(["x", str(db), "--table", "healing_events"]) == 0
    out = capsys.readouterr().out
    assert "shop.password" in out and "proposed" in out and "0.62" in out


@pytest.mark.blackbox
def test_row_counts_are_listed_without_a_table_name(
    db: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert load().main(["x", str(db)]) == 0
    assert "healing_events" in capsys.readouterr().out


@pytest.mark.whitebox
def test_an_unknown_table_or_database_is_an_error_not_a_crash(
    db: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    module = load()
    assert module.main(["x", str(db), "--table", "nope; DROP TABLE x"]) == 2
    assert module.main(["x", str(tmp_path / "missing.db")]) == 2
    assert "no table" in capsys.readouterr().err
