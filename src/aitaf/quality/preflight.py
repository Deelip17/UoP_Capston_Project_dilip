"""Pre-demo check: is this machine ready to run the demonstration (FR-34, NFR-05, NFR-20)?

Checks the Python version, the installed package, the browser, the provider setting and the
demo input files, and prints one OK, WARN or FAIL line each. Nothing is changed and nothing
leaves the machine; the API key is never printed.

Run: ``python scripts/demo_preflight.py``.
"""

from __future__ import annotations

import os
import subprocess
import sys
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEMO_FILES = (
    "data/requirements/demo_requirements.md",
    "data/dom/shop/login.html",
    "data/dom/shop/products.html",
)
_BROWSER_CHECK = (
    "from playwright.sync_api import sync_playwright\n"
    "with sync_playwright() as p:\n"
    "    b = p.chromium.launch(); b.new_page().set_content('<p>ok</p>'); b.close()\n"
)


@dataclass(frozen=True)
class Check:
    status: str  # OK, WARN or FAIL
    name: str
    detail: str


def check_python(version: tuple[int, int] | None = None) -> Check:
    found = version or (sys.version_info.major, sys.version_info.minor)
    ok = found >= (3, 12)
    return Check("OK" if ok else "FAIL", "Python", f"{found[0]}.{found[1]} (3.12 or newer needed)")


def check_package() -> Check:
    try:
        from aitaf import __version__
    except ImportError:
        return Check("FAIL", "aitaf package", "not installed; run: pip install -e . --no-deps")
    return Check("OK", "aitaf package", f"version {__version__}")


def check_provider(env: Mapping[str, str]) -> Check:
    provider = env.get("LLM_PROVIDER", "mock").strip().lower() or "mock"
    if provider == "mock":
        return Check("OK", "LLM provider", "mock (deterministic, free, offline)")
    return Check(
        "WARN",
        "LLM provider",
        f"'{provider}': a live model costs money and can fail on camera; "
        "set LLM_PROVIDER=mock for the recording",
    )


def check_files(root: Path = ROOT, names: Sequence[str] = DEMO_FILES) -> list[Check]:
    return [
        Check(
            "OK" if (root / n).is_file() else "FAIL",
            "file",
            n + ("" if (root / n).is_file() else " is missing"),
        )
        for n in names
    ]


def check_browser() -> Check:
    try:
        process = subprocess.run(
            [sys.executable, "-c", _BROWSER_CHECK],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return Check("FAIL", "Chromium", "did not start within 120 s")
    if process.returncode == 0:
        return Check("OK", "Chromium", "starts and renders a page")
    return Check("FAIL", "Chromium", "does not start; run: python -m playwright install chromium")


def run_checks(env: Mapping[str, str] | None = None) -> list[Check]:
    return [
        check_python(),
        check_package(),
        check_provider(env if env is not None else os.environ),
        *check_files(),
        check_browser(),
    ]


def main(argv: Sequence[str] | None = None) -> int:
    checks = run_checks()
    for c in checks:
        print(f"{c.status:4}  {c.name}: {c.detail}")
    failed = sum(1 for c in checks if c.status == "FAIL")
    warned = sum(1 for c in checks if c.status == "WARN")
    print(f"\n{len(checks) - failed - warned} ok, {warned} warning(s), {failed} failure(s)")
    print(
        "ready to record" if not failed and not warned else "fix the lines above before recording"
    )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
