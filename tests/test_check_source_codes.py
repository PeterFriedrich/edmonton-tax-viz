"""Tests for scripts/check_source_codes.py (the unmapped data-code issue guard)."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_source_codes as csc  # noqa: E402

NEW = "ZZNEW"


def _write_raw(raw, new=None):
    """One known code per list, plus ``NEW`` in the list named ``new``."""
    raw.mkdir(exist_ok=True)

    def codes(name, known):
        return [known, NEW] if name == new else [known]

    def csv(fname, **cols):
        n = max(len(v) for v in cols.values())
        pd.DataFrame({k: (v * n)[:n] if len(v) == 1 else v for k, v in cols.items()}).to_csv(
            raw / fname, index=False)

    csv("Property_Info__Current_Calendar_Year_.csv", zoning=codes("runoff zone", "RS h10"))
    csv("building_permits.csv", year=[2024],
        work_type=codes("permit work type", "(01) New"),
        building_type=codes("permit building type", "Single Detached House (110)"))
    csv("fire_response.csv", dispatch_datetime=["2024-05-01T10:00:00.000"], event_type_group=["MD"],
        event_description=codes("fire event group", "MEDICAL"))
    csv("gtfs_routes.csv", route_id=["1"], route_type_descr=codes("transit route type", "Bus"))
    csv("schools_public.csv", sch_type=codes("public school type", "EL"))
    csv("schools_catholic.csv", grade_level=codes("Catholic school level", "Elementary"))
    from load_bike import CLASSIFICATION_GROUP
    (raw / "bike_routes.geojson").write_text(json.dumps({"features": [
        {"properties": {"classification": c, "route_coming_soon": False}}
        for c in codes("bike class", next(iter(CLASSIFICATION_GROUP)))]}))


def _run(tmp_path, monkeypatch, baseline=()):
    path = tmp_path / "expected.json"
    path.write_text(json.dumps({csc.BASELINE_KEY: {c: "reason" for c in baseline}}))
    gho = tmp_path / "gho"
    gho.write_text("")
    monkeypatch.setenv("GITHUB_OUTPUT", str(gho))
    report = tmp_path / "r.md"
    rc = csc.main(["--raw-dir", str(tmp_path / "raw"), "--baseline", str(path), "--report", str(report)])
    out = dict(ln.split("=", 1) for ln in gho.read_text().splitlines())
    return rc, out, report.read_text() if report.exists() else ""


def test_known_codes_are_quiet(tmp_path, monkeypatch):
    _write_raw(tmp_path / "raw")
    assert _run(tmp_path, monkeypatch) == (0, {"flagged": "0"}, "")


@pytest.mark.parametrize("name", list(csc.CODE_LISTS))
def test_a_new_code_in_any_list_is_flagged(tmp_path, monkeypatch, name):
    _write_raw(tmp_path / "raw", new=name)
    rc, out, body = _run(tmp_path, monkeypatch)
    assert rc == 0  # never blocks the publish
    assert out["flagged"] == "1"
    assert out["names"] == f"{name}: {NEW}"
    assert f"| `{name}: {NEW}` | 1 |" in body


def test_a_handled_old_bylaw_zone_is_quiet(tmp_path, monkeypatch):
    _write_raw(tmp_path / "raw")
    pd.DataFrame({"zoning": ["RS", "RA7a", "US"]}).to_csv(
        tmp_path / "raw" / "Property_Info__Current_Calendar_Year_.csv", index=False)
    assert _run(tmp_path, monkeypatch) == (0, {"flagged": "0"}, "")


def test_a_baselined_code_is_quiet_and_one_that_left_only_warns(tmp_path, monkeypatch, caplog):
    _write_raw(tmp_path / "raw", new="runoff zone")
    _, out, _ = _run(tmp_path, monkeypatch, {f"runoff zone: {NEW}", "runoff zone: GONE"})
    assert out == {"flagged": "0"}
    assert "runoff zone: GONE" in caplog.text


def test_one_unreadable_list_is_reported_and_the_rest_still_checked(tmp_path, monkeypatch):
    _write_raw(tmp_path / "raw", new="bike class")
    (tmp_path / "raw" / "gtfs_routes.csv").unlink()
    rc, out, body = _run(tmp_path, monkeypatch)
    assert rc == 0
    assert out["names"].split("|") == [f"bike class: {NEW}", "transit route type: could not check"]
    assert "FileNotFoundError" in body


def test_an_empty_read_is_never_the_all_clear(tmp_path, monkeypatch):
    _write_raw(tmp_path / "raw")
    pd.DataFrame({"year": [1990], "work_type": ["x"], "building_type": ["y"]}).to_csv(
        tmp_path / "raw" / "building_permits.csv", index=False)
    _, out, _ = _run(tmp_path, monkeypatch)
    assert out["flagged"] == "2"
    assert out["title"].startswith("⚠️ Data-code guard could not run")


def test_a_missing_baseline_is_an_error_not_a_flood(tmp_path, monkeypatch):
    _write_raw(tmp_path / "raw", new="runoff zone")
    monkeypatch.setattr(csc, "BASELINE_KEY", "absent")
    path = tmp_path / "e.json"
    path.write_text("{}")
    gho = tmp_path / "gho"
    monkeypatch.setenv("GITHUB_OUTPUT", str(gho))
    assert csc.main(["--raw-dir", str(tmp_path / "raw"), "--baseline", str(path)]) == 0
    assert "names=baseline: could not check" in gho.read_text()


def test_an_id_cannot_break_the_output_the_table_or_the_dedup():
    assert csc.code_id("fire event group", "A|B\n`C`") == "fire event group: A/B 'C'"


def test_a_format_change_files_one_short_issue_with_a_stable_id(tmp_path, monkeypatch):
    # GitHub refuses a body over 65,536 characters, and the filing step hides that.
    _write_raw(tmp_path / "raw")
    fire = tmp_path / "raw" / "fire_response.csv"
    pd.DataFrame({"dispatch_datetime": "2024-05-01T10:00:00.000", "event_type_group": "MD",
                  "event_description": [f"free text {i} " + "x" * 200 for i in range(600)]}
                 ).to_csv(fire, index=False)
    _, out, body = _run(tmp_path, monkeypatch)
    assert out["names"] == "fire event group: many codes at once"
    assert "| `fire event group: many codes at once` | 600 |" in body


def test_the_largest_possible_body_fits_a_github_issue():
    added = {csc.code_id(n, f"{i:03d}" + "x" * 500): (n, 10**6)
             for n in csc.CODE_LISTS for i in range(csc.MANY)}
    assert csc.collapse(added) == added  # at the limit, nothing collapses yet
    body = csc.render(added, {n: "e" * 5000 for n in csc.CODE_LISTS})
    assert len(body) < 65_536


@pytest.mark.parametrize("name, deciding", [
    ("permit work type", ["NEW_WORK_TYPES"]),
    ("permit building type", ["RESIDENTIAL_BUILDING_TYPES", "INDUSTRIAL_BUILDING_TYPES"]),
    ("fire event group", ["NOISE_GROUPS"]),
])
def test_the_issue_names_the_set_that_decides_the_count(name, deciding):
    # KNOWN_* alone silences the guard without counting the rows.
    for s in deciding:
        assert f"`{s}`" in csc.CODE_LISTS[name].where


def test_committed_baseline_names_real_lists_with_reasons():
    entries = json.loads(csc.DEFAULT_BASELINE.read_text())[csc.BASELINE_KEY]
    assert isinstance(entries, dict)  # may be empty: nothing is left unmapped
    for cid, reason in entries.items():
        assert cid.split(": ")[0] in csc.CODE_LISTS
        assert len(reason) > 20


# --- the filing step in refresh.yml, run for real against a stub gh -----------

def _filing_step():
    steps = [s for job in yaml.safe_load((ROOT / ".github/workflows/refresh.yml").read_text())["jobs"].values()
             for s in job["steps"]]
    check = next(s for s in steps if "check_source_codes.py" in s.get("run", ""))
    file_ = next(s for s in steps if f"steps.{check['id']}.outputs.names" in str(s.get("env", "")))
    return file_["run"]


@pytest.mark.parametrize("open_body, files", [
    ("", True),
    ("| `bike class: AB` | 3 |", False),
    ("| `bike class: ABC` | 3 |", True),  # a longer code must not hide a shorter one
])
def test_the_refresh_files_once_per_code(tmp_path, open_body, files):
    stub = tmp_path / "gh"
    stub.write_text('#!/bin/sh\n[ "$1 $2" = "issue list" ] && cat "$BODY"\n'
                    '[ "$1 $2" = "issue create" ] && echo created >> "$LOG"\nexit 0\n')
    stub.chmod(0o755)
    (tmp_path / "body").write_text(open_body)
    log = tmp_path / "log"
    subprocess.run(["bash", "-eo", "pipefail", "-c", _filing_step()], check=True, cwd=tmp_path, env={
        **os.environ, "PATH": f"{tmp_path}:{os.environ['PATH']}", "BODY": str(tmp_path / "body"),
        "LOG": str(log), "TITLE": "t", "NAMES": "bike class: AB"})
    assert log.exists() is files
