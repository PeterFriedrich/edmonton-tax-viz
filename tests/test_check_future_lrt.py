"""Tests for scripts/check_future_lrt.py (the opened-future-station issue guard)."""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_future_lrt as cfl  # noqa: E402

_OPEN = pd.DataFrame({"station_id": ["1"], "station_name": ["Corona Station"],
                      "latitude": [53.54144], "longitude": [-113.49789]})


def _future(*rows):
    return pd.DataFrame(rows, columns=["station_name", "latitude", "longitude"])


def _run(tmp_path, monkeypatch, load):
    monkeypatch.setattr(cfl, "_load_live", load)
    gho = tmp_path / "gho"
    monkeypatch.setenv("GITHUB_OUTPUT", str(gho))
    report = tmp_path / "r.md"
    rc = cfl.main(["--report", str(report)])
    return rc, gho.read_text(), report


def test_opened_station_is_flagged_and_reported(tmp_path, monkeypatch):
    future = _future(("Corona", 53.54150, -113.49790), ("Glenora", 53.54624, -113.55127))
    rc, gho, report = _run(tmp_path, monkeypatch, lambda *_: (future, _OPEN))
    assert rc == 0  # never blocks the publish
    assert "flagged=1" in gho and "names=Corona" in gho
    title = next(line for line in gho.splitlines() if line.startswith("title="))
    assert "`" not in title  # the title reaches a shell in refresh.yml
    body = report.read_text()
    assert "| `Corona` | `Corona Station` |" in body
    assert "Glenora" not in body


def test_nothing_opened_is_quiet(tmp_path, monkeypatch):
    future = _future(("Glenora", 53.54624, -113.55127))
    rc, gho, report = _run(tmp_path, monkeypatch, lambda *_: (future, _OPEN))
    assert rc == 0
    assert gho == "flagged=0\n"
    assert not report.exists()


def test_a_crash_reports_could_not_run_and_never_the_all_clear(tmp_path, monkeypatch):
    def boom(*_):
        raise FileNotFoundError("data/raw/gtfs_stops.csv")
    rc, gho, report = _run(tmp_path, monkeypatch, boom)
    assert rc == 0
    assert "flagged=error" in gho and "flagged=0" not in gho
    assert f"title={cfl.ERROR_TITLE}" in gho
    assert "UNCHECKED" in report.read_text()
