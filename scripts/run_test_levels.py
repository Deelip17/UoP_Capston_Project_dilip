"""Run every test level and write the test summary report (U7-4, ADR-046).

Usage: ``python scripts/run_test_levels.py [--levels unit,system] [--runs 5] [--scaling]``.
The logic lives in ``aitaf.quality.levels`` so it can be unit-tested.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from aitaf.quality.levels import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
