"""Print how many rows each table of a demo database holds (read-only), for the demo video.

Usage: ``python scripts/demo_db_summary.py reports/demo/full.db``.
"""

from __future__ import annotations

import sqlite3
import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    if len(argv) != 2 or not Path(argv[1]).is_file():
        print("usage: python scripts/demo_db_summary.py PATH_TO_DB", file=sys.stderr)
        return 2
    with sqlite3.connect(f"file:{Path(argv[1]).as_posix()}?mode=ro", uri=True) as conn:
        tables = [
            name
            for (name,) in conn.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
            )
            if not name.startswith(("sqlite_", "schema"))
        ]
        for name in tables:
            count = conn.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
            if count:
                print(f"{name:24} {count:6} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
