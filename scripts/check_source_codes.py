"""Data-code guard: file an issue when a source starts using a code we don't map.

The loaders hold explicit code lists (runoff zones, permit types, fire event
groups, ...). A value missing from its list is kept or left out by that loader's
own rule and warned about, but only in the refresh log, which nobody reads (58
warnings on 2026-12-21, all routine). This compares each raw column with the list its loader
imports, so there is no second copy of any list to go stale.

Not covered here, because the monthly digest reads them upstream
(``scripts/vintage_report.py``): zoning categories and road classes. Assessment
classes need no guard: an unknown one already raises in ``apply_tax_rates.py``.

  * a NEW code → ``flagged=<n>`` and a markdown report; CI files an issue.
  * a code in the ``source_codes_unmapped`` baseline
    (``data/expected_unmatched.json``) is quiet; one that left the source only
    logs a warning.
  * a list that can't be read is flagged as "could not check", on its own: the
    other lists are still checked, and it never reads as the all-clear.

Always exits 0: a new code is a decision for a person, not a reason to hold the
weekly publish.

Usage:
    python scripts/check_source_codes.py                   # live data/raw + baseline
    python scripts/check_source_codes.py --report out.md   # write the issue body
"""

import argparse
import json
import logging
import os
import sys
from pathlib import Path
from typing import Callable, NamedTuple

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

logger = logging.getLogger(__name__)

DEFAULT_RAW = ROOT / "data" / "raw"
DEFAULT_BASELINE = ROOT / "data" / "expected_unmatched.json"
BASELINE_KEY = "source_codes_unmapped"
NOT_CHECKED = "could not check"
BLANK = "<blank>"
# Past this many new codes in one list, the column changed format: report the list
# once. GitHub refuses an issue body over 65,536 characters, and that refusal
# would be silent (the filing step is continue-on-error).
MANY = 20
MANY_CODES = "many codes at once"
MAX_CODE_CHARS = 120
MAX_ERROR_CHARS = 500


def _text(values: pd.Series) -> pd.Series:
    """Stripped strings with blanks as NA, the way the loaders read a code."""
    s = values.astype("string").str.strip()
    return s.mask(s == "")


def _runoff_zones(raw: Path) -> tuple[pd.Series, set[str]]:
    from load_stormwater import OLD_BYLAW_CODES, ZONE_RUNOFF, _base_zone  # noqa: PLC0415

    df = pd.read_csv(raw / "Property_Info__Current_Calendar_Year_.csv",
                     usecols=["zoning"], low_memory=False)
    # A null zone is normal (the loader falls back to the zoning polygon).
    return _base_zone(df["zoning"]).dropna(), set(ZONE_RUNOFF) | OLD_BYLAW_CODES


def _permit_codes(raw: Path, column: str) -> pd.Series:
    import main as pipeline  # noqa: PLC0415 — heavy import; main.py owns the window pins

    df = pd.read_csv(raw / "building_permits.csv", usecols=["year", column], low_memory=False)
    year = pd.to_numeric(df["year"], errors="coerce")
    return _text(df.loc[year.isin(pipeline.PERMIT_YEARS_LONG), column]).dropna()


def _work_types(raw: Path) -> tuple[pd.Series, set[str]]:
    from load_permits import KNOWN_WORK_TYPES  # noqa: PLC0415

    return _permit_codes(raw, "work_type"), set(KNOWN_WORK_TYPES)


def _building_types(raw: Path) -> tuple[pd.Series, set[str]]:
    from load_permits import KNOWN_BUILDING_TYPES  # noqa: PLC0415

    return _permit_codes(raw, "building_type"), set(KNOWN_BUILDING_TYPES)


def _fire_groups(raw: Path) -> tuple[pd.Series, set[str]]:
    import main as pipeline  # noqa: PLC0415
    from load_fire import KNOWN_GROUPS, NOISE_GROUPS, _resolve_dispatch_column  # noqa: PLC0415

    path = raw / "fire_response.csv"
    when_col = _resolve_dispatch_column(pd.read_csv(path, nrows=0).columns)
    df = pd.read_csv(path, usecols=[when_col, "event_type_group", "event_description"],
                     low_memory=False)
    when = pd.to_datetime(df[when_col], errors="coerce", format="mixed")
    df = df.loc[when.dt.year.isin(pipeline.FIRE_YEARS)]
    # The loader's rule: the description, else the bare code.
    group = _text(df["event_description"]).fillna(_text(df["event_type_group"]))
    return group.str.upper().dropna(), set(KNOWN_GROUPS) | set(NOISE_GROUPS)


def _route_types(raw: Path) -> tuple[pd.Series, set[str]]:
    from load_transit import ROUTE_MODE  # noqa: PLC0415

    df = pd.read_csv(raw / "gtfs_routes.csv", dtype=str)
    return _text(df["route_type_descr"]).str.upper().fillna(BLANK), set(ROUTE_MODE)


def _bike_classes(raw: Path) -> tuple[pd.Series, set[str]]:
    from load_bike import CLASSIFICATION_GROUP  # noqa: PLC0415

    features = json.loads((raw / "bike_routes.geojson").read_text())["features"]
    df = pd.DataFrame([f["properties"] for f in features])
    built = ~df["route_coming_soon"].astype(bool)
    # Not stripped: the loader matches the raw value, so a padded one misses.
    return df.loc[built, "classification"].fillna(BLANK), set(CLASSIFICATION_GROUP)


def _epsb_types(raw: Path) -> tuple[pd.Series, set[str]]:
    from load_schools import EPSB_TYPE_IS_CATCHMENT  # noqa: PLC0415

    df = pd.read_csv(raw / "schools_public.csv", dtype=str)
    return df["sch_type"].fillna(BLANK), set(EPSB_TYPE_IS_CATCHMENT)


def _ecsd_levels(raw: Path) -> tuple[pd.Series, set[str]]:
    from load_schools import ECSD_LEVEL_IS_CATCHMENT  # noqa: PLC0415

    df = pd.read_csv(raw / "schools_catholic.csv", dtype=str)
    return df["grade_level"].fillna(BLANK), set(ECSD_LEVEL_IS_CATCHMENT)


class CodeList(NamedTuple):
    read: Callable[[Path], tuple[pd.Series, set[str]]]
    effect: str   # what the loader does with a code it doesn't know
    where: str    # the list to extend


CODE_LISTS: dict[str, CodeList] = {
    "runoff zone": CodeList(
        _runoff_zones, "left out of the stormwater model", "`ZONE_RUNOFF` (or `OLD_BYLAW_CODES`), `src/load_stormwater.py`"),
    "permit work type": CodeList(
        _work_types, "not counted as new construction", "`NEW_WORK_TYPES` if it is new construction, else `KNOWN_WORK_TYPES`, `src/load_permits.py`"),
    "permit building type": CodeList(
        _building_types, "counted as neither residential nor industrial",
        "`RESIDENTIAL_BUILDING_TYPES` or `INDUSTRIAL_BUILDING_TYPES` if it is one, else "
        "`KNOWN_BUILDING_TYPES`, `src/load_permits.py`"),
    "fire event group": CodeList(
        _fire_groups, "counted as a real dispatch", "`NOISE_GROUPS` if it is not a dispatch, else `KNOWN_GROUPS`, `src/load_fire.py`"),
    "transit route type": CodeList(
        _route_types, "counted in the total as 'other'", "`ROUTE_MODE`, `src/load_transit.py`"),
    "bike class": CodeList(
        _bike_classes, "left out of the bike metric", "`CLASSIFICATION_GROUP`, `src/load_bike.py`"),
    "public school type": CodeList(
        _epsb_types, "counted as a catchment school", "`EPSB_TYPE_IS_CATCHMENT`, `src/load_schools.py`"),
    "Catholic school level": CodeList(
        _ecsd_levels, "counted as a catchment school", "`ECSD_LEVEL_IS_CATCHMENT`, `src/load_schools.py`"),
}


def code_id(list_name: str, code: str) -> str:
    """``list: code``, safe for a markdown cell, a "|"-joined output and one line."""
    clean = " ".join(str(code).split()).replace("|", "/").replace("`", "'")
    return f"{list_name}: {clean[:MAX_CODE_CHARS]}"


def unmapped(codes: pd.Series, known: set[str]) -> dict[str, int]:
    """Rows per code that is in the data but not in the loader's list."""
    return {str(c): int(n) for c, n in codes[~codes.isin(known)].value_counts().items()}


def scan(raw: Path) -> tuple[dict[str, tuple[str, int]], dict[str, str]]:
    """``({id: (list name, rows)}, {list name: error})`` over every code list."""
    found: dict[str, tuple[str, int]] = {}
    errors: dict[str, str] = {}
    for name, spec in CODE_LISTS.items():
        try:
            codes, known = spec.read(raw)
            if codes.empty:
                raise ValueError("no codes read — wrong column, window or an empty file")
            hits = unmapped(codes, known)
        except Exception as exc:  # noqa: BLE001 — reported per list, never the all-clear
            logger.error("Could not check %s codes: %r", name, exc)
            errors[name] = repr(exc)
            continue
        logger.info("%s: %d codes in use, %d unmapped %s", name, codes.nunique(), len(hits), hits or "")
        for code, rows in hits.items():
            found[code_id(name, code)] = (name, rows)
    return found, errors


def collapse(added: dict[str, tuple[str, int]]) -> dict[str, tuple[str, int]]:
    """A list with more than ``MANY`` new codes becomes one entry with a fixed id."""
    out: dict[str, tuple[str, int]] = {}
    for name in CODE_LISTS:
        hits = {cid: v for cid, v in added.items() if v[0] == name}
        if len(hits) > MANY:
            logger.warning("%s: %d new codes at once, e.g. %s", name, len(hits), sorted(hits)[:5])
            hits = {code_id(name, MANY_CODES): (name, sum(rows for _, rows in hits.values()))}
        out.update(hits)
    return out


def render(added: dict[str, tuple[str, int]], errors: dict[str, str]) -> str:
    """Markdown issue body. Every flagged id appears in backticks: CI dedups on that."""
    lines = []
    if added:
        lines += [
            "The weekly refresh found code(s) in a source file that the loader's list doesn't have.",
            "",
            "| Code | Rows | What happens to those rows now | List to extend |",
            "|---|---|---|---|",
        ]
        for cid, (name, rows) in sorted(added.items(), key=lambda kv: -kv[1][1]):
            lines.append(f"| `{cid}` | {rows:,} | {CODE_LISTS[name].effect} | {CODE_LISTS[name].where} |")
        lines.append("")
    if errors:
        lines += ["These could **not be checked**, so a new code in them would go unseen:", ""]
        lines += [f"- `{code_id(name, NOT_CHECKED)}`: {' '.join(err.split())[:MAX_ERROR_CHARS]}" for name, err in errors.items()]
        lines.append("")
    lines += [
        "**Nothing is blocked by this check.** Triage: `docs/RUNBOOK.md` §0j. Close this "
        "issue when the PR lands.",
    ]
    return "\n".join(lines) + "\n"


def _write_github_output(**kv: object) -> None:
    out = os.environ.get("GITHUB_OUTPUT")
    if not out:
        return
    with open(out, "a") as f:
        for k, v in kv.items():
            f.write(f"{k}={v}\n")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--raw-dir", type=Path, default=DEFAULT_RAW)
    p.add_argument("--baseline", type=Path, default=DEFAULT_BASELINE)
    p.add_argument("--report", type=Path, help="write the markdown issue body here")
    args = p.parse_args(argv)
    logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s: %(message)s")

    found, errors = scan(args.raw_dir)
    try:
        expected = set(json.loads(args.baseline.read_text())[BASELINE_KEY])
    except Exception as exc:  # noqa: BLE001 — without it every known code would read as new
        logger.error("Could not read the baseline: %r", exc)
        errors["baseline"] = repr(exc)
        found, expected = {}, set()

    unread = tuple(f"{name}: " for name in errors)
    gone = {e for e in expected - set(found) if not e.startswith(unread)}
    if gone:
        logger.warning("Code(s) no longer in the source (remove from %s in %s): %s",
                       BASELINE_KEY, args.baseline.name, ", ".join(sorted(gone)))

    added = collapse({cid: v for cid, v in found.items() if cid not in expected})
    if not added and not errors:
        logger.info("Data-code guard OK: %d unmapped code(s), all in the baseline.", len(found))
        _write_github_output(flagged=0)
        return 0

    names = sorted(added) + sorted(code_id(n, NOT_CHECKED) for n in errors)
    logger.warning("Data-code guard flagged: %s", " | ".join(names))
    if args.report:
        args.report.write_text(render(added, errors))
    lead = "New unmapped data code" if added else "Data-code guard could not run"
    _write_github_output(flagged=len(names), title=f"⚠️ {lead} — {' | '.join(names)}",
                         names="|".join(names))
    return 0


if __name__ == "__main__":
    sys.exit(main())
