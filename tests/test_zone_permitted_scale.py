"""Shape checks on data/zone_permitted_scale.json, the hand-entered bylaw limits.

The values themselves are checked by reading the bylaw page (DATA.md §22); what
a test can catch is a transcription slip that contradicts the file itself.
"""
import json
import logging
import math
import re
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, "src")
from load_zoning import ZONE_CATEGORY, permitted_scale

PATH = Path(__file__).resolve().parent.parent / "data" / "zone_permitted_scale.json"
CODES = json.loads(PATH.read_text())["codes"]
FORMS = ("max_height_m", "by_modifier", "from_map_modifiers")


def test_every_code_is_a_known_developed_zone():
    for code in CODES:
        assert ZONE_CATEGORY.get(code) in ("res", "com", "mix"), code


def test_each_code_states_its_limit_in_exactly_one_form():
    for code, entry in CODES.items():
        forms = [f for f in FORMS if f in entry]
        assert len(forms) == 1, (code, forms)


def test_limits_are_positive_or_explicitly_absent():
    for code, entry in CODES.items():
        rows = entry["by_modifier"].values() if "by_modifier" in entry else [entry]
        for row in rows:
            if "max_height_m" in row:
                assert row["max_height_m"] > 0, code
                # "no_limit" = the bylaw sets none; null would read as unknown.
                assert row["max_far"] == "no_limit" or row["max_far"] > 0, code


def test_map_modifier_codes_read_height_from_h_and_far_from_f():
    for code, entry in CODES.items():
        if "from_map_modifiers" in entry:
            assert entry["from_map_modifiers"] == {"max_height_m": "h", "max_far": "f"}, code


def test_limits_are_the_zone_base_not_bonuses_or_use_allowances():
    # DECISIONS 2026-11-30: hotel height (30 m), the CG residential FAR cap (2.0)
    # and the inclusive-design FAR bonuses depend on the project, not the zone.
    assert CODES["CB"]["max_height_m"] == CODES["CG"]["max_height_m"] == 16.0
    assert CODES["CG"]["max_far"] == 3.5
    assert CODES["RM"]["by_modifier"]["h16"]["max_far"] == 2.3
    assert CODES["RL"]["by_modifier"]["h50"]["max_far"] == 4.5


def test_a_height_modifier_matches_the_height_it_maps_to():
    # The map writes the height into the code (RM h23 = 23 m), so a row keyed h23
    # that says 28 m is a slip from copying the bylaw table, not a reading of it.
    for code, entry in CODES.items():
        for mod, row in entry.get("by_modifier", {}).items():
            m = re.fullmatch(r"h(\d+(?:\.\d+)?)", mod)
            assert m, (code, mod)
            assert row["max_height_m"] == float(m.group(1)), (code, mod)


# --- permitted_scale: raw zone string -> limits (T-123 step 2) --------------


def _scale(*codes):
    return permitted_scale(pd.Series(list(codes), dtype=object))


def test_resolves_each_of_the_three_forms():
    out = _scale("RS", "RM h23", "MU h45 f7 cf")
    assert out["permitted_h_m"].tolist() == [9.5, 23.0, 45.0]
    assert math.isnan(out["permitted_far"][0]) and out["far_no_limit"][0]
    assert out["permitted_far"][1:].tolist() == [3.0, 7.0]
    assert not out["far_no_limit"][1:].any()


def test_unknown_scale_is_never_defaulted(caplog):
    caplog.set_level(logging.INFO, logger="load_zoning")
    cases = ["", "  ", "RM", "RM h99", "RS h12", "MU h16", "MU h16 f3 xx", "RM h16 cf",
             "DC2 (1234)", None]
    out = _scale(*cases)
    assert out["permitted_h_m"].isna().all(), out.assign(code=cases)
    assert out["permitted_far"].isna().all()
    assert not out["far_no_limit"].any()
    warned = " ".join(r.getMessage() for r in caplog.records if r.levelno == logging.WARNING)
    assert "no modifier" in warned and "bad modifier" in warned
    assert "'RM h99'" in warned and "'MU h16'" in warned


# --- envelope FAR for the no-limit zones (T-123 P2) --------------------------


def _rows(entry):
    return entry["by_modifier"].items() if "by_modifier" in entry else [(None, entry)]


def test_every_no_limit_row_states_coverage_and_storeys():
    # Without both, the zone's land gets no FAR at all; with them, an estimate.
    for code, entry in CODES.items():
        for mod, row in _rows(entry):
            if row.get("max_far") != "no_limit":
                continue
            cov = row.get("max_site_coverage", entry.get("max_site_coverage"))
            storeys = row.get("storeys", entry.get("storeys"))
            assert cov is not None and 0 < cov <= 1, (code, mod, cov)
            assert isinstance(storeys, int) and storeys > 0, (code, mod, storeys)
            assert entry.get("envelope_source"), code


def test_zones_with_a_far_carry_no_envelope_inputs():
    # A coverage x storeys figure next to a real FAR invites mixing the two.
    for code, entry in CODES.items():
        for mod, row in _rows(entry):
            if row.get("max_far") not in (None, "no_limit"):
                assert "storeys" not in row and "max_site_coverage" not in row, (code, mod)
                if "by_modifier" not in entry:
                    assert "envelope_source" not in entry, code


def test_envelope_far_is_coverage_times_bylaw_storeys():
    # Literals, not re-derived from the file: the bylaw's 45/55/60% and the
    # Purpose clauses' storeys (RSM h12/h14 = 3/4 is our reading, DATA.md §22).
    out = _scale("RS", "RSF", "RSM h12", "RSM h14", "RM h23", "MU h16 f3", "DC2 (1234)")
    env = out["envelope_far"].tolist()
    assert env[:4] == pytest.approx([1.35, 1.65, 1.8, 2.4])
    assert all(math.isnan(v) for v in env[4:]), env


def test_envelope_is_null_when_storeys_are_missing_never_height_over_three(tmp_path):
    table = json.loads(PATH.read_text())
    del table["codes"]["RS"]["storeys"]
    p = tmp_path / "scale.json"
    p.write_text(json.dumps(table))
    out = permitted_scale(pd.Series(["RS", "RSF"], dtype=object), scale_path=p)
    assert math.isnan(out["envelope_far"][0]) and out["far_no_limit"][0]
    assert out["envelope_far"][1] == pytest.approx(1.65)

