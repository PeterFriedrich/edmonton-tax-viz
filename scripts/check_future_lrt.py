"""Future-LRT guard: file an issue when a hand-kept future station has opened.

``data/future_lrt_stations.csv`` lists LRT stations under construction, by hand,
because no open dataset carries them (data/DATA.md "Future LRT stations"). The
GTFS feed does carry a station once trains serve it, so GTFS is what tells us
one has opened. ``load_future_lrt_stations`` already drops an opened station
from the future set, so the map stays right without anyone acting. The CSV row
is then stale, and this guard is how someone hears about it: before it, the
only signal was a pipeline log line.

  * a future station within ``OPENED_M`` of an open GTFS station →
    ``flagged=<n>`` and a markdown report; CI files an issue.
  * none → ``flagged=0``.

Always exits 0. If it cannot check (a missing file, a GTFS derivation error) it
sets ``flagged=error`` and the issue says the check did not run.

Usage:
    python scripts/check_future_lrt.py                   # live data/raw + the CSV
    python scripts/check_future_lrt.py --report out.md   # write the issue body
"""

import argparse
import logging
import os
import sys
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from load_transit import derive_lrt_stations, opened_future_stations  # noqa: E402

RAW = ROOT / "data" / "raw"
DEFAULT_FUTURE_CSV = ROOT / "data" / "future_lrt_stations.csv"
ERROR_TITLE = "⚠️ Future-LRT guard could not run"


def render(opened: pd.DataFrame) -> str:
    """Markdown body for the GitHub issue."""
    lines = [
        "The weekly refresh found station(s) in `data/future_lrt_stations.csv` that "
        "now sit next to an open station in the GTFS feed, so they have opened.",
        "",
        "**Nothing is wrong on the site**: the pipeline already dropped them from the "
        "future set, and no distance changes. The CSV row is stale.",
        "",
        "| Future station | Open GTFS station | Distance |",
        "|---|---|---|",
    ]
    for r in opened.itertuples():
        lines.append(f"| `{r.station_name}` | `{r.open_station}` | {r.dist_m:.0f} m |")
    lines += [
        "",
        "**Triage:** `docs/RUNBOOK.md` §0h. In short: remove the row(s) from the CSV, "
        "update the `#amenity-future-row` tooltip in `web/index.html` and the counts in "
        "`test_future_stations_tooltip_matches_the_file` (it fails until both agree), "
        "and close this issue when the PR lands.",
    ]
    return "\n".join(lines) + "\n"


def _load_live(future_csv: Path, raw: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    future = pd.read_csv(future_csv, dtype={"station_name": str})
    open_stations = derive_lrt_stations(
        raw / "gtfs_stops.csv", raw / "gtfs_routes.csv",
        raw / "gtfs_trips.csv", raw / "gtfs_stop_times.csv",
    )
    return future, open_stations


def _write_github_output(**kv: object) -> None:
    out = os.environ.get("GITHUB_OUTPUT")
    if not out:
        return
    with open(out, "a") as f:
        for k, v in kv.items():
            f.write(f"{k}={v}\n")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--future-csv", type=Path, default=DEFAULT_FUTURE_CSV)
    p.add_argument("--raw", type=Path, default=RAW, help="folder holding the gtfs_*.csv files")
    p.add_argument("--report", type=Path, help="write the markdown issue body here")
    args = p.parse_args(argv)
    logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s: %(message)s")

    try:
        future, open_stations = _load_live(args.future_csv, args.raw)
        opened = opened_future_stations(future, open_stations)
    except Exception as exc:  # noqa: BLE001 — any failure here is "could not check"
        # Never the all-clear: flagged=0 would claim a check that did not run.
        logger.error("Future-LRT guard could not run: %r", exc)
        if args.report:
            args.report.write_text(
                "The future-LRT guard (`scripts/check_future_lrt.py`) could not run, so "
                "opened stations went UNCHECKED this refresh. Nothing is blocked.\n\n"
                f"```\n{exc!r}\n```\n\nTriage: `docs/RUNBOOK.md` §0h.\n"
            )
        _write_github_output(flagged="error", title=ERROR_TITLE, names="")
        return 0

    if opened.empty:
        logger.info("Future-LRT guard OK: none of %d future stations has opened.", len(future))
        _write_github_output(flagged=0)
        return 0

    names = sorted(opened["station_name"])
    logger.warning("Future LRT station(s) opened: %s", ", ".join(names))
    if args.report:
        args.report.write_text(render(opened))
    title = f"⚠️ Future LRT station opened — {' | '.join(names)}"
    _write_github_output(flagged=len(names), title=title, names="|".join(names))
    return 0


if __name__ == "__main__":
    sys.exit(main())
