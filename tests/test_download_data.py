"""Tests for scripts/download_data.py — the two-tier truncation guard.

Tier 1: Socrata truncates silently at $limit (returns exactly that many
features, no error), so check_not_truncated must fail loudly at
count == limit and pass below it.
Tier 2: the post-download count must equal the live server count(*) —
catches truncation by any limit that isn't ours. Mismatch fails hard;
an unavailable server count only warns (soft-fail).

Tests write small temp files and monkeypatch the network; no real HTTP.
"""

import json
import sys

import pytest

sys.path.insert(0, "scripts")
import download_data
from download_data import (
    SOURCES,
    check_not_truncated,
    csv_record_count,
    download_with_retry,
    feature_count,
    verify_download,
)


def _geojson(tmp_path, n_features):
    p = tmp_path / "data.geojson"
    fc = {
        "type": "FeatureCollection",
        "features": [
            {"type": "Feature", "properties": {"i": i}, "geometry": None}
            for i in range(n_features)
        ],
    }
    p.write_text(json.dumps(fc))
    return p


# --- local counting ---------------------------------------------------------


def test_feature_count(tmp_path):
    assert feature_count(_geojson(tmp_path, 7)) == 7


def test_feature_count_empty(tmp_path):
    assert feature_count(_geojson(tmp_path, 0)) == 0


def test_csv_record_count_excludes_header(tmp_path):
    p = tmp_path / "data.csv"
    p.write_text("a,b\n1,2\n3,4\n")
    assert csv_record_count(p) == 2


def test_csv_record_count_handles_quoted_newlines(tmp_path):
    p = tmp_path / "data.csv"
    p.write_text('a,b\n1,"two\nlines"\n3,4\n')
    assert csv_record_count(p) == 2  # naive line counting would say 3


def test_csv_record_count_header_only(tmp_path):
    p = tmp_path / "data.csv"
    p.write_text("a,b\n")
    assert csv_record_count(p) == 0


# --- tier 1: our $limit -----------------------------------------------------


def test_under_limit_passes():
    check_not_truncated("test", 42, limit=100)  # no raise


def test_at_limit_raises():
    with pytest.raises(RuntimeError, match="truncated"):
        check_not_truncated("test", 100, limit=100)


def test_error_names_the_source():
    with pytest.raises(RuntimeError, match="zoning"):
        check_not_truncated("zoning", 5, limit=5)


# --- tier 2: server count(*) cross-check ------------------------------------


def _src(tmp_path, n, limit=None, count_url="http://x/count"):
    src = {"dest": _geojson(tmp_path, n)}
    if limit is not None:
        src["limit"] = limit
    if count_url is not None:
        src["count_url"] = count_url
    return src


def test_verify_passes_when_counts_match(tmp_path, monkeypatch):
    monkeypatch.setattr(download_data, "server_count", lambda url: 10)
    verify_download("test", _src(tmp_path, 10, limit=100))  # no raise


def test_verify_fails_on_server_mismatch(tmp_path, monkeypatch):
    """Server has more rows than we got — truncation by a limit that isn't ours."""
    monkeypatch.setattr(download_data, "server_count", lambda url: 50000)
    with pytest.raises(RuntimeError, match="server reports 50000"):
        verify_download("test", _src(tmp_path, 10, limit=100))


def test_verify_soft_fails_when_server_count_unavailable(tmp_path, monkeypatch):
    monkeypatch.setattr(download_data, "server_count", lambda url: None)
    verify_download("test", _src(tmp_path, 10, limit=100))  # warn only, no raise


def test_verify_limit_check_runs_before_server_check(tmp_path, monkeypatch):
    """At our $limit it must fail even if the server count is unavailable."""
    monkeypatch.setattr(download_data, "server_count", lambda url: None)
    with pytest.raises(RuntimeError, match="truncated"):
        verify_download("test", _src(tmp_path, 100, limit=100))


def test_verify_csv_source_uses_record_count(tmp_path, monkeypatch):
    p = tmp_path / "data.csv"
    p.write_text("a,b\n1,2\n3,4\n")
    monkeypatch.setattr(download_data, "server_count", lambda url: 2)
    verify_download("assessment", {"dest": p, "count_url": "http://x"})  # no raise
    monkeypatch.setattr(download_data, "server_count", lambda url: 3)
    with pytest.raises(RuntimeError, match="server reports 3"):
        verify_download("assessment", {"dest": p, "count_url": "http://x"})


def test_verify_fails_on_empty_geojson_even_when_server_agrees(tmp_path, monkeypatch):
    """An empty upstream table: server count(*) is 0 too, so the match must not pass."""
    monkeypatch.setattr(download_data, "server_count", lambda url: 0)
    src = _src(tmp_path, 0, limit=100)
    src["url"] = "https://data.edmonton.ca/resource/rpjw-4jft.geojson?$limit=100"
    with pytest.raises(RuntimeError, match="rpjw-4jft is EMPTY"):
        verify_download("lrt_routes", src)


def test_verify_fails_on_header_only_csv(tmp_path, monkeypatch):
    """The 2026-10-05 shape: f2sy-bth7 served its header and no rows."""
    p = tmp_path / "data.csv"
    p.write_text("service_id,date,exception_type\n")
    monkeypatch.setattr(download_data, "server_count", lambda url: 0)
    src = {"dest": p, "url": SOURCES["gtfs_calendar_dates"]["url"], "count_url": "http://x"}
    with pytest.raises(RuntimeError, match="f2sy-bth7 is EMPTY"):
        verify_download("gtfs_calendar_dates", src)


def test_every_source_url_names_its_dataset():
    """The empty-table error names the dataset id parsed from the URL."""
    for name, src in SOURCES.items():
        assert download_data.re.search(
            r"/(?:resource|views)/[a-z0-9]{4}-[a-z0-9]{4}", src["url"]
        ), name


# --- retry wrapper ----------------------------------------------------------


def test_retry_succeeds_after_transient_failures(monkeypatch):
    """A slow-tail failure or two must not sink the download."""
    monkeypatch.setattr(download_data.time, "sleep", lambda s: None)
    calls = {"n": 0}

    def flaky(url, dest, timeout=300):
        calls["n"] += 1
        if calls["n"] < 3:
            raise ConnectionError("read timed out")
        return 123

    monkeypatch.setattr(download_data, "download", flaky)
    assert download_with_retry("u", "d", attempts=3) == 123
    assert calls["n"] == 3


def test_retry_reraises_after_exhausting_attempts(monkeypatch):
    monkeypatch.setattr(download_data.time, "sleep", lambda s: None)

    def always_fail(url, dest, timeout=300):
        raise ConnectionError("read timed out")

    monkeypatch.setattr(download_data, "download", always_fail)
    with pytest.raises(ConnectionError, match="read timed out"):
        download_with_retry("u", "d", attempts=3)


def test_retry_passes_timeout_through(monkeypatch):
    monkeypatch.setattr(download_data.time, "sleep", lambda s: None)
    seen = {}

    def capture(url, dest, timeout=300):
        seen["timeout"] = timeout
        return 0

    monkeypatch.setattr(download_data, "download", capture)
    download_with_retry("u", "d", timeout=900)
    assert seen["timeout"] == 900


# --- SOURCES config invariants ----------------------------------------------


def test_sources_limits_match_urls():
    """The declared 'limit' must equal the URL's $limit or the check is a lie."""
    for name, src in SOURCES.items():
        if "limit" in src:
            assert f"$limit={src['limit']}" in src["url"], name
        else:
            # No limit declared -> must be a full-export endpoint, not $limit'd.
            assert "$limit" not in src["url"], name


def test_all_sources_have_count_url():
    for name, src in SOURCES.items():
        assert "count_url" in src, name
        assert "$select=count(*)" in src["count_url"], name


# --- v3 export: numeric normalisation (T-124) --------------------------------
# The v3 export formats numbers for display ("$490,000", "27,903.936"). Every
# reader keys on the old plain numbers, and load_property_info coerces lot_size
# with errors="coerce", so an unstripped comma is a silent NaN, not a crash.

from download_data import normalize_numeric_columns, note_deprecation, write_deprecation_report

V3_PROPERTY_INFO = (
    '"Account Number","Street Name","lot_size","Total Gross Area","year_built"\n'
    '"2454403","JASPER AVENUE, NW","27,903.936","3000.954","1965"\n'
    '"10395407","1,000 STREET","1,751.988","0",""\n'
    '"10136180","X","812.5","","2001"\n'
)


def test_normalize_strips_currency_and_thousands(tmp_path):
    p = tmp_path / "a.csv"
    p.write_text(
        '"Account Number","Assessed Value","Street Name"\n'
        '"1","$490,000","MAIN, ST"\n'
        '"2","$1,234,567","$5,000 ROAD"\n',
        encoding="utf-8",
    )
    changed = normalize_numeric_columns(p, ["Account Number", "Assessed Value"])
    import csv as _csv
    rows = list(_csv.DictReader(p.open(newline="", encoding="utf-8")))
    assert [r["Assessed Value"] for r in rows] == ["490000", "1234567"]
    # Non-numeric columns are never touched, commas and dollars included.
    assert [r["Street Name"] for r in rows] == ["MAIN, ST", "$5,000 ROAD"]
    assert changed == {"Account Number": 0, "Assessed Value": 2}


def test_normalized_lot_size_reaches_the_loader_as_a_number(tmp_path):
    """End to end: the value a coercing loader would have nulled arrives intact."""
    from src.load_property_info import load_property_info

    p = tmp_path / "pi.csv"
    p.write_text(V3_PROPERTY_INFO, encoding="utf-8")
    normalize_numeric_columns(p, ["Account Number", "lot_size", "Total Gross Area", "year_built"])
    df = load_property_info(p).set_index("account_number")
    assert df.loc[2454403, "lot_size"] == pytest.approx(27903.936)
    assert df.loc[10395407, "lot_size"] == pytest.approx(1751.988)
    assert df.loc[10136180, "lot_size"] == pytest.approx(812.5)


@pytest.mark.parametrize(
    "bad", ["N/A", "(1,000)", "€500", "1.2.3", "nan", "inf", "1e5", "1,2", "27903,936", "1,0000"]
)
def test_normalize_fails_on_a_value_that_is_still_not_a_number(tmp_path, bad):
    p = tmp_path / "a.csv"
    p.write_text(f'"Assessed Value"\n"$5"\n"{bad}"\n', encoding="utf-8")
    with pytest.raises(RuntimeError, match="line 3: Assessed Value"):
        normalize_numeric_columns(p, ["Assessed Value"])


def test_normalize_fails_on_a_missing_column(tmp_path):
    p = tmp_path / "a.csv"
    p.write_text('"Assessed_Value"\n"5"\n', encoding="utf-8")
    with pytest.raises(RuntimeError, match="not in header"):
        normalize_numeric_columns(p, ["Assessed Value"])


def test_normalize_keeps_empty_values_and_row_count(tmp_path):
    p = tmp_path / "pi.csv"
    p.write_text(V3_PROPERTY_INFO, encoding="utf-8")
    normalize_numeric_columns(p, ["lot_size", "Total Gross Area", "year_built"])
    assert csv_record_count(p) == 3
    import csv as _csv
    rows = list(_csv.DictReader(p.open(newline="", encoding="utf-8")))
    assert rows[1]["year_built"] == "" and rows[2]["Total Gross Area"] == ""


def test_v3_sources_declare_the_formatted_columns():
    """Pins the two columns v3 is known to format (2026-12-03)."""
    for name, col in (("assessment", "Assessed Value"), ("property_info", "lot_size")):
        src = SOURCES[name]
        assert "/api/v3/views/" in src["url"], name
        assert col in src["numeric_columns"], name
    for name, src in SOURCES.items():
        if "/api/v3/" in src["url"]:
            assert src.get("numeric_columns"), f"{name}: v3 export with no numeric_columns"
        assert "rows.csv?accessType=DOWNLOAD" not in src["url"], f"{name}: retired export"


# --- Deprecation / Sunset headers (T-124) -------------------------------------


@pytest.fixture(autouse=True)
def _clear_deprecations():
    download_data.DEPRECATIONS.clear()
    yield
    download_data.DEPRECATIONS.clear()


class _Resp:
    def __init__(self, status, headers):
        import requests as _rq
        self.status_code = status
        self.headers = _rq.structures.CaseInsensitiveDict(headers)

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def raise_for_status(self):
        import requests as _rq
        if self.status_code >= 400:
            raise _rq.HTTPError(f"{self.status_code} Client Error")

    def iter_content(self, chunk_size=1):
        yield b"a,b\n1,2\n"


GONE = {
    "X-Error-Code": "feature_deprecated",
    "Deprecation": "@1791331200",
    "Sunset": "Tue, 22 Dec 2026 00:00:00 GMT",
}
OLD_URL = "https://data.edmonton.ca/api/views/q7d6-ambg/rows.csv?accessType=DOWNLOAD"


def test_download_records_deprecation_on_the_failing_response(tmp_path, monkeypatch):
    """The retired export announced its sunset only on the 410 (2026-12-03)."""
    monkeypatch.setattr(download_data.requests, "get", lambda *a, **k: _Resp(410, GONE))
    with pytest.raises(download_data.requests.HTTPError):
        download_data.download(OLD_URL, tmp_path / "x.csv")
    assert download_data.DEPRECATIONS[OLD_URL]["Sunset"].startswith("Tue, 22 Dec 2026")


def test_download_records_deprecation_on_a_working_response(tmp_path, monkeypatch):
    hdr = {"sunset": "Wed, 01 Jul 2027 00:00:00 GMT"}  # header names are case-insensitive
    monkeypatch.setattr(download_data.requests, "get", lambda *a, **k: _Resp(200, hdr))
    download_data.download("https://data.edmonton.ca/resource/abcd-1234.csv", tmp_path / "x.csv")
    assert list(download_data.DEPRECATIONS) == ["https://data.edmonton.ca/resource/abcd-1234.csv"]


def test_server_count_records_deprecation(monkeypatch):
    r = _Resp(200, {"Deprecation": "@1791331200"})
    r.json = lambda: [{"count": "7"}]
    monkeypatch.setattr(download_data.requests, "get", lambda *a, **k: r)
    assert download_data.server_count("http://x/resource/abcd-1234.json") == 7
    assert "http://x/resource/abcd-1234.json" in download_data.DEPRECATIONS


def test_report_collapses_headers_the_server_sent_twice(tmp_path):
    """The real 410 (2026-12-03) carried every header twice; requests joins them."""
    link = '<https://support.socrata.com/hc/en-us/articles/43491231777047>; rel="deprecation"'
    note_deprecation(OLD_URL, {
        "Deprecation": "@1791331200, @1791331200",
        "Sunset": "Tue, 22 Dec 2026 00:00:00 GMT, Tue, 22 Dec 2026 00:00:00 GMT",
        "Link": f"{link}, {link}",
    })
    report = tmp_path / "dep.md"
    write_deprecation_report(report)
    row = [l for l in report.read_text().splitlines() if OLD_URL in l][0]
    assert "| 2026-10-07 | Tue, 22 Dec 2026 00:00:00 GMT |" in row
    assert row.count("43491231777047") == 1


def test_plain_response_records_nothing():
    note_deprecation("http://x", {"Content-Type": "text/csv", "X-Error-Code": "other"})
    assert download_data.DEPRECATIONS == {}


def test_report_writes_issue_outputs(tmp_path, monkeypatch):
    out = tmp_path / "gh_out"
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    note_deprecation(OLD_URL, GONE)
    report = tmp_path / "dep.md"
    write_deprecation_report(report)
    lines = out.read_text().splitlines()
    assert "flagged=1" in lines
    assert "title=⚠️ Socrata deprecation notice — legacy views" in lines
    assert "names=legacy views" in lines
    body = report.read_text()
    assert OLD_URL in body and "2026-10-07" in body and "feature_deprecated" in body


def test_report_says_flagged_zero_and_writes_no_body_when_clean(tmp_path, monkeypatch):
    out = tmp_path / "gh_out"
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    report = tmp_path / "dep.md"
    write_deprecation_report(report)
    assert out.read_text().splitlines() == ["flagged=0"]
    assert not report.exists()


def test_main_writes_the_report_before_failing(tmp_path, monkeypatch):
    """A retired endpoint fails the download; the issue must still be filed."""
    out = tmp_path / "gh_out"
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))

    def gone(url, dest, timeout=300):
        note_deprecation(url, GONE)
        raise download_data.requests.HTTPError("410 Client Error")

    monkeypatch.setattr(download_data, "download_with_retry", gone)
    report = tmp_path / "dep.md"
    with pytest.raises(SystemExit, match="assessment"):
        download_data.main(["--only", "assessment", "--report", str(report)])
    assert "flagged=1" in out.read_text().splitlines()
    assert report.exists()


def test_main_normalises_a_v3_source_before_verifying(tmp_path, monkeypatch):
    """The wiring: main must run the strip on a source that declares numeric_columns."""
    dest = tmp_path / "pi.csv"

    def fake_download(url, d, timeout=300):
        d.write_text(V3_PROPERTY_INFO, encoding="utf-8")
        return 1

    monkeypatch.setattr(download_data, "download_with_retry", fake_download)
    monkeypatch.setattr(download_data, "server_count", lambda url, timeout=30: 3)
    # The fixture carries four of the declared columns; the missing-column
    # failure is test_normalize_fails_on_a_missing_column's subject, not this one's.
    monkeypatch.setitem(SOURCES, "property_info", {
        **SOURCES["property_info"], "dest": dest,
        "numeric_columns": ["Account Number", "lot_size", "Total Gross Area", "year_built"],
    })
    download_data.main(["--only", "property_info"])
    text = dest.read_text(encoding="utf-8")
    assert "27903.936" in text and "27,903.936" not in text


def test_a_file_that_fails_the_strip_never_replaces_the_good_one(tmp_path, monkeypatch):
    """The loaders coerce unparseable values to NaN, so a formatted file left at
    dest would be read as data by the next local main.py."""
    dest = tmp_path / "pi.csv"
    dest.write_text("GOOD\n", encoding="utf-8")

    def fake_download(url, d, timeout=300):
        d.write_text(V3_PROPERTY_INFO.replace("812.5", "1.2K"), encoding="utf-8")
        return 1

    monkeypatch.setattr(download_data, "download_with_retry", fake_download)
    monkeypatch.setitem(SOURCES, "property_info", {
        **SOURCES["property_info"], "dest": dest,
        "numeric_columns": ["Account Number", "lot_size", "Total Gross Area", "year_built"],
    })
    with pytest.raises(SystemExit, match="property_info"):
        download_data.main(["--only", "property_info"])
    assert dest.read_text(encoding="utf-8") == "GOOD\n"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["pi.csv"]


def test_normalize_leaves_an_empty_file_for_the_empty_table_check(tmp_path):
    p = tmp_path / "a.csv"
    p.write_bytes(b"")
    assert normalize_numeric_columns(p, ["Assessed Value"]) == {"Assessed Value": 0}
    assert sorted(x.name for x in tmp_path.iterdir()) == ["a.csv"]


def test_normalize_names_a_ragged_row(tmp_path):
    p = tmp_path / "a.csv"
    p.write_text('"Assessed Value","Ward"\n"$5","X"\n"$6"\n', encoding="utf-8")
    with pytest.raises(RuntimeError, match="a.csv line 3: 1 fields, header has 2"):
        normalize_numeric_columns(p, ["Assessed Value"])
    assert not (tmp_path / "a.csv.part").exists()
