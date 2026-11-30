"""The report assembly kit points only at files that exist (NFR-20, ADR-050)."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
KIT = ROOT / "docs" / "report-kit" / "REPORT_ASSEMBLY_KIT.md"
_PATH = re.compile(r"`((?:docs|evaluation|evidence|src|scripts)/[\w./-]+)`")
_NAME = re.compile(r"`([A-Z_0-9]+\.md)`")
_KNOWN = {"CHAPTER2_SOURCE_MAP.md", "GLOSSARY.md"}


@pytest.mark.blackbox
def test_every_path_named_in_the_kit_exists() -> None:
    text = KIT.read_text(encoding="utf-8")
    missing = [p for p in _PATH.findall(text) if not (ROOT / p.rstrip("/")).exists()]
    assert missing == []


@pytest.mark.blackbox
def test_every_named_document_exists_somewhere_under_docs_or_the_root() -> None:
    text = KIT.read_text(encoding="utf-8")
    private = {"PROJECT_DECISIONS.md", "GIT_STRATEGY.md"}  # private workspace or other folder
    for name in set(_NAME.findall(text)) - private:
        found = list(ROOT.rglob(name))
        assert found or name in _KNOWN, name


@pytest.mark.whitebox
def test_the_kit_has_a_facts_sheet_and_a_chapter_budget() -> None:
    text = KIT.read_text(encoding="utf-8")
    assert "## 2. Chapter map and word budget" in text
    assert "## 3. Facts sheet" in text and "1,466" in text
