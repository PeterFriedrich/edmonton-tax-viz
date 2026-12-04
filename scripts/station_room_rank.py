"""Rank LRT stations on what the zoning permits within a walk of them (T-123 step 4).

Two lists, because they answer different questions (Peter, S282):

  * **Underzoned**: the share of a station's known land whose permitted floor
    area is in the lowest class (up to 1.5× the lot), then the median permitted
    FAR. High share, low FAR = the zoning allows little near the station.
  * **Underbuilt** (Room to build): the median of built ÷ permitted floor area.
    Low = the zoning allows much more than stands there today.

A station's catchment is the map's own LRT band: cells whose ``dist_lrt_m``
(the median walk of the cell's properties) is within ``--band`` metres. Each
cell is credited to ONE station, the nearest by road-network walk from the
cell's centre, so adjacent downtown stations never count a cell twice.

The "known" rules are the app's: ``farKnown`` (scale known on ≥ half the land
and a permitted FAR) for the underzoned list, ``roomKnown`` (that plus a
built FAR and a non-zero permitted FAR) for the underbuilt one. A station with
fewer than ``MIN_KNOWN`` known cells is listed as not ranked, with its counts,
never dropped.

Usage:
    python scripts/station_room_rank.py                 # print the markdown
    python scripts/station_room_rank.py --write         # refresh the doc section
"""

import argparse
import json
import logging
import sys
from pathlib import Path

import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

RAW = ROOT / "data" / "raw"
GRID = ROOT / "web" / "data" / "value_grid.json"
STATUS = ROOT / "web" / "data" / "status.json"
DOC = ROOT / "docs" / "FINDINGS_station_room.md"
BEGIN = "<!-- BEGIN station_room_rank.py output -->"
END = "<!-- END station_room_rank.py output -->"

# Mirrors web/index.html: SCALE_KNOWN_MIN, the first FAR_STEPS bound and the
# second ROOM_STEPS bound.
SCALE_KNOWN_MIN = 0.5
LOW_FAR = 1.5
LOW_ROOM_PCT = 20

MIN_KNOWN = 10  # known cells a station needs to be ranked; the app has no counterpart


def far_known(df: pd.DataFrame) -> pd.Series:
    return (df["scale_known_frac"] >= SCALE_KNOWN_MIN) & df["permitted_far_any"].notna()


def room_known(df: pd.DataFrame) -> pd.Series:
    return far_known(df) & df["built_far_known"].notna() & (df["permitted_far_any"] > 0)


def summarise(cells: pd.DataFrame, band_m: float, stations: list[str]) -> pd.DataFrame:
    """One row per station in ``stations``, from cells carrying ``station`` and the grid columns.

    A station with no cell in the band still gets a row (``cells`` 0), so it
    reaches the not-ranked table instead of vanishing.

    ``station`` is the nearest station's name, or NaN when no station is
    reachable by walk from the cell centre; those cells are counted in the
    returned frame's ``attrs['unassigned']``, not silently dropped.
    """
    in_band = cells[cells["dist_lrt_m"] <= band_m]
    unassigned = int(in_band["station"].isna().sum())
    in_band = in_band[in_band["station"].notna()].copy()
    in_band["far_ok"] = far_known(in_band)
    in_band["room_ok"] = room_known(in_band)
    in_band["room_pct"] = 100 * in_band["built_far_known"] / in_band["permitted_far_any"]
    rows = []
    for name, g in in_band.groupby("station"):
        f = g[g["far_ok"]]
        r = g[g["room_ok"]]
        rows.append({
            "station": name,
            "cells": len(g),
            "far_known": len(f),
            "known_pct": 100 * len(f) / len(g),
            "est_pct": 100 * f["far_est_frac"].mean() if len(f) else np.nan,
            "low_far_pct": 100 * (f["permitted_far_any"] <= LOW_FAR + 1e-9).mean() if len(f) else np.nan,
            "median_far": f["permitted_far_any"].median() if len(f) else np.nan,
            "room_known": len(r),
            "est_room_pct": 100 * r["far_est_frac"].mean() if len(r) else np.nan,
            "median_far_room": r["permitted_far_any"].median() if len(r) else np.nan,
            "median_room_pct": r["room_pct"].median() if len(r) else np.nan,
            "low_room_pct": 100 * (r["room_pct"] <= LOW_ROOM_PCT + 1e-9).mean() if len(r) else np.nan,
        })
    for name in sorted(set(stations) - set(in_band["station"])):
        rows.append({"station": name, "cells": 0, "far_known": 0, "room_known": 0})
    out = pd.DataFrame(rows)
    out.attrs["unassigned"] = unassigned
    out.attrs["cells_in_band"] = len(in_band) + unassigned
    return out


def underzoned(summary: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    ok = summary["far_known"] >= MIN_KNOWN
    ranked = summary[ok].sort_values(["low_far_pct", "median_far"], ascending=[False, True])
    return ranked, summary[~ok].sort_values("station")


def underbuilt(summary: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    ok = summary["room_known"] >= MIN_KNOWN
    ranked = summary[ok].sort_values(["median_room_pct", "low_room_pct"], ascending=[True, False])
    return ranked, summary[~ok].sort_values("station")


def nearest_station(grid: pd.DataFrame) -> tuple[pd.Series, list[str]]:
    """Nearest open LRT station by road-network walk from each cell's centre, and every station's name."""
    from pyproj import Transformer

    from amenity_distance import build_road_graph, network_distance_m
    from load_transit import derive_lrt_stations

    stations = derive_lrt_stations(
        RAW / "gtfs_stops.csv", RAW / "gtfs_routes.csv",
        RAW / "gtfs_trips.csv", RAW / "gtfs_stop_times.csv",
    ).reset_index(drop=True)
    # Grid lon/lat are SW corners in EPSG:3400 (value_grid.json crs_note).
    to = Transformer.from_crs(4326, 3400, always_xy=True)
    back = Transformer.from_crs(3400, 4326, always_xy=True)
    x, y = to.transform(grid["lon"].to_numpy(), grid["lat"].to_numpy())
    half = 50.0
    lon, lat = back.transform(x + half, y + half)
    pts = pd.DataFrame({"longitude": lon, "latitude": lat})
    graph = build_road_graph(str(RAW / "roads.geojson"))
    dist = np.column_stack([
        network_distance_m(graph, pts, stations.iloc[[i]], stations.at[i, "station_name"])
        for i in range(len(stations))
    ])
    reachable = np.isfinite(dist).any(axis=1)
    idx = np.argmin(np.where(np.isfinite(dist), dist, np.inf), axis=1)
    names = stations["station_name"].to_numpy()[idx].astype(object)
    names[~reachable] = np.nan
    return pd.Series(names, index=grid.index), stations["station_name"].tolist()


def _fmt(v, nd=0, suffix=""):
    return "—" if pd.isna(v) else f"{v:.{nd}f}{suffix}"


def render(summary: pd.DataFrame, band_m: float, grid_date: str, gtfs_date: str = "") -> str:
    uz, uz_out = underzoned(summary)
    ub, ub_out = underbuilt(summary)
    lines = [
        f"Grid `web/data/value_grid.json` generated {grid_date}; {len(summary)} stations from "
        f"the local GTFS ({gtfs_date or 'date unknown'}), which must be the station set the grid's "
        f"`dist_lrt_m` was built with; {band_m:.0f} m LRT band "
        f"(`dist_lrt_m`), {summary.attrs['cells_in_band']} cells, each credited to its nearest "
        f"station by walk; {summary.attrs['unassigned']} reached no station and are not in any row. "
        f"Ranked when a station has at least {MIN_KNOWN} known cells. "
        "*Estimated* is the mean over the row's known cells of each cell's share of known "
        "land whose permitted floor area is the RS/RSF/RSM coverage × storeys estimate.",
        "",
        f"### Underzoned: share of known land permitted up to {LOW_FAR}× the lot",
        "",
        f"| # | Station | Cells | Known | Estimated | ≤ {LOW_FAR:g}× | Median permitted FAR |",
        "|---|---|---|---|---|---|---|",
    ]
    for i, r in enumerate(uz.itertuples(), 1):
        lines.append(
            f"| {i} | {r.station} | {r.cells} | {r.far_known} ({_fmt(r.known_pct, 0, '%')}) "
            f"| {_fmt(r.est_pct, 0, '%')} | {_fmt(r.low_far_pct, 0, '%')} | {_fmt(r.median_far, 2)} |"
        )
    lines += [
        "",
        "### Underbuilt (Room to build): median built ÷ permitted floor area",
        "",
        f"| # | Station | Cells | Known | Estimated | Median built | ≤ {LOW_ROOM_PCT}% built | Median permitted FAR |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for i, r in enumerate(ub.itertuples(), 1):
        lines.append(
            f"| {i} | {r.station} | {r.cells} | {r.room_known} ({_fmt(100 * r.room_known / r.cells, 0, '%')}) "
            f"| {_fmt(r.est_room_pct, 0, '%')} | {_fmt(r.median_room_pct, 0, '%')} "
            f"| {_fmt(r.low_room_pct, 0, '%')} | {_fmt(r.median_far_room, 2)} |"
        )
    uz_miss, ub_miss = set(uz_out["station"]), set(ub_out["station"])
    lines += ["", f"### Not ranked (fewer than {MIN_KNOWN} known cells in a list)", ""]
    if not uz_miss | ub_miss:
        lines.append("None.")
    else:
        lines += ["| Station | Missing from | Cells | Known (floor area) | Known (room) |",
                  "|---|---|---|---|---|"]
        for r in summary[summary["station"].isin(uz_miss | ub_miss)].sort_values("station").itertuples():
            missing = ("both" if r.station in uz_miss and r.station in ub_miss
                       else "underzoned" if r.station in uz_miss else "underbuilt")
            lines.append(f"| {r.station} | {missing} | {r.cells} | {r.far_known} | {r.room_known} |")
    return "\n".join(lines) + "\n"


def write_section(doc: Path, body: str) -> None:
    text = doc.read_text()
    a, b = text.index(BEGIN), text.index(END)
    doc.write_text(text[: a + len(BEGIN)] + "\n" + body + text[b:])


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--band", type=float, default=600.0, help="LRT band in metres (default 600)")
    p.add_argument("--write", action="store_true", help=f"rewrite the generated section of {DOC.name}")
    args = p.parse_args(argv)
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s %(name)s: %(message)s")

    g = json.loads(GRID.read_text())
    grid = pd.DataFrame(g["cells"], columns=g["columns"])
    grid["station"], stations = nearest_station(grid)
    summary = summarise(grid, args.band, stations)
    gtfs_date = pd.Timestamp((RAW / "gtfs_stops.csv").stat().st_mtime, unit="s").strftime("%Y-%m-%d")
    body = render(summary, args.band, json.loads(STATUS.read_text())["generated"], gtfs_date)
    if args.write:
        write_section(DOC, body)
    else:
        print(body, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
