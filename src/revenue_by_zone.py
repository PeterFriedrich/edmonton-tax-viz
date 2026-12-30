"""Attribute each property's municipal levy to a zoning CATEGORY, per neighbourhood.

The Uses lens answers "what is this land zoned for" by AREA, from the zoning
polygons. This module answers "where does this neighbourhood's revenue come
from" over the *same* polygons, weighted by levy instead of area — so the two
are one map read two ways and cannot disagree about what a category means.

⚠️ WHY THE POLYGONS AND NOT THE PER-PROPERTY `zoning` FIELD. `dkk9-cj3x` carries
a `zoning` string per account, and using it directly is the obvious route. It is
also wrong here: the field is null for 35.7% of properties — **16.0% of citywide
revenue, and 42% of DOWNTOWN's** — because condo units carry no zoning. A
"top 3 zones" built on it would have shown a hole as Downtown's largest entry.
Every one of those Downtown properties has coordinates and falls inside a zoning
polygon (measured 2026-08-01: 11,022 / 11,022 filled), so the point-in-polygon
route is both more complete and the one that matches the Uses lens.

Inputs:  the assessment frame AFTER `apply_tax_rates` (needs `levy`,
         `neighbourhood_name`, `latitude`, `longitude`), plus the zoning
         GeoDataFrame from `load_zoning`'s source file.
Outputs: one row per neighbourhood, `rev_frac_*` per category summing to 1.0.

Does not: aggregate anything else, touch boundaries, or know about acres.
"""

from __future__ import annotations

import json
import logging
from pathlib import Path

import geopandas as gpd
import pandas as pd

from load_zoning import CATEGORIES, DEFAULT_CATEGORY, ZONE_CATEGORY

logger = logging.getLogger(__name__)

# The lat/lon in the assessment roll are WGS84. Stated, never inferred — an
# unset CRS is the silent failure mode this project's CRS rule exists to stop.
POINTS_CRS = "EPSG:4326"

# Revenue that landed in no zoning polygon at all. Its own bucket rather than a
# drop, so the fractions always sum to 1 and the gap is visible instead of
# quietly inflating every other category.
UNZONED = "unzoned"

# Mirrors load_zoning's export names so the revenue fractions read as siblings
# of the area fractions they sit beside in the output.
OUTPUT_NAMES = {
    "never": "rev_frac_never",
    "notyet": "rev_frac_notyet",
    "inst": "rev_frac_inst",
    "res": "rev_frac_residential",
    "com": "rev_frac_commercial",
    "ind": "rev_frac_industrial",
    "mix": "rev_frac_mixed",
    "dc": "rev_frac_dc",
    "other": "rev_frac_other",
    UNZONED: "rev_frac_unzoned",
}

REQUIRED_COLUMNS = ("neighbourhood_name", "levy", "latitude", "longitude")

# Fractions are rounded before export: 1e-6 is 0.0001% of a neighbourhood's
# levy, orders below anything the readout can show, and full float repr costs
# ~19 characters per value. Measured 2026-08-01 over 406 features x 12 columns:
# +33 kB gzipped unrounded vs +4 kB rounded. Rounding here rather than at export
# so the module's own output matches what ships.
FRACTION_DECIMALS = 6


def _categorize_codes(codes: pd.Series) -> pd.Series:
    """Map zoning codes to categories, flagging unknowns instead of dropping them.

    Deliberately a separate pass from `load_zoning._categorize`: that one takes
    the polygon frame's own column, this one takes the column AFTER a spatial
    join, where the null case means "matched no polygon" rather than "no zoning
    recorded". Same dict, so the two cannot drift on what a code means.
    """
    base = codes.astype("string").str.strip().str.split().str[0]
    category = base.map(ZONE_CATEGORY)

    unknown = category.isna() & base.notna() & (base != "")
    if unknown.any():
        logger.warning(
            "%d propert(ies) in %d unmatched zone code(s), defaulting to %r: %s",
            int(unknown.sum()),
            base[unknown].nunique(),
            DEFAULT_CATEGORY,
            sorted(base[unknown].dropna().unique()),
        )
        category = category.mask(unknown, DEFAULT_CATEGORY)

    return category


def property_zone_codes(
    assessment: pd.DataFrame,
    zoning: gpd.GeoDataFrame,
    *,
    zoning_column: str = "zoning",
) -> pd.Series:
    """Return each property's raw zone CODE, indexed like ``assessment``.

    The single point-in-polygon pass behind every zone share in this project.
    ``property_zone_categories`` is a thin map over this; the exempt-candidate
    share needs the CODE itself, because ``ZONE_CATEGORY`` deliberately answers
    a different question (see ``load_zoning.EXEMPT_CANDIDATE_ZONES``). Both
    consumers read one join rather than two — the ~440k-point cost is paid once,
    and a second join could drift from the first.

    Unplaceable and unmatched properties come back as NaN, never dropped, so a
    consumer's denominator stays the FULL levy of whatever it groups by.
    """
    missing = [c for c in REQUIRED_COLUMNS if c not in assessment.columns]
    if missing:
        raise KeyError(
            f"property_zone_codes needs {missing} — run apply_tax_rates "
            f"first (have: {sorted(assessment.columns)})"
        )
    if zoning_column not in zoning.columns:
        raise KeyError(f"zoning frame has no {zoning_column!r} column")

    df = assessment[list(REQUIRED_COLUMNS)]

    no_coords = df["latitude"].isna() | df["longitude"].isna()
    if no_coords.any():
        # Not a drop: they keep their levy and fall into UNZONED below, so the
        # neighbourhood's denominator stays its true total.
        logger.warning(
            "%d propert(ies) carrying $%.0f of levy have no coordinates and "
            "cannot be placed in a zone",
            int(no_coords.sum()),
            df.loc[no_coords, "levy"].sum(),
        )

    placed = df.loc[~no_coords]
    points = gpd.GeoDataFrame(
        placed,
        geometry=gpd.points_from_xy(placed["longitude"], placed["latitude"]),
        crs=POINTS_CRS,
    )
    # Explicit, both sides, every time — even when they already agree.
    zones = zoning[[zoning_column, "geometry"]].to_crs(POINTS_CRS)

    joined = gpd.sjoin(points, zones, how="left", predicate="within")

    # A point exactly on a shared boundary matches BOTH polygons and sjoin emits
    # a row per match, which would double-count its levy. Keep the first and say
    # how often it happened rather than silently deduping.
    duplicated = joined.index.duplicated(keep="first")
    if duplicated.any():
        logger.info(
            "%d propert(ies) fell on a zone boundary and matched >1 polygon; "
            "kept the first match",
            int(duplicated.sum()),
        )
        joined = joined[~duplicated]

    codes = joined[zoning_column]
    unmatched = _categorize_codes(codes).isna()
    if unmatched.any():
        logger.warning(
            "%d propert(ies) carrying $%.0f of levy fell in NO zoning polygon "
            "(bucketed as %r)",
            int(unmatched.sum()),
            joined.loc[unmatched, "levy"].sum(),
            UNZONED,
        )
    # Properties with no coordinates rejoin here so the denominator is the
    # consumer's FULL levy, not just its placeable share.
    return codes.reindex(assessment.index).rename("zone_code")


def property_zone_categories(
    assessment: pd.DataFrame,
    zoning: gpd.GeoDataFrame,
    *,
    zoning_column: str = "zoning",
) -> pd.Series:
    """Return each property's zoning CATEGORY, indexed like ``assessment``.

    Thin map over ``property_zone_codes``. Unmatched and unplaceable properties
    become ``UNZONED`` rather than dropped.
    """
    codes = property_zone_codes(assessment, zoning, zoning_column=zoning_column)
    return categories_from_codes(codes)


def categories_from_codes(codes: pd.Series) -> pd.Series:
    """Map raw zone codes to categories, bucketing anything unknown as UNZONED."""
    return _categorize_codes(codes).fillna(UNZONED).rename("category")


def exempt_share_by_neighbourhood(assessment: pd.DataFrame) -> pd.DataFrame:
    """Per-hood ``rev_frac_exempt`` — the share of levy that may be exempt.

    Needs ``exempt_levy`` attached (``exempt_candidate_levies``). Deliberately NOT
    part of the ``rev_frac_*`` family: those partition the levy and sum to 1.0,
    while this cuts across them (it is a different question about the same
    dollars), so folding it in would break that invariant.

    Also emits ``rev_frac_exempt_res`` / ``rev_frac_exempt_nonres`` when the
    class pair (``exempt_res_levy`` + ``res_levy``, and the nonres equivalent) is
    attached: the same share measured WITHIN one rate class, so the Residential
    and Non-residential cuts can gate on their own dollars. The total share is
    wrong there in both directions (docs/PROPOSAL_per_cut_exempt_share.md).
    """
    for col in ("neighbourhood_name", "levy", "exempt_levy"):
        if col not in assessment.columns:
            raise KeyError(f"exempt_share_by_neighbourhood needs {col!r}")
    pairs = {"rev_frac_exempt": ("exempt_levy", "levy")}
    for cls in EXEMPT_LEVY_CLASSES:
        num, den = f"exempt_{cls}_levy", f"{cls}_levy"
        if num in assessment.columns and den in assessment.columns:
            pairs[f"rev_frac_exempt_{cls}"] = (num, den)
        elif den in assessment.columns:
            logger.warning("%s present without %s — rev_frac_exempt_%s omitted", den, num, cls)
    sums = assessment.groupby("neighbourhood_name", dropna=False)[
        sorted({c for pair in pairs.values() for c in pair})
    ].sum()
    out = pd.DataFrame({
        name: (sums[num] / sums[den].where(sums[den] > 0)).round(FRACTION_DECIMALS)
        for name, (num, den) in pairs.items()
    })
    return out.reset_index()


# Rate classes that get their own exempt share (docs/PROPOSAL_per_cut_exempt_share.md).
# Each needs ``<cls>_levy`` from apply_tax_rates.
EXEMPT_LEVY_CLASSES = ("res", "nonres")


def load_exempt_candidate_accounts(path: str | Path) -> frozenset[int]:
    """Account numbers listed in ``data/exempt_candidate_accounts.json``."""
    accounts = json.loads(Path(path).read_text(encoding="utf-8"))["accounts"]
    return frozenset(int(a) for a in accounts)


def exempt_candidate_mask(
    assessment: pd.DataFrame, codes: pd.Series, accounts: frozenset[int],
) -> pd.Series:
    """True where a property MIGHT not be levied: by zone, or by listed account.

    The list covers institutions on zoning that can't be added to
    ``EXEMPT_CANDIDATE_ZONES`` without flagging malls and office towers too.
    """
    from load_zoning import EXEMPT_CANDIDATE_ZONES  # noqa: PLC0415 — avoid cycle

    absent = accounts - set(assessment["account_number"])
    if absent:
        # The City renumbers accounts; the levy then returns to "certain".
        logger.warning(
            "%d listed exempt-candidate account(s) not on the roll: %s",
            len(absent), sorted(absent),
        )
    return codes.isin(EXEMPT_CANDIDATE_ZONES) | assessment["account_number"].isin(accounts)


def exempt_candidate_levies(
    assessment: pd.DataFrame, codes: pd.Series, accounts: frozenset[int],
) -> pd.DataFrame:
    """Levy that MIGHT not be collected (``exempt_candidate_mask``); 0 elsewhere.

    Returns ``exempt_levy`` (from the total ``levy``) plus ``exempt_<cls>_levy``
    for each ``EXEMPT_LEVY_CLASSES`` levy present, so the Residential and
    Non-residential cuts can gate on their own dollars.

    Feeds the map's levied/exempt uncertainty band. ⚠️ This is not an assertion
    that these parcels are untaxed — Edmonton publishes no per-parcel exemption
    status. It sizes an unknown; see ``load_zoning.EXEMPT_CANDIDATE_ZONES``.
    """
    exempt = exempt_candidate_mask(assessment, codes, accounts)
    out = {"exempt_levy": assessment["levy"].where(exempt, 0.0)}
    for cls in EXEMPT_LEVY_CLASSES:
        if f"{cls}_levy" in assessment.columns:
            out[f"exempt_{cls}_levy"] = assessment[f"{cls}_levy"].where(exempt, 0.0)
    return pd.DataFrame(out, index=assessment.index)


def revenue_by_zone(
    assessment: pd.DataFrame,
    zoning: gpd.GeoDataFrame,
    *,
    zoning_column: str = "zoning",
    categories: pd.Series | None = None,
) -> pd.DataFrame:
    """Return per-neighbourhood revenue shares by zoning category.

    ``assessment`` must already carry ``levy`` (run ``apply_tax_rates`` first).
    Returns ``neighbourhood_name`` plus one ``rev_frac_*`` column per category,
    each row summing to 1.0, and ``rev_zone_matched_frac`` — the share of the
    neighbourhood's levy that landed in a real polygon.

    ``categories`` accepts an already-computed ``property_zone_categories``
    result so a caller that needs the assignment for something else (the Glass
    grid) pays for the join once.
    """
    missing = [c for c in REQUIRED_COLUMNS if c not in assessment.columns]
    if missing:
        raise KeyError(
            f"revenue_by_zone needs {missing} — run apply_tax_rates first "
            f"(have: {sorted(assessment.columns)})"
        )
    if categories is None:
        categories = property_zone_categories(
            assessment, zoning, zoning_column=zoning_column
        )

    tall = assessment[["neighbourhood_name", "levy"]].assign(category=categories)

    by_cat = (
        tall.groupby(["neighbourhood_name", "category"])["levy"]
        .sum()
        .unstack(fill_value=0.0)
    )
    order = [*CATEGORIES, UNZONED]
    for cat in order:
        if cat not in by_cat.columns:
            by_cat[cat] = 0.0

    totals = by_cat[order].sum(axis=1)
    # A neighbourhood whose whole roll is exempt has a $0 denominator. NaN, not
    # 0.0 — "no revenue to apportion" is not "0% from every category", and the
    # front end must be able to tell them apart.
    zero = totals == 0
    if zero.any():
        logger.warning(
            "%d neighbourhood(s) have $0 total levy; their shares are NaN: %s",
            int(zero.sum()),
            sorted(totals.index[zero]),
        )
    fracs = by_cat[order].div(totals.where(~zero), axis=0)

    result = fracs.rename(columns=OUTPUT_NAMES).round(FRACTION_DECIMALS)
    result["rev_zone_matched_frac"] = 1.0 - result[OUTPUT_NAMES[UNZONED]]
    return result.reset_index()


def top_zones(row: pd.Series, n: int = 3, *, include_unzoned: bool = False) -> list[tuple[str, float]]:
    """The n largest revenue categories for one neighbourhood row, largest first.

    Zero-share categories are omitted — a neighbourhood with two land uses should
    report two, not two plus a padding entry at 0%.
    """
    names = {v: k for k, v in OUTPUT_NAMES.items()}
    shares = {
        names[col]: row[col]
        for col in OUTPUT_NAMES.values()
        if col in row.index and pd.notna(row[col]) and row[col] > 0
        and (include_unzoned or col != OUTPUT_NAMES[UNZONED])
    }
    return sorted(shares.items(), key=lambda kv: -kv[1])[:n]


def citywide_levy(assessment: pd.DataFrame, categories: pd.Series) -> dict:
    """Citywide levy DOLLARS by rate class and by zoning category, for status.json.

    Computed over the FULL roll, for the reason ``revenue_share_city`` is: a sum
    of the served features would silently exclude any hood the boundary join
    dropped. Publishes dollars only; the page derives shares, so a printed
    percentage cannot disagree with its dollars (generate_status.budget_context).

    Two cuts of the same total, and they answer different questions. ``by_class``
    is what the bill is charged at; it cannot isolate industry, because the roll
    bills commercial and industrial alike at the Non Residential rate.
    ``by_zone`` is where the property sits, which can, at the price of Direct
    Control zones that mix uses. ``farmland`` is the residual of the class
    identity ``levy == res + nonres + farmland`` (apply_tax_rates).
    """
    for col in ("levy", "res_levy", "nonres_levy"):
        if col not in assessment.columns:
            raise KeyError(f"citywide_levy needs {col!r} — run apply_tax_rates first")
    total = float(assessment["levy"].sum())
    res = float(assessment["res_levy"].sum())
    nonres = float(assessment["nonres_levy"].sum())
    by_zone = assessment["levy"].groupby(categories.reindex(assessment.index)).sum()
    zone_total = float(by_zone.sum())
    # Every property has a category (UNZONED included), so the zone cut is a
    # partition of the same total. A gap here is a dropped property.
    if abs(zone_total - total) > 1.0:
        raise ValueError(
            f"zone cut sums to ${zone_total:,.0f}, levy is ${total:,.0f} — "
            "a property lost its category"
        )
    return {
        "total": round(total),
        "by_class": {
            "residential": round(res),
            "nonresidential": round(nonres),
            "farmland": round(total - res - nonres),
        },
        "by_zone": {
            cat: round(float(by_zone.get(cat, 0.0)))
            for cat in (*CATEGORIES, UNZONED)
        },
    }
