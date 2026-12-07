"""Look inside a demo database without a database tool (read-only), for the demo video.

Row counts:   ``python scripts/demo_db_summary.py reports/demo/full.db``
One table:    ``python scripts/demo_db_summary.py reports/demo/full.db --table healing_events``
Own columns:  ``... --table test_results --fields tc_id,status,error_text --limit 5``
"""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path

# Columns worth showing first for each table (names inside the stored record are expanded).
DEFAULT_FIELDS = {
    "runs": ("run_id", "status", "provider"),
    "requirements": ("req_id", "risk", "ambiguity_flags", "prompt_version"),
    "test_cases": ("tc_id", "req_id", "review_status", "title"),
    "scripts": ("script_id", "tc_id", "framework", "validation_result"),
    "locators": ("loc_id", "version", "primary"),
    "test_results": ("tc_id", "status", "attempts", "error_type"),
    "healing_events": ("loc_id", "strategy_used", "outcome", "confidence", "approved"),
    "failure_analyses": ("tc_id", "category", "cluster_id", "source", "root_cause"),
    "llm_audit": ("component", "provider", "model", "status", "mock"),
    "metric_samples": ("component", "operation", "duration_ms", "cost_usd"),
}
WIDTH = 46


def table_names(conn: sqlite3.Connection) -> list[str]:
    return [
        name
        for (name,) in conn.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
        )
        if not name.startswith(("sqlite_", "schema"))
    ]


def rows_of(conn: sqlite3.Connection, table: str) -> list[dict[str, object]]:
    """Every row as a flat dictionary; a stored JSON ``record`` is expanded into its fields."""
    conn.row_factory = sqlite3.Row
    out: list[dict[str, object]] = []
    for row in conn.execute(f'SELECT * FROM "{table}"'):
        flat: dict[str, object] = {k: row[k] for k in row.keys() if k != "record"}  # noqa: SIM118
        if "record" in row.keys():  # noqa: SIM118
            try:
                flat.update(json.loads(row["record"]))
            except (TypeError, ValueError):
                flat["record"] = row["record"]
        out.append(flat)
    return out


def show(rows: list[dict[str, object]], fields: tuple[str, ...], limit: int) -> None:
    print(
        "  ".join(
            f"{name:<{WIDTH if name in ('title', 'root_cause', 'primary') else 18}}"
            for name in fields
        )
    )
    for row in rows[:limit]:
        cells = []
        for name in fields:
            text = " ".join(str(row.get(name, "")).split())
            width = WIDTH if name in ("title", "root_cause", "primary") else 18
            cells.append(f"{text[: width - 1] + chr(8230) if len(text) > width else text:<{width}}")
        print("  ".join(cells))
    if len(rows) > limit:
        print(f"... {len(rows) - limit} more row(s); use --limit to see more")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("db", type=Path, help="path to the database file")
    parser.add_argument("--table", help="show the rows of one table")
    parser.add_argument("--fields", help="comma-separated column names to show")
    parser.add_argument("--limit", type=int, default=8, help="rows to show (default 8)")
    args = parser.parse_args(argv[1:])
    if not args.db.is_file():
        print(f"error: {args.db} not found", file=sys.stderr)
        return 2
    with sqlite3.connect(f"file:{args.db.as_posix()}?mode=ro", uri=True) as conn:
        tables = table_names(conn)
        if args.table is None:
            for name in tables:
                count = conn.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
                if count:
                    print(f"{name:24} {count:6} rows")
            return 0
        if args.table not in tables:
            print(f"error: no table {args.table!r}; tables: {', '.join(tables)}", file=sys.stderr)
            return 2
        rows = rows_of(conn, args.table)
    fields = tuple(args.fields.split(",")) if args.fields else DEFAULT_FIELDS.get(args.table, ())
    if not fields and rows:
        fields = tuple(list(rows[0])[:5])
    print(f"{args.table}: {len(rows)} row(s)")
    show(rows, fields, args.limit)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
