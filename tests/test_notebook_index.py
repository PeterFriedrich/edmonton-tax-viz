"""The hand-written /notebooks/ index must quote each page's own run.

Its dates and check counts lagged five of the pages it links to for up to four
months (docs/FINDINGS_public_build_cold_read.md finding 4).
"""

import html
import re
from pathlib import Path

import pytest

PAGES = Path(__file__).resolve().parents[1] / "web" / "notebooks"
INDEX = (PAGES / "index.html").read_text(encoding="utf-8")
ENTRIES = {
    href: (date, int(passed), int(total))
    for href, date, passed, total in re.findall(
        r'<a class="report" href="([^"]+)">(?:(?!</li>).)*?'
        r"re-verified (\d{4}-\d\d-\d\d) · (\d+) of (\d+) invariants",
        INDEX, re.DOTALL)
}
STAMP = re.compile(r"re-executed against live data (\d{4}-\d\d-\d\d) \(UTC\)")


def _text(page: Path) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", page.read_text(encoding="utf-8")))


def test_every_dated_page_has_a_dated_entry():
    dated = {p.name for p in PAGES.glob("*.html") if STAMP.search(_text(p))}
    assert dated and dated == set(ENTRIES)


@pytest.mark.parametrize("href", sorted(ENTRIES))
def test_index_quotes_the_page(href):
    text = _text(PAGES / href)
    # Some notebooks print each verdict twice, so count distinct claims.
    verdicts = set(re.findall(r"^\s*\[(PASS|FAIL)\] (.+)$", text, re.MULTILINE))
    passed = sum(v == "PASS" for v, _ in verdicts)
    assert ENTRIES[href] == (STAMP.search(text).group(1), passed, len(verdicts))
