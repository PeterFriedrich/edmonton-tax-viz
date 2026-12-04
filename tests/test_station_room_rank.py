"""scripts/station_room_rank.py: the station ranking's known rules, band and no-drop paths."""

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import station_room_rank as srr  # noqa: E402

COLS = ["station", "dist_lrt_m", "scale_known_frac", "permitted_far_any", "far_est_frac", "built_far_known"]


def _cells(rows):
    return pd.DataFrame(rows, columns=COLS)


def _known(station, far, built, est=1.0, n=srr.MIN_KNOWN):
    return [(station, 300.0, 1.0, far, est, built)] * n


def test_rules_match_the_app():
    """The ranking's thresholds are the lens's; drift would rank on a rule the map doesn't draw."""
    html = (ROOT / "web" / "index.html").read_text()
    assert float(re.search(r"const SCALE_KNOWN_MIN = ([\d.]+);", html)[1]) == srr.SCALE_KNOWN_MIN
    far_steps = [float(v) for v in re.search(r"const FAR_STEPS = \[([^\]]+)\]", html)[1].split(",")]
    assert far_steps[0] == srr.LOW_FAR
    room_steps = [float(v) for v in re.search(r"const ROOM_STEPS = \[([^\]]+)\]", html)[1].split(",")]
    assert room_steps[1] == srr.LOW_ROOM_PCT
    # The known rules themselves, as the app writes them; summarise() mirrors these.
    flat = re.sub(r"\s+", " ", html)
    assert re.search(r"const farKnown = d => \{ const k = d\[gridData\.columns\.scale_known_frac\]; "
                     r"return k != null && k >= SCALE_KNOWN_MIN && d\[gridData\.columns\.permitted_far_any\] != null; \};", flat)
    assert re.search(r"const roomKnown = d => farKnown\(d\) && d\[gridData\.columns\.built_far_known\] != null && "
                     r"d\[gridData\.columns\.permitted_far_any\] > 0;", flat)


def test_unknown_scale_and_null_built_are_not_counted():
    rows = _known("A", 1.35, 0.2)
    rows += [("A", 300.0, 0.4, 1.35, 1.0, 0.0)]      # scale known on < half: not far-known
    rows += [("A", 300.0, 1.0, 1.35, 1.0, None)]     # null built: far-known, never 0% built
    s = srr.summarise(_cells(rows), 600, ["A"]).set_index("station")
    assert s.at["A", "cells"] == srr.MIN_KNOWN + 2
    assert s.at["A", "far_known"] == srr.MIN_KNOWN + 1
    assert s.at["A", "room_known"] == srr.MIN_KNOWN
    assert s.at["A", "median_room_pct"] == pytest.approx(100 * 0.2 / 1.35)


def test_band_is_dist_lrt_m_and_unreachable_cells_are_counted():
    rows = _known("A", 1.35, 0.2)
    rows += [("A", 601.0, 1.0, 9.0, 0.0, 0.1)]       # outside the band
    rows += [(np.nan, 100.0, 1.0, 9.0, 0.0, 0.1)]    # in band, no station reachable
    s = srr.summarise(_cells(rows), 600, ["A"])
    assert s.set_index("station").at["A", "cells"] == srr.MIN_KNOWN
    assert s.attrs["unassigned"] == 1
    assert s.attrs["cells_in_band"] == srr.MIN_KNOWN + 1


def test_station_with_no_cells_reaches_not_ranked():
    s = srr.summarise(_cells(_known("A", 1.35, 0.2)), 600, ["A", "Empty"])
    assert s.set_index("station").at["Empty", "cells"] == 0
    out = srr.render(s, 600, "2026-01-01")
    not_ranked = out.split("### Not ranked")[1]
    assert "| Empty | both | 0 | 0 | 0 |" in not_ranked
    assert "| A |" not in not_ranked


def test_two_lists_sort_on_their_own_question():
    rows = _known("LowZoned", 1.35, 0.27)                 # 20% built of a small envelope
    rows += _known("HighZoned", 6.0, 0.30, est=0.0)       # 5% built of a big one
    rows += _known("Few", 1.0, 0.1, n=srr.MIN_KNOWN - 1)  # too few known cells to rank
    s = srr.summarise(_cells(rows), 600, ["LowZoned", "HighZoned", "Few"])
    uz, uz_out = srr.underzoned(s)
    ub, ub_out = srr.underbuilt(s)
    assert list(uz["station"]) == ["LowZoned", "HighZoned"]
    assert list(ub["station"]) == ["HighZoned", "LowZoned"]
    assert list(uz_out["station"]) == list(ub_out["station"]) == ["Few"]


def test_not_ranked_says_which_list():
    """Ranked on floor area but short of known built FAR: missing from the underbuilt list only."""
    rows = _known("Half", 1.35, 0.2, n=srr.MIN_KNOWN - 1)
    rows += [("Half", 300.0, 1.0, 1.35, 1.0, None)]
    s = srr.summarise(_cells(rows), 600, ["Half"])
    not_ranked = srr.render(s, 600, "2026-01-01").split("### Not ranked")[1]
    assert "| Half | underbuilt | 10 | 10 | 9 |" in not_ranked


def test_write_section_keeps_hand_prose(tmp_path):
    doc = tmp_path / "d.md"
    doc.write_text(f"intro\n{srr.BEGIN}\nold\n{srr.END}\noutro\n")
    srr.write_section(doc, "new\n")
    assert doc.read_text() == f"intro\n{srr.BEGIN}\nnew\n{srr.END}\noutro\n"


def test_underbuilt_estimated_share_uses_the_rows_own_cells():
    """A far-known cell with no built FAR is not in the underbuilt row, so its estimate isn't either."""
    rows = _known("A", 1.35, 0.2, est=0.0)
    rows += [("A", 300.0, 1.0, 9.0, 1.0, None)] * (srr.MIN_KNOWN + 1)  # estimated, no built FAR
    s = srr.summarise(_cells(rows), 600, ["A"])
    ub = srr.render(s, 600, "2026-01-01").split("### Underbuilt")[1].split("###")[0]
    assert "| 1 | A | 21 | 10 (48%) | 0% | 15% | 100% | 1.35 |" in ub
    uz = srr.render(s, 600, "2026-01-01").split("### Underzoned")[1].split("###")[0]
    assert "| 1 | A | 21 | 21 (100%) | 52% | 48% | 9.00 |" in uz
