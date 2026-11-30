"""Shape checks on data/zone_permitted_scale.json, the hand-entered bylaw limits.

The values themselves are checked by reading the bylaw page (DATA.md §22); what
a test can catch is a transcription slip that contradicts the file itself.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, "src")
from load_zoning import ZONE_CATEGORY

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
