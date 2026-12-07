"""Checks on the static portfolio site in ``site/`` (Unit 8, portfolio).

The site is published to GitHub Pages, so it must not leak personal data, must
not link to files that are missing, and must meet basic accessibility rules
(alternative text, a language, one top-level heading).
"""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path

import pytest

SITE = Path(__file__).resolve().parents[3] / "site"
PAGE = SITE / "index.html"

pytestmark = pytest.mark.whitebox


class _Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.images: list[dict[str, str | None]] = []
        self.links: list[str] = []
        self.h1 = 0
        self.lang: str | None = None
        self.ids: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "h1":
            self.h1 += 1
        if tag == "img":
            self.images.append(a)
        if tag in ("a", "link") and a.get("href"):
            self.links.append(a["href"] or "")
        if a.get("id"):
            self.ids.add(a["id"] or "")


@pytest.fixture(scope="module")
def page() -> _Page:
    parser = _Page()
    parser.feed(PAGE.read_text(encoding="utf-8"))
    return parser


def test_page_has_language_title_and_one_h1(page: _Page) -> None:
    text = PAGE.read_text(encoding="utf-8")
    assert page.lang == "en"
    assert "<title>" in text
    assert page.h1 == 1


def test_every_image_has_real_alternative_text_and_exists(page: _Page) -> None:
    assert page.images, "the page should show pictures"
    for img in page.images:
        alt = (img.get("alt") or "").strip()
        assert len(alt.split()) >= 5, f"alt text too short for {img.get('src')}"
        assert (SITE / (img.get("src") or "missing")).is_file(), img.get("src")


def test_local_links_and_anchors_resolve(page: _Page) -> None:
    for href in page.links:
        if href.startswith(("http://", "https://")):
            continue
        if href.startswith("#"):
            assert href[1:] in page.ids, f"missing anchor {href}"
        else:
            assert (SITE / href).is_file(), f"missing file {href}"


def test_external_links_are_https(page: _Page) -> None:
    for href in page.links:
        assert not href.startswith("http://"), href


def test_site_has_no_personal_or_secret_text() -> None:
    forbidden = ["dchennap", "capgemini", "c:\\users", "onedrive", "api_key", "sk-"]
    for path in (PAGE, SITE / "style.css"):
        text = path.read_text(encoding="utf-8").lower()
        for word in forbidden:
            assert word not in text, f"{word!r} found in {path.name}"
    assert "@" not in PAGE.read_text(encoding="utf-8"), "no e-mail address on the page"


def test_site_states_limits_next_to_results() -> None:
    text = PAGE.read_text(encoding="utf-8")
    assert "met only by the mock" in text
    assert "not met" in text
