"""Grid-cell web export for the Glass view's Urban3-style spikes.

Bins every assessed property (by its lat/long point) into a square grid in
EPSG:3400, sums assessed value — and municipal levy, when apply_tax_rates has
run upstream — per cell, and divides by TWO denominators:

**Ground acres** (always): the cell's own fixed area. Consistent with the
neighbourhood metrics (boundary acres, streets included) and immune to the
per-parcel ``lot_size`` field. Known cost: one lat/long per account means
large parcels needle (WEM — DATA.md §2).

**Lot acres** (when a ``lot_size`` column is present): the deeded parcel area
of the properties in the cell — the actual Urban3 land-productivity metric.
``lot_size`` is unreliable at multi-unit points (duplicated / apportioned /
null with no distinguishing flag — DATA.md §2), so it goes through the dedupe
heuristic validated in docs/FINDINGS_lot_dedupe.md:

  - per point, a repeated ``lot_size`` value counts ONCE when parcel-sized
    (>= ``SHARE_MAX_M2`` — duplication guard) and PER UNIT when share-sized
    (< ``SHARE_MAX_M2`` — identical apportioned shares are real land; a plain
    distinct-sum collapses 300-townhouse complexes to one share and
    manufactures the very needles this metric removes);
  - a point is INELIGIBLE when it has >1 unit and >50% null ``lot_size``
    (understated land -> fake $/lot-acre needles), or no usable value at all;
  - ineligible points are excluded from the lot-acre metric (dollars AND
    acres) and their count + value REPORTED — no silent drops;
  - ``check_lot_acre_bounds`` enforces the physical bound (per-hood deduped
    lot acres <= boundary acres) with a committed known-outlier list.

Output is a compact flat-JSON file (not GeoJSON — ~35k cells of identical
square geometry don't need per-feature geometry objects):

    {
      "cell_m": 100.0,
      "crs_note": "cells binned in EPSG:3400; corners reprojected to WGS84",
      "columns": ["lon", "lat", "value_per_acre", "revenue_per_acre",
                  "value_per_lot_acre", "revenue_per_lot_acre",
                  "res_revenue_per_acre", "res_revenue_per_lot_acre",
                  "median_year_built",
                  "nonres_revenue_per_acre", "nonres_revenue_per_lot_acre",
                  "exempt_frac", "dist_lrt_m", "dist_school_m",
                  "exempt_frac_res", "exempt_frac_nonres"],
      "cells": [[lon, lat, v, r, vl, rl, rr, rrl, yb, nr, nrl, i, dl, ds, ir, inr], ...]
      # lon/lat = SW corner
    }

``revenue_*`` columns are omitted on the Phase 1 value-only path, the
``*_per_lot_acre`` columns are omitted when ``lot_size`` is absent, the
``res_revenue_*`` columns (residential-class levy subset, from
apply_tax_rates' ``res_levy``) are omitted when ``res_levy`` is absent, the
``nonres_revenue_*`` columns (non-res-rate subset, from ``nonres_levy`` —
SPEC_industrial.md A1) are omitted when ``nonres_levy`` is absent, and
``median_year_built`` (Development-view stock-age spikes, from
load_property_info's ``year_built``) is omitted when ``year_built`` is absent
and ``exempt_frac`` (the cell's share of levy sitting on EXEMPT-CANDIDATE
zoning, from revenue_by_zone's ``exempt_candidate_levies`` attached upstream as
``exempt_levy``) is omitted when it is absent — mirroring the graceful degradation
everywhere else; the web columns map indexes by name, so the dependent web
features fall back / stay hidden on older files. Cells with no eligible lot acres carry ``null`` in the lot-acre
slots; cells where no property has a known ``year_built`` carry ``null`` in
the year slot (age has no meaningful zero — a real-zero convention like
``res_levy``'s would read as "year 0").

``dist_lrt_m`` / ``dist_school_m`` (whole road-network metres to the nearest
LRT station / catchment school, from amenity_distance attached upstream per
property) are omitted when those columns are absent. They are the MEDIAN of
the cell's properties, and ``null`` where no amenity is reachable — never a
large sentinel, which a filter would read as a real "far away".

``permitted_h_m`` / ``permitted_far`` / ``scale_known_frac`` / ``built_far``
(TODO T-123, data/DATA.md §22) come last, need ``lot_size``, and are omitted
without ``permitted_h_m`` (the scale three) or ``gross_area`` (``built_far``).
``permitted_far_any`` / ``far_est_frac`` (T-123 P2) follow: FAR over the
known land with the ESTIMATED envelope FAR standing in where the bylaw sets
none, and the share of the known land that is estimated. ``built_far_known``
(T-123 P4) is ``built_far`` over that same known land, so the two divide
like for like. See ``_cell_lot_metrics`` for how a cell is weighted.
"""

import json
import logging
from pathlib import Path

import numpy as np
import pandas as pd
from pyproj import Transformer

from revenue_by_zone import EXEMPT_LEVY_CLASSES

logger = logging.getLogger(__name__)

SQ_M_PER_ACRE = 4046.8564224

# Repeated lot_size values below this are per-unit apportioned shares (count
# each); at or above it they read as a parcel duplicated across units (count
# once). Results are insensitive to the exact cut from 500-2000 m² — see
# docs/FINDINGS_lot_dedupe.md §4.3.
SHARE_MAX_M2 = 1000.0

# A point holding MULTIPLE titled records must sit on at least a real parcel;
# below this its lot_size values are not areas at all. Three WESTMOUNT
# storefronts (12203/12207/12211 107 Ave NW, $859,500) carry 0.505/0.218/0.277
# — normalized ownership SHARES summing to exactly 1.000, a unit error, not a
# small lot. Undetected they made a 1.0 m² denominator and $3.48B/lot-acre: the
# tallest cell in the 50 m grid, which anchors every other cell's spike height
# (gridScale), so one artifact flattened the whole map to 0.25% of full height.
#
# ⚠️ RESTRICTED TO n > 1 DELIBERATELY. 381 single-record points hold genuinely
# tiny parcels (median 8.4 m², median value $500 — stalls, slivers); they are
# real and produce unremarkable ratios. A plain record-level floor is worse
# still: sub-1 m² values are a CONTINUOUS graded series (0.279/0.558/0.837/
# 1.394/5.02 — multiples of one base share) in 400-unit towers, so any cut at
# 1 m² slices a coherent population in half and cascaded 66 points into
# majority_null, dropping $1.43B (0.598% of city value) instead of $859,500.
# Results are insensitive to the exact cut from 2-50 m² (one point throughout)
# — the rule sits in an empty gap, so this is not a tuning knob.
MULTI_UNIT_MIN_LOT_M2 = 10.0

# `exempt_frac` is a display gate, not an accounting figure — 4 decimals is
# 0.01%, two orders finer than the threshold that reads it, and it keeps ~35k
# cells from carrying full float repr for a number nobody sums.
INST_FRAC_DECIMALS = 4

# Permitted scale per cell (TODO T-123): display precision only.
SCALE_COLUMNS = ("permitted_h_m", "permitted_far", "scale_known_frac", "built_far",
                 "permitted_far_any", "far_est_frac", "built_far_known")
SCALE_DECIMALS = {"permitted_h_m": 1, "permitted_far": 2, "scale_known_frac": 4, "built_far": 3,
                  "permitted_far_any": 2, "far_est_frac": 4, "built_far_known": 3}

# Road-network metres to the nearest amenity, attached per property upstream by
# amenity_distance. Listed in emission order; absent columns degrade gracefully
# like every other optional input.
DIST_COLUMNS = ("dist_lrt_m", "dist_school_m", "dist_lrt_future_m")

# Hoods allowed to exceed the physical bound in check_lot_acre_bounds.
# PEMBINA: 1.41x — a 619-unit manufactured-home point claiming 96 lot acres
# plus 137 Avenue lots whose deeded size extends past the hood boundary
# (docs/FINDINGS_lot_dedupe.md §4.4).
KNOWN_BOUND_OUTLIERS = ("PEMBINA",)

# WGS84 lat/long -> Alberta 10-TM Forest (the project CRS for anything
# metric); set explicitly, per project rule, before any area-based math.
_TO_ALBERTA = Transformer.from_crs(4326, 3400, always_xy=True)
_TO_WGS84 = Transformer.from_crs(3400, 4326, always_xy=True)


def _point_lot_stats(pts: pd.DataFrame) -> pd.DataFrame:
    """Deduped lot area + eligibility per exact lat/long point.

    Implements the FINDINGS_lot_dedupe heuristic (repeat-aware dedupe):
    within a point, a repeated lot_size value < SHARE_MAX_M2 counts once per
    unit (apportioned shares), >= SHARE_MAX_M2 counts once total (duplicated
    parcel). Returns one row per point: ``latitude``/``longitude``,
    ``lot_m2``, ``n``/``n_null``, and ``eligible``.
    """
    lot = pts["lot_size"].where(pts["lot_size"] > 0)
    per_point = (
        pts.assign(_lot=lot)
        .groupby(["latitude", "longitude"], sort=False)
        .agg(n=("_lot", "size"), n_null=("_lot", lambda s: s.isna().sum()))
        .reset_index()
    )

    # One row per (point, distinct lot value) with its repeat count k.
    vc = (
        pts.assign(_lot=lot)
        .dropna(subset=["_lot"])
        .groupby(["latitude", "longitude", "_lot"], sort=False)
        .size()
        .rename("k")
        .reset_index()
    )
    vc["contrib"] = vc["_lot"] * np.where(vc["_lot"] < SHARE_MAX_M2, vc["k"], 1)
    lot_m2 = vc.groupby(["latitude", "longitude"], sort=False)["contrib"].sum()

    per_point = per_point.merge(
        lot_m2.rename("lot_m2").reset_index(), on=["latitude", "longitude"], how="left"
    )
    per_point["lot_m2"] = per_point["lot_m2"].fillna(0.0)
    majority_null = (per_point["n"] > 1) & (per_point["n_null"] * 2 > per_point["n"])
    # lot_m2 == 0 is already ineligible below; excluding it here keeps this the
    # INCREMENTAL rule, so the warning counts what it actually removes (1 point,
    # not the 23 all-null ones that never reached the metric anyway).
    share_coded = (
        (per_point["n"] > 1)
        & (per_point["lot_m2"] > 0)
        & (per_point["lot_m2"] < MULTI_UNIT_MIN_LOT_M2)
    )
    if share_coded.any():
        logger.warning(
            "%d multi-record point(s) carry under %.0f m² of total lot area — "
            "share-coded lot_size, not areas; excluded from the lot-acre metric "
            "(examples: %s)",
            int(share_coded.sum()), MULTI_UNIT_MIN_LOT_M2,
            per_point.loc[share_coded, ["latitude", "longitude", "n", "lot_m2"]]
            .head(3).to_dict("records"),
        )
    per_point["eligible"] = ~majority_null & ~share_coded & (per_point["lot_m2"] > 0)
    return per_point


def build_value_grid(df: pd.DataFrame, cell_m: float = 100.0) -> pd.DataFrame:
    """Aggregate per-property values into square grid cells.

    Expects ``latitude``/``longitude``/``assessed_value`` (load_assessment
    contract) and optionally ``levy``/``res_levy`` (apply_tax_rates) and
    ``lot_size`` (load_property_info, merged upstream). Returns a DataFrame
    with one row per occupied cell:

        lon, lat                float  cell SW corner, WGS84
        value_per_acre          float  sum(assessed_value) / cell ground acres
        revenue_per_acre        float  sum(levy) / cell ground acres — only
                                       when ``levy`` is present
        res_revenue_per_acre    float  sum(res_levy) / cell ground acres —
                                       only when ``res_levy`` is present;
                                       0 where a cell has no residential-class
                                       levy (a real zero, not missing data)
        nonres_revenue_per_acre float  sum(nonres_levy) / cell ground acres —
                                       only when ``nonres_levy`` is present;
                                       same real-zero convention
        exempt_frac             float  sum(exempt_levy) / sum(levy) — the share
                                       of the cell's levy sitting on zoning that
                                       MIGHT not be levied (load_zoning's
                                       EXEMPT_CANDIDATE_ZONES: AJ/UF/UI/PU/PS).
                                       ⚠️ Sizes an uncertainty; asserts nothing
                                       about any parcel's tax status. Only when
                                       ``exempt_levy`` is present; NaN where the
                                       cell has no levy to apportion
        exempt_frac_res         float  the same share within the residential
        exempt_frac_nonres             (``res_levy``) / non-res (``nonres_levy``)
                                       class — only when ``exempt_res_levy`` /
                                       ``exempt_nonres_levy`` are present; NaN
                                       where the cell has none of that class
        median_year_built       float  median construction year of the cell's
                                       properties (unit-weighted; a condo
                                       tower's repeated year IS the median, so
                                       the multi-unit duplication regimes are
                                       moot) — only when ``year_built`` is
                                       present; NaN where no property in the
                                       cell has a known year
        value_per_lot_acre      float  eligible value / deduped lot acres —
                                       only when ``lot_size`` is present;
                                       NaN where the cell has no eligible
                                       lot acres
        revenue_per_lot_acre    float  same, from ``levy``
        res_revenue_per_lot_acre float same, from ``res_levy``
        nonres_revenue_per_lot_acre float same, from ``nonres_levy``

    No silent drops: rows with null coordinates are counted and reported
    (0 in the current data — DATA.md §2), lot-ineligible points are counted
    and reported with their value, and the cell sums are checked to conserve
    the input totals exactly.
    """
    missing = df["latitude"].isna() | df["longitude"].isna()
    if missing.any():
        logger.warning("%d rows have null coordinates — excluded from the grid", missing.sum())
    pts = df.loc[~missing]

    x, y = _TO_ALBERTA.transform(pts["longitude"].to_numpy(), pts["latitude"].to_numpy())
    ix = np.floor(np.asarray(x) / cell_m).astype(np.int64)
    iy = np.floor(np.asarray(y) / cell_m).astype(np.int64)
    cells = pd.DataFrame({
        "ix": ix,
        "iy": iy,
        "assessed_value": pts["assessed_value"].to_numpy(),
    })
    agg_spec = {"assessed_value": "sum"}
    has_levy = "levy" in pts.columns
    if has_levy:
        cells["levy"] = pts["levy"].to_numpy()
        agg_spec["levy"] = "sum"
    has_res = "res_levy" in pts.columns
    if has_res:
        cells["res_levy"] = pts["res_levy"].to_numpy()
        agg_spec["res_levy"] = "sum"
    has_nonres = "nonres_levy" in pts.columns
    if has_nonres:
        cells["nonres_levy"] = pts["nonres_levy"].to_numpy()
        agg_spec["nonres_levy"] = "sum"
    # Levy sitting on institutionally-zoned land (revenue_by_zone's per-property
    # category, attached upstream). Summed like any other dollar column; it
    # becomes a SHARE below because the share is what the Glass band reads.
    has_exempt = "exempt_levy" in pts.columns
    if has_exempt:
        cells["exempt_levy"] = pts["exempt_levy"].to_numpy()
        agg_spec["exempt_levy"] = "sum"
    # Per-class twins, each a share of its OWN class levy.
    exempt_classes = [c for c in EXEMPT_LEVY_CLASSES if f"{c}_levy" in pts.columns]
    for cls in [c for c in exempt_classes if f"exempt_{c}_levy" not in pts.columns]:
        logger.warning("%s_levy present without exempt_%s_levy — exempt_frac_%s omitted",
                       cls, cls, cls)
        exempt_classes.remove(cls)
    for cls in exempt_classes:
        cells[f"exempt_{cls}_levy"] = pts[f"exempt_{cls}_levy"].to_numpy()
        agg_spec[f"exempt_{cls}_levy"] = "sum"
    has_year = "year_built" in pts.columns
    if has_year:
        cells["year_built"] = pts["year_built"].to_numpy()
        agg_spec["year_built"] = "median"  # NaN-skipping; all-NaN cell -> NaN
    # Amenity distances (amenity_distance, attached upstream): the MEDIAN of the
    # cell's properties, not the minimum. The minimum would let one corner
    # property near a station make the whole cell read as served — the same
    # optimistic error as the euclidean distance this metric exists to avoid
    # (docs/FINDINGS_infill_granularity.md §5). NaN-skipping; a cell whose every
    # property is unreachable stays NaN.
    dist_cols = [c for c in DIST_COLUMNS if c in pts.columns]
    for col in dist_cols:
        cells[col] = pts[col].to_numpy()
        agg_spec[col] = "median"
    grid = cells.groupby(["ix", "iy"], as_index=False).agg(agg_spec)

    # Conservation guard: binning must not create or lose a dollar.
    if not np.isclose(grid["assessed_value"].sum(), pts["assessed_value"].sum()):
        raise RuntimeError("grid cell sums do not conserve total assessed value")

    has_lot_size = "lot_size" in pts.columns
    has_scale = has_lot_size and "permitted_h_m" in pts.columns
    has_gross = has_lot_size and "gross_area" in pts.columns
    if has_lot_size:
        grid = grid.merge(
            _cell_lot_metrics(pts, cells, has_levy, has_res, has_nonres,
                              has_scale=has_scale, has_gross=has_gross),
            on=["ix", "iy"], how="left",
        )

    cell_acres = (cell_m * cell_m) / SQ_M_PER_ACRE
    lon, lat = _TO_WGS84.transform(
        (grid["ix"] * cell_m).to_numpy(), (grid["iy"] * cell_m).to_numpy()
    )
    out = pd.DataFrame({
        "lon": lon,
        "lat": lat,
        "value_per_acre": grid["assessed_value"] / cell_acres,
    })
    if has_levy:
        out["revenue_per_acre"] = grid["levy"] / cell_acres
    if has_res:
        out["res_revenue_per_acre"] = grid["res_levy"] / cell_acres
    if has_nonres:
        out["nonres_revenue_per_acre"] = grid["nonres_levy"] / cell_acres
    if "lot_acres" in grid.columns:
        out["value_per_lot_acre"] = grid["value_eligible"] / grid["lot_acres"]
        if has_levy:
            out["revenue_per_lot_acre"] = grid["levy_eligible"] / grid["lot_acres"]
        if has_res:
            out["res_revenue_per_lot_acre"] = grid["res_levy_eligible"] / grid["lot_acres"]
        if has_nonres:
            out["nonres_revenue_per_lot_acre"] = grid["nonres_levy_eligible"] / grid["lot_acres"]
    if has_year:
        out["median_year_built"] = grid["year_built"]
    if has_exempt and has_levy:
        # ⚠️ A SHARE, not a per-acre column, and ONE share rather than a
        # ground/lot pair — mirroring `rev_frac_inst`, which is likewise a
        # single full-levy fraction applied under both denominators. Which land
        # is institutional is a fact about the land; only a CONSEQUENCE measure
        # (Money's `instShiftMoney`) has to follow the denominator toggle, and
        # the Glass band has no consequence tier — the 100 m distribution is
        # bimodal, so one threshold on the share carries the whole decision.
        #
        # NaN where a cell's levy is 0 (a wholly exempt cell): "no revenue to
        # apportion" is not "0% institutional", the same distinction
        # revenue_by_zone makes for a $0 neighbourhood.
        total = grid["levy"]
        out["exempt_frac"] = (grid["exempt_levy"] / total.where(total > 0)).round(
            INST_FRAC_DECIMALS
        )
    for cls in exempt_classes:
        # Same rule within one class: NaN where the cell has none of that
        # class's levy, which is what retires the web's `> 0` cell filter.
        total = grid[f"{cls}_levy"]
        out[f"exempt_frac_{cls}"] = (
            grid[f"exempt_{cls}_levy"] / total.where(total > 0)
        ).round(INST_FRAC_DECIMALS)
    for col in dist_cols:
        out[col] = grid[col]
    if has_scale:
        for col in ("permitted_h_m", "permitted_far", "scale_known_frac"):
            out[col] = grid[col]
    if has_gross:
        out["built_far"] = grid["built_far"]
    if has_scale:
        for col in ("permitted_far_any", "far_est_frac"):
            out[col] = grid[col]
    if has_scale and has_gross:
        out["built_far_known"] = grid["built_far_known"]

    logger.info(
        "Value grid: %d properties -> %d occupied %.0f m cells (%d rows without coordinates)",
        len(pts), len(out), cell_m, missing.sum(),
    )
    return out


def _cell_lot_metrics(
    pts: pd.DataFrame,
    cells: pd.DataFrame,
    has_levy: bool,
    has_res: bool = False,
    has_nonres: bool = False,
    *,
    has_scale: bool = False,
    has_gross: bool = False,
) -> pd.DataFrame:
    """Per-cell lot acres + eligible dollar sums (FINDINGS_lot_dedupe heuristic).

    ``cells`` carries the already-computed ix/iy for each row of ``pts``
    (positionally aligned).

    With ``has_scale`` (``permitted_h_m``/``permitted_far``/``far_no_limit``
    from load_zoning.permitted_scale), also the cell's permitted scale, weighted
    by the deduped lot area of its eligible points (TODO T-123):

        scale_known_frac  share of that lot area whose permitted scale is known
        permitted_h_m     lot-weighted max height over the KNOWN land only
        permitted_far     same for FAR; NaN if any known land is a zone with no
                          FAR limit, since "no limit" has no number to average
        permitted_far_any same, with ``envelope_far`` (coverage x storeys, an
                          estimate) standing in for the no-limit zones; NaN if
                          any known no-limit land has no envelope
        far_est_frac      share of the KNOWN land whose FAR is that estimate

    With ``has_gross``, ``built_far``: Σ gross_area over eligible rows ÷ deduped
    lot m², the neighbourhood ``far`` formula one level down, NaN where no row
    records a floor area (build_hood_lot_acres explains why not 0).

    With both, ``built_far_known``: the same ratio over the points whose
    permitted scale is known, so Room to build (built ÷ ``permitted_far_any``)
    divides like for like. ``built_far`` counts land the permitted figures
    leave out.
    """
    per_point = _point_lot_stats(pts)
    ineligible = per_point[~per_point["eligible"]]

    rows = pd.DataFrame({
        "latitude": pts["latitude"].to_numpy(),
        "longitude": pts["longitude"].to_numpy(),
        "assessed_value": pts["assessed_value"].to_numpy(),
        "ix": cells["ix"].to_numpy(),
        "iy": cells["iy"].to_numpy(),
    })
    if has_levy:
        rows["levy"] = pts["levy"].to_numpy()
    if has_res:
        rows["res_levy"] = pts["res_levy"].to_numpy()
    if has_nonres:
        rows["nonres_levy"] = pts["nonres_levy"].to_numpy()
    if has_scale:
        for col in ("permitted_h_m", "permitted_far", "far_no_limit", "envelope_far"):
            rows[col] = pts[col].to_numpy()
    if has_gross:
        rows["gross_area"] = pts["gross_area"].to_numpy()
    rows = rows.merge(per_point, on=["latitude", "longitude"], how="left")

    if len(ineligible):
        dropped_value = rows.loc[~rows["eligible"], "assessed_value"].sum()
        logger.warning(
            "Lot-acre metric: %d points (%d rows, $%.0fM assessed) are "
            "lot-ineligible (majority-null or no usable lot_size) — excluded "
            "from the lot-acre denominator AND numerator, kept in ground-acre",
            len(ineligible), (~rows["eligible"]).sum(), dropped_value / 1e6,
        )

    elig = rows[rows["eligible"]].copy()
    # A multi-unit point's deduped lot_m2 is a POINT-level quantity — count it
    # once per point, not once per row.
    point_lots = elig.drop_duplicates(["latitude", "longitude"])
    lot_by_cell = point_lots.groupby(["ix", "iy"])["lot_m2"].sum() / SQ_M_PER_ACRE

    agg = {"assessed_value": "sum"}
    if has_levy:
        agg["levy"] = "sum"
    if has_res:
        agg["res_levy"] = "sum"
    if has_nonres:
        agg["nonres_levy"] = "sum"
    dollars = elig.groupby(["ix", "iy"]).agg(agg)

    out = dollars.join(lot_by_cell.rename("lot_acres"))
    if has_scale:
        out = out.join(_cell_scale(elig, point_lots))
    if has_gross:
        gross = (
            elig["gross_area"].where(elig["gross_area"] > 0)
            .groupby([elig["ix"], elig["iy"]]).sum(min_count=1)
        )
        out["built_far"] = gross / (out["lot_acres"] * SQ_M_PER_ACRE)
    if has_scale and has_gross:
        # Known-ness is the point's (its deduped row), as in _cell_scale, so a
        # point split across zones counts on one side only.
        pt_known = point_lots.set_index(["latitude", "longitude"])["permitted_h_m"].notna()
        row_known = pt_known.reindex(
            pd.MultiIndex.from_arrays([elig["latitude"], elig["longitude"]])
        ).to_numpy()
        gross_k = (
            elig["gross_area"].where((elig["gross_area"] > 0) & row_known)
            .groupby([elig["ix"], elig["iy"]]).sum(min_count=1)
        )
        lot_k = (
            point_lots["lot_m2"].where(point_lots["permitted_h_m"].notna())
            .groupby([point_lots["ix"], point_lots["iy"]]).sum(min_count=1)
        )
        out["built_far_known"] = gross_k / lot_k
    out = out.reset_index()
    out = out.rename(columns={
        "assessed_value": "value_eligible", "levy": "levy_eligible",
        "res_levy": "res_levy_eligible",
        "nonres_levy": "nonres_levy_eligible",
    })
    return out


def _cell_scale(elig: pd.DataFrame, point_lots: pd.DataFrame) -> pd.DataFrame:
    """Lot-weighted permitted scale per cell; see ``_cell_lot_metrics``.

    A point is ONE location, so it sits in one zone polygon and all its rows
    carry the same code. Rows that disagree would mean the zone join split a
    point; that is counted and the point's first row kept, not averaged.
    """
    scale_cols = ["permitted_h_m", "permitted_far", "far_no_limit", "envelope_far"]
    split = (
        elig.groupby(["latitude", "longitude"], sort=False)[scale_cols]
        .nunique(dropna=False).gt(1).any(axis=1)
    )
    if split.any():
        logger.warning(
            "Permitted scale: %d point(s) carry more than one zone's limits "
            "across their rows — kept the first row's", int(split.sum()),
        )
    p = point_lots
    known = p["permitted_h_m"].notna()
    w = p["lot_m2"]
    wk = w.where(known, 0.0)
    # eq(True), not astype(bool): a missing flag must not read as "no limit".
    no_limit = known & p["far_no_limit"].eq(True)
    far_any = p["permitted_far"].where(~no_limit, p["envelope_far"])
    df = pd.DataFrame({
        "ix": p["ix"], "iy": p["iy"],
        "w": w, "wk": wk,
        "wh": wk * p["permitted_h_m"].fillna(0.0),
        "wf": wk * p["permitted_far"].fillna(0.0),
        "no_limit": no_limit,
        "wa": wk * far_any.fillna(0.0),
        "wk_est": wk.where(no_limit, 0.0),
        "any_gap": known & far_any.isna(),
    })
    g = df.groupby(["ix", "iy"]).agg(
        w=("w", "sum"), wk=("wk", "sum"), wh=("wh", "sum"), wf=("wf", "sum"),
        no_limit=("no_limit", "any"), wa=("wa", "sum"), wk_est=("wk_est", "sum"),
        any_gap=("any_gap", "any"),
    )
    wk_pos = g["wk"].where(g["wk"] > 0)
    step = 10 ** SCALE_DECIMALS["scale_known_frac"]

    def floored(frac):
        # Floored, not rounded: a sliver of the other land must not export as 1.0.
        return frac.where(frac >= 1.0, np.floor(frac * step) / step)

    return pd.DataFrame({
        "scale_known_frac": floored(g["wk"] / g["w"]),
        "permitted_h_m": g["wh"] / wk_pos,
        "permitted_far": (g["wf"] / wk_pos).where(~g["no_limit"]),
        "permitted_far_any": (g["wa"] / wk_pos).where(~g["any_gap"]),
        "far_est_frac": floored(g["wk_est"] / wk_pos),
    })


def build_hood_lot_acres(df: pd.DataFrame) -> pd.DataFrame:
    """Per-hood eligible dollars + deduped lot acres for the neighbourhood
    lot-acre denominator (the Glass grid's per-cell rollup, at the hood unit).

    Mirrors ``_cell_lot_metrics`` one aggregation level up: it answers "what is
    this neighbourhood's assessed value / levy per acre of the parcel land its
    properties actually own", the Urban3-analogous land-productivity view that
    ``join_and_calculate`` divides and guards.

    ``df`` needs ``neighbourhood_name``/``latitude``/``longitude``/``lot_size``/
    ``assessed_value`` and optionally ``levy`` and ``gross_area``. Reuses the
    FINDINGS_lot_dedupe heuristic (``_point_lot_stats`` / ``SHARE_MAX_M2``): a
    point's deduped ``lot_m2`` is a POINT-level quantity, counted once per point;
    ineligible points (majority-null multi-unit, or no usable lot size) are
    excluded from BOTH the numerator and the denominator, and their count +
    value reported — no silent drops.

    Returns one row per hood that has any eligible point:
        neighbourhood_name
        lot_acres_eligible    float  Σ deduped lot acres over eligible points
        value_lot_eligible    float  Σ assessed_value over rows at those points
        revenue_lot_eligible  float  Σ levy — only when ``levy`` is present
        res_revenue_lot_eligible float  Σ res_levy (residential-class subset) —
                                     only when ``res_levy`` is present
        nonres_revenue_lot_eligible float  Σ nonres_levy (non-res-rate subset) —
                                     only when ``nonres_levy`` is present
        far                   float  built floor-area ratio (Σ gross_area over
                                     rows at eligible points ÷ deduped lot m²) —
                                     only when ``gross_area`` is present. The
                                     Development Lens B "underused" suitability
                                     proxy: low FAR = room to add. Floor area is
                                     summed per unit (each condo unit its own
                                     floor space); the land was already deduped
                                     once per point (docs/SPEC_development.md
                                     Lens B). **NaN — not 0.0 — where no eligible
                                     row records a floor area**, since absent data
                                     and nothing-built are different claims and
                                     far == 0 is the maximum-opportunity end of
                                     the Infill scale.
    """
    pts = df.loc[df["latitude"].notna() & df["longitude"].notna()]
    per_point = _point_lot_stats(pts[["latitude", "longitude", "lot_size"]])
    hood_of_point = (
        pts.groupby(["latitude", "longitude"], sort=False)["neighbourhood_name"].first()
    )
    per_point = per_point.merge(
        hood_of_point.rename("neighbourhood_name").reset_index(),
        on=["latitude", "longitude"],
    )

    lot_m2 = (
        per_point.loc[per_point["eligible"]]
        .groupby("neighbourhood_name")["lot_m2"].sum()
    )
    lot_acres = (lot_m2 / SQ_M_PER_ACRE).rename("lot_acres_eligible")

    # Eligible dollars: every row at an eligible point (a multi-unit point's
    # units are all separately levied — sum the rows; the lot area was already
    # deduped once per point above). ``gross_area`` (Lens B FAR numerator) is
    # summed the same way — per unit, over eligible-point rows.
    rows = pts.merge(
        per_point[["latitude", "longitude", "eligible"]],
        on=["latitude", "longitude"], how="left",
    )
    eligible = rows["eligible"].fillna(False)
    agg = {"assessed_value": "sum"}
    has_levy = "levy" in df.columns
    if has_levy:
        agg["levy"] = "sum"
    if "res_levy" in df.columns:
        agg["res_levy"] = "sum"
    if "nonres_levy" in df.columns:
        agg["nonres_levy"] = "sum"
    has_gross = "gross_area" in df.columns
    dollars = rows.loc[eligible].groupby("neighbourhood_name").agg(agg)
    if has_gross:
        # Null AND zero both mean "no floor area recorded" — DATA.md counts them
        # together (~6.2% of rows) — so both are masked out before the sum, and a
        # hood with no usable value at all sums to NaN rather than 0.0. A plain
        # sum makes absent data indistinguishable from nothing-built — and
        # far == 0 is the maximum OPPORTUNITY end of the Infill scale, so the
        # gap reads as a finding (docs/FINDINGS_infill_granularity.md).
        elig_rows = rows.loc[eligible]
        gross = (
            elig_rows["gross_area"].where(elig_rows["gross_area"] > 0)
            .groupby(elig_rows["neighbourhood_name"]).sum(min_count=1)
        )

    ineligible = per_point[~per_point["eligible"]]
    if len(ineligible):
        dropped_value = rows.loc[~eligible, "assessed_value"].sum()
        logger.info(
            "Hood lot-acre: %d points (%d rows, $%.0fM assessed) lot-ineligible "
            "— excluded from the lot-acre numerator AND denominator (ground-acre "
            "unaffected)",
            len(ineligible), int((~eligible).sum()), dropped_value / 1e6,
        )

    out = dollars.join(lot_acres, how="outer")
    if has_gross:
        # FAR = Σ floor area (m²) / Σ deduped lot area (m²), dimensionless.
        # NaN where a hood has floor area but no eligible lot m² (guarded by the
        # outer join filling lot_m2 with NaN → ratio NaN, not a divide-by-zero),
        # and NaN where no eligible row recorded a floor area at all.
        out["far"] = gross.reindex(out.index) / lot_m2.reindex(out.index)
        no_far = out["far"].isna().sum()
        if no_far:
            logger.info(
                "FAR: %d of %d hoods have no eligible row with a recorded "
                "gross_area — far is NaN there (off the Infill scale), not 0",
                int(no_far), len(out),
            )
    out = out.reset_index()
    return out.rename(columns={
        "assessed_value": "value_lot_eligible", "levy": "revenue_lot_eligible",
        "res_levy": "res_revenue_lot_eligible",
        "nonres_levy": "nonres_revenue_lot_eligible",
    })


def check_lot_acre_bounds(
    df: pd.DataFrame,
    boundaries: pd.DataFrame,
    known_outliers: tuple[str, ...] = KNOWN_BOUND_OUTLIERS,
) -> pd.DataFrame:
    """Physical-bound validation: per-hood deduped lot acres <= boundary acres.

    ``df`` needs ``neighbourhood_name``/``latitude``/``longitude``/``lot_size``;
    ``boundaries`` needs ``neighbourhood_name``/``area_acres`` (load_boundaries
    contract). Raises RuntimeError on any violation NOT in ``known_outliers``
    (a new violation means the dedupe heuristic broke or the data regime
    changed — docs/FINDINGS_lot_dedupe.md §4.1). Returns the per-hood ratio
    frame for inspection.
    """
    pts = df.loc[df["latitude"].notna() & df["longitude"].notna()]
    per_point = _point_lot_stats(pts)
    hood_of_point = (
        pts.groupby(["latitude", "longitude"], sort=False)["neighbourhood_name"].first()
    )
    per_point = per_point.merge(
        hood_of_point.rename("neighbourhood_name").reset_index(),
        on=["latitude", "longitude"],
    )
    hood_lot = (
        per_point.loc[per_point["eligible"]]
        .groupby("neighbourhood_name")["lot_m2"].sum() / SQ_M_PER_ACRE
    )
    ratios = (
        boundaries[["neighbourhood_name", "area_acres"]]
        .merge(hood_lot.rename("lot_acres"), on="neighbourhood_name", how="inner")
    )
    ratios["ratio"] = ratios["lot_acres"] / ratios["area_acres"]

    over = ratios[ratios["ratio"] > 1.0]
    new = over[~over["neighbourhood_name"].isin(known_outliers)]
    logger.info(
        "Lot-acre bound check: %d hoods, median ratio %.2f, %d over 1.0 (%d known)",
        len(ratios), ratios["ratio"].median(), len(over), len(over) - len(new),
    )
    if len(new):
        detail = ", ".join(
            f"{r.neighbourhood_name}={r.ratio:.2f}" for r in new.itertuples()
        )
        raise RuntimeError(
            f"lot-acre bound violated in {len(new)} hood(s) not on the "
            f"known-outlier list: {detail} — the lot_size dedupe heuristic "
            "no longer holds (docs/FINDINGS_lot_dedupe.md)"
        )
    return ratios


def export_value_grid(
    df: pd.DataFrame, out_path: str | Path, cell_m: float = 100.0
) -> dict:
    """Write the grid to ``out_path`` as compact flat JSON; return summary stats.

    Per-acre dollar values are rounded to whole dollars and corners to 6 dp
    (~0.1 m) — display precision; all analysis stays upstream. Lot-acre slots
    are ``null`` where the cell has no eligible lot acres.
    """
    grid = build_value_grid(df, cell_m=cell_m)
    has_revenue = "revenue_per_acre" in grid.columns
    has_lot = "value_per_lot_acre" in grid.columns
    has_res = "res_revenue_per_acre" in grid.columns
    has_nonres = "nonres_revenue_per_acre" in grid.columns
    has_year = "median_year_built" in grid.columns
    has_exempt = "exempt_frac" in grid.columns
    dist_cols = [c for c in DIST_COLUMNS if c in grid.columns]
    scale_cols = [c for c in SCALE_COLUMNS if c in grid.columns]
    exempt_cls_cols = [f"exempt_frac_{c}" for c in EXEMPT_LEVY_CLASSES
                       if f"exempt_frac_{c}" in grid.columns]

    # New columns append at the END so existing slots keep their positions
    # (the web reads the map by columns.indexOf — order-independent — but a
    # stable prefix keeps old/new files diffable).
    columns = ["lon", "lat", "value_per_acre"]
    if has_revenue:
        columns.append("revenue_per_acre")
    if has_lot:
        columns.append("value_per_lot_acre")
        if has_revenue:
            columns.append("revenue_per_lot_acre")
    if has_res:
        columns.append("res_revenue_per_acre")
        if has_lot:
            columns.append("res_revenue_per_lot_acre")
    if has_year:
        columns.append("median_year_built")
    if has_nonres:
        columns.append("nonres_revenue_per_acre")
        if has_lot:
            columns.append("nonres_revenue_per_lot_acre")
    if has_exempt:
        columns.append("exempt_frac")
    columns.extend(dist_cols)
    columns.extend(exempt_cls_cols)
    columns.extend(scale_cols)

    def _int(v) -> int | None:
        return None if pd.isna(v) else round(v)

    rows = []
    for t in grid.itertuples(index=False):
        row = [round(t.lon, 6), round(t.lat, 6), round(t.value_per_acre)]
        if has_revenue:
            row.append(round(t.revenue_per_acre))
        if has_lot:
            row.append(_int(t.value_per_lot_acre))
            if has_revenue:
                row.append(_int(t.revenue_per_lot_acre))
        if has_res:
            row.append(round(t.res_revenue_per_acre))
            if has_lot:
                row.append(_int(t.res_revenue_per_lot_acre))
        if has_year:
            row.append(_int(t.median_year_built))
        if has_nonres:
            row.append(round(t.nonres_revenue_per_acre))
            if has_lot:
                row.append(_int(t.nonres_revenue_per_lot_acre))
        if has_exempt:
            # A fraction, so NOT _int — and null where the cell has no levy
            # to apportion, which the web reads as "not flagged".
            row.append(None if pd.isna(t.exempt_frac) else t.exempt_frac)
        for col in dist_cols:
            # Whole metres — the graph snaps at 0.1 m and the source is road
            # centrelines, so anything finer would be false precision. Null
            # where no amenity is reachable, never a large sentinel.
            row.append(_int(getattr(t, col)))
        for col in exempt_cls_cols:
            v = getattr(t, col)
            row.append(None if pd.isna(v) else v)
        for col in scale_cols:
            v = getattr(t, col)
            row.append(None if pd.isna(v) else round(float(v), SCALE_DECIMALS[col]))
        rows.append(row)

    payload = {
        "cell_m": cell_m,
        "crs_note": "cells binned in EPSG:3400; SW corners reprojected to WGS84",
        "columns": columns,
        "cells": rows,
    }
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, separators=(",", ":"))

    stats = {
        "n_cells": len(rows),
        "cell_m": cell_m,
        "has_revenue": has_revenue,
        "has_lot": has_lot,
        "has_res": has_res,
        "has_nonres": has_nonres,
        "has_year": has_year,
        "has_exempt": has_exempt,
        "dist_columns": dist_cols,
        "exempt_class_columns": exempt_cls_cols,
        "scale_columns": scale_cols,
        "bytes": out_path.stat().st_size,
    }
    if has_lot:
        stats["n_cells_without_lot"] = int(grid["value_per_lot_acre"].isna().sum())
    if has_year:
        stats["n_cells_without_year"] = int(grid["median_year_built"].isna().sum())
    if has_exempt:
        stats["n_cells_without_exempt"] = int(grid["exempt_frac"].isna().sum())
    for col in dist_cols + exempt_cls_cols + scale_cols:
        stats[f"n_cells_without_{col}"] = int(grid[col].isna().sum())
    logger.info(
        "Wrote %s: %d cells, %.1f MB", out_path.name, stats["n_cells"], stats["bytes"] / 1e6
    )
    return stats
