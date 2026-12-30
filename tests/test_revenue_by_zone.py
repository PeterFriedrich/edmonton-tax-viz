import json
import logging
from pathlib import Path
import sys

import geopandas as gpd
import pandas as pd
import pytest
from shapely.geometry import Polygon

sys.path.insert(0, "src")
from revenue_by_zone import (
    OUTPUT_NAMES,
    UNZONED,
    citywide_levy,
    exempt_candidate_levies,
    exempt_candidate_mask,
    exempt_share_by_neighbourhood,
    load_exempt_candidate_accounts,
    property_zone_categories,
    revenue_by_zone,
    top_zones,
)

# Two adjacent unit squares in WGS84 degrees. Small and far from any real
# neighbourhood, so nothing here depends on Edmonton's actual geography.
LEFT = Polygon([(0, 0), (1, 0), (1, 1), (0, 1)])
RIGHT = Polygon([(1, 0), (2, 0), (2, 1), (1, 1)])


def _zoning(codes=("RSF", "IM"), polys=(LEFT, RIGHT)):
    return gpd.GeoDataFrame({"zoning": list(codes), "geometry": list(polys)}, crs="EPSG:4326")


def _assessment(rows):
    """rows: (hood, levy, lon, lat)"""
    return pd.DataFrame(
        {
            "neighbourhood_name": [r[0] for r in rows],
            "levy": [r[1] for r in rows],
            "longitude": [r[2] for r in rows],
            "latitude": [r[3] for r in rows],
        }
    )


def _row(result, hood):
    return result.set_index("neighbourhood_name").loc[hood]


def test_splits_revenue_by_the_polygon_each_property_falls_in():
    # 75 in the residential square, 25 in the industrial one.
    a = _assessment([("A", 75.0, 0.5, 0.5), ("A", 25.0, 1.5, 0.5)])
    r = _row(revenue_by_zone(a, _zoning()), "A")
    assert r["rev_frac_residential"] == pytest.approx(0.75)
    assert r["rev_frac_industrial"] == pytest.approx(0.25)
    assert r["rev_zone_matched_frac"] == pytest.approx(1.0)


def test_weights_by_levy_not_by_property_count():
    """The whole point of the module: one big account outweighs many small ones."""
    a = _assessment(
        [("A", 900.0, 0.5, 0.5)] + [("A", 10.0, 1.5, 0.5) for _ in range(10)]
    )
    r = _row(revenue_by_zone(a, _zoning()), "A")
    # 10 of 11 properties are industrial, but 90% of the money is residential.
    assert r["rev_frac_residential"] == pytest.approx(0.9)
    assert r["rev_frac_industrial"] == pytest.approx(0.1)


def test_fractions_sum_to_one_per_neighbourhood():
    a = _assessment(
        [("A", 10.0, 0.5, 0.5), ("A", 30.0, 1.5, 0.5), ("B", 5.0, 0.5, 0.5)]
    )
    result = revenue_by_zone(a, _zoning())
    frac_cols = [c for c in result.columns if c.startswith("rev_frac_")]
    assert result[frac_cols].sum(axis=1).round(9).eq(1.0).all()


def test_revenue_outside_every_polygon_is_bucketed_not_dropped():
    """A silent drop here would inflate every other category's share."""
    a = _assessment([("A", 50.0, 0.5, 0.5), ("A", 50.0, 99.0, 99.0)])
    r = _row(revenue_by_zone(a, _zoning()), "A")
    assert r[OUTPUT_NAMES[UNZONED]] == pytest.approx(0.5)
    assert r["rev_frac_residential"] == pytest.approx(0.5)
    assert r["rev_zone_matched_frac"] == pytest.approx(0.5)


def test_properties_without_coordinates_stay_in_the_denominator():
    """They cannot be placed, but their levy is still the hood's revenue."""
    a = _assessment([("A", 50.0, 0.5, 0.5), ("A", 50.0, None, None)])
    r = _row(revenue_by_zone(a, _zoning()), "A")
    assert r["rev_frac_residential"] == pytest.approx(0.5)
    assert r[OUTPUT_NAMES[UNZONED]] == pytest.approx(0.5)


def test_a_boundary_straddling_point_is_counted_once():
    """sjoin emits a row per matched polygon; double counting would break the sum."""
    a = _assessment([("A", 100.0, 1.0, 0.5)])   # exactly on the shared edge
    result = revenue_by_zone(a, _zoning())
    frac_cols = [c for c in result.columns if c.startswith("rev_frac_")]
    assert result[frac_cols].sum(axis=1).round(9).eq(1.0).all()


def test_zero_levy_neighbourhood_is_nan_not_zero():
    """"No revenue to apportion" must be distinguishable from "0% from every use"."""
    a = _assessment([("A", 0.0, 0.5, 0.5)])
    r = _row(revenue_by_zone(a, _zoning()), "A")
    assert pd.isna(r["rev_frac_residential"])


def test_unknown_zone_code_is_flagged_and_defaults_to_other(caplog):
    z = _zoning(codes=("ZZZQ", "IM"))
    a = _assessment([("A", 100.0, 0.5, 0.5)])
    with caplog.at_level(logging.WARNING):
        r = _row(revenue_by_zone(a, z), "A")
    assert r["rev_frac_other"] == pytest.approx(1.0)
    assert "ZZZQ" in caplog.text


def test_missing_levy_column_raises_rather_than_guessing():
    a = _assessment([("A", 1.0, 0.5, 0.5)]).drop(columns=["levy"])
    with pytest.raises(KeyError, match="apply_tax_rates"):
        revenue_by_zone(a, _zoning())


def test_top_zones_orders_by_share_and_omits_empty_categories():
    a = _assessment(
        [("A", 60.0, 0.5, 0.5), ("A", 40.0, 1.5, 0.5)]
    )
    r = _row(revenue_by_zone(a, _zoning()), "A")
    top = top_zones(r)
    assert top == [("res", pytest.approx(0.6)), ("ind", pytest.approx(0.4))]
    assert len(top) == 2          # not padded to 3 with zero-share entries


def test_top_zones_excludes_unzoned_by_default():
    """The gap is a data caveat, not a land use — it must not occupy a slot."""
    a = _assessment([("A", 90.0, 99.0, 99.0), ("A", 10.0, 0.5, 0.5)])
    r = _row(revenue_by_zone(a, _zoning()), "A")
    assert top_zones(r) == [("res", pytest.approx(0.1))]
    assert top_zones(r, include_unzoned=True)[0][0] == UNZONED


def test_property_zone_categories_indexed_like_input():
    # One row per property, aligned to the input index — the contract the Glass
    # grid relies on to attach `inst_levy` without a merge key.
    a = _assessment([("H", 10.0, 0.5, 0.5), ("H", 20.0, 1.5, 0.5)])
    cats = property_zone_categories(a, _zoning())
    assert list(cats.index) == list(a.index)
    assert list(cats) == ["res", "ind"]


def test_property_zone_categories_keeps_unplaceable_as_unzoned():
    # No coordinates -> UNZONED, never dropped: a consumer's denominator has to
    # stay the full levy of whatever it groups by.
    a = _assessment([("H", 10.0, 0.5, 0.5), ("H", 20.0, None, None)])
    cats = property_zone_categories(a, _zoning())
    assert list(cats) == ["res", UNZONED]


def test_precomputed_categories_match_the_internal_join():
    # The shared-join optimisation must be invisible: passing categories in
    # gives byte-identical shares to letting revenue_by_zone join for itself.
    # This is the guard against the hood shares and the cell shares drifting.
    a = _assessment([
        ("H", 10.0, 0.5, 0.5), ("H", 20.0, 1.5, 0.5),
        ("K", 30.0, 1.5, 0.5), ("K", 40.0, None, None),
    ])
    z = _zoning()
    cats = property_zone_categories(a, z)
    pd.testing.assert_frame_equal(
        revenue_by_zone(a, z), revenue_by_zone(a, z, categories=cats)
    )


# --- per-class exempt shares (docs/PROPOSAL_per_cut_exempt_share.md) --------

def _class_frame():
    # X and Y differ ONLY in which class the exempt-zoned parcel is billed in:
    # same levies, same zones, same total share (0.5). A class-blind share
    # reads 0.5 on both cuts of both hoods and fails every assertion below.
    df = pd.DataFrame({
        "account_number": [1, 2, 3, 4],
        "neighbourhood_name": ["X", "X", "Y", "Y"],
        "levy":        [1000.0, 1000.0, 1000.0, 1000.0],
        "res_levy":    [0.0,    1000.0, 1000.0, 0.0],
        "nonres_levy": [1000.0, 0.0,    0.0,    1000.0],
    })
    codes = pd.Series(["PU", "RSF", "PU", "RSF"])
    return df.assign(**exempt_candidate_levies(df, codes, frozenset()))


def test_exempt_candidate_levies_masks_each_class_levy():
    df = _class_frame()
    assert list(df["exempt_levy"]) == [1000.0, 0.0, 1000.0, 0.0]
    assert list(df["exempt_res_levy"]) == [0.0, 0.0, 1000.0, 0.0]
    assert list(df["exempt_nonres_levy"]) == [1000.0, 0.0, 0.0, 0.0]


def test_exempt_candidate_levies_skips_an_absent_class():
    df = _class_frame().drop(columns=["res_levy"])
    out = exempt_candidate_levies(df, pd.Series(["PU", "RSF", "PU", "RSF"]), frozenset())
    assert list(out.columns) == ["exempt_levy", "exempt_nonres_levy"]


def test_exempt_share_warns_when_class_twin_is_missing(caplog):
    df = _class_frame().drop(columns=["exempt_res_levy"])
    with caplog.at_level(logging.WARNING):
        out = exempt_share_by_neighbourhood(df)
    assert "rev_frac_exempt_res" not in out.columns
    assert "exempt_res_levy" in caplog.text


def test_exempt_share_per_class_reads_its_own_class_levy():
    out = exempt_share_by_neighbourhood(_class_frame()).set_index("neighbourhood_name")
    assert out.loc["X", "rev_frac_exempt"] == out.loc["Y", "rev_frac_exempt"] == 0.5
    assert out.loc["X", "rev_frac_exempt_nonres"] == 1.0
    assert out.loc["X", "rev_frac_exempt_res"] == 0.0
    assert out.loc["Y", "rev_frac_exempt_res"] == 1.0
    assert out.loc["Y", "rev_frac_exempt_nonres"] == 0.0


def test_exempt_share_per_class_is_nan_without_that_class():
    df = _class_frame()
    df.loc[df["neighbourhood_name"] == "X", ["res_levy", "exempt_res_levy"]] = 0.0
    out = exempt_share_by_neighbourhood(df).set_index("neighbourhood_name")
    assert pd.isna(out.loc["X", "rev_frac_exempt_res"])
    assert out.loc["X", "rev_frac_exempt_nonres"] == 1.0


def test_exempt_share_omits_class_columns_without_class_levy():
    df = _class_frame().drop(columns=["res_levy", "exempt_res_levy",
                                      "nonres_levy", "exempt_nonres_levy"])
    out = exempt_share_by_neighbourhood(df)
    assert list(out.columns) == ["neighbourhood_name", "rev_frac_exempt"]


def _classed(rows):
    """rows: (hood, levy, res_levy, nonres_levy, lon, lat)"""
    a = _assessment([(r[0], r[1], r[4], r[5]) for r in rows])
    return a.assign(res_levy=[r[2] for r in rows], nonres_levy=[r[3] for r in rows])


def test_citywide_levy_splits_one_total_two_ways():
    a = _classed([
        ("A", 60.0, 60.0, 0.0, 0.5, 0.5),   # house, residential zone
        ("B", 30.0, 0.0, 30.0, 1.5, 0.5),   # business, industrial zone
        ("B", 10.0, 0.0, 0.0, 1.5, 0.5),    # farmland, industrial zone
    ])
    out = citywide_levy(a, property_zone_categories(a, _zoning()))
    assert out["total"] == 100
    assert out["by_class"] == {"residential": 60, "nonresidential": 30, "farmland": 10}
    assert out["by_zone"]["res"] == 60
    assert out["by_zone"]["ind"] == 40
    assert sum(out["by_zone"].values()) == 100


def test_citywide_levy_keeps_unplaced_revenue_in_the_total():
    """A property outside every polygon is UNZONED, never dropped from the cut."""
    a = _classed([
        ("A", 60.0, 60.0, 0.0, 0.5, 0.5),
        ("A", 40.0, 40.0, 0.0, 5.0, 5.0),   # in no polygon
    ])
    out = citywide_levy(a, property_zone_categories(a, _zoning()))
    assert out["by_zone"][UNZONED] == 40
    assert sum(out["by_zone"].values()) == out["total"] == 100


def test_citywide_levy_raises_when_a_property_has_no_category():
    a = _classed([("A", 60.0, 60.0, 0.0, 0.5, 0.5), ("A", 40.0, 40.0, 0.0, 1.5, 0.5)])
    cats = property_zone_categories(a, _zoning()).iloc[:1]  # second row lost
    with pytest.raises(ValueError, match="lost its category"):
        citywide_levy(a, cats)


# --- listed accounts (data/exempt_candidate_accounts.json, T-133) -----------

EXEMPT_ACCOUNTS = Path(__file__).resolve().parent.parent / "data/exempt_candidate_accounts.json"


def test_listed_account_joins_the_band_off_candidate_zoning():
    df = _class_frame().drop(columns=["exempt_levy", "exempt_res_levy", "exempt_nonres_levy"])
    codes = pd.Series(["PU", "DC2", "PU", "DC2"])
    # Accounts 2 and 4 share a zone; only 4 is listed, so only 4 may move.
    out = exempt_candidate_levies(df, codes, frozenset({4}))
    assert list(out["exempt_levy"]) == [1000.0, 0.0, 1000.0, 1000.0]
    assert list(out["exempt_nonres_levy"]) == [1000.0, 0.0, 0.0, 1000.0]


def test_listing_an_account_leaves_the_levy_alone():
    df = _class_frame()
    codes = pd.Series(["PU", "DC2", "PU", "DC2"])
    before = df[["levy", "res_levy", "nonres_levy"]].copy()
    out = exempt_candidate_levies(df, codes, frozenset({4}))
    pd.testing.assert_frame_equal(df[["levy", "res_levy", "nonres_levy"]], before)
    assert not set(out.columns) & {"levy", "res_levy", "nonres_levy"}


def test_listed_account_missing_from_the_roll_is_named(caplog):
    with caplog.at_level(logging.WARNING):
        exempt_candidate_mask(_class_frame(), pd.Series(["PU"] * 4), frozenset({4, 987654}))
    assert "987654" in caplog.text and "[987654]" in caplog.text


def test_every_listed_account_carries_a_source():
    raw = json.loads(EXEMPT_ACCOUNTS.read_text(encoding="utf-8"))["accounts"]
    assert load_exempt_candidate_accounts(EXEMPT_ACCOUNTS) == {int(a) for a in raw}
    assert raw
    for acct, row in raw.items():
        for key in ("address", "named_in_source", "source"):
            assert row.get(key), f"{acct} has no {key}"
