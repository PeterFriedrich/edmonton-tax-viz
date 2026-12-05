import json
import logging
import sys

import geopandas as gpd
import pandas as pd
import pytest
from shapely.geometry import Polygon

sys.path.insert(0, "src")
from load_transit import (
    derive_lrt_stations,
    export_lrt_stations_web,
    export_transit_lines_web,
    export_transit_stations_web,
    load_future_lrt_stations,
    load_transit,
)


# Two square hoods in lon/lat space; the loader projects both sides to
# EPSG:3400, so containment set up here in EPSG:4326 is preserved.
def _square(lon0, lat0, size=0.02):
    return Polygon([
        (lon0, lat0), (lon0 + size, lat0),
        (lon0 + size, lat0 + size), (lon0, lat0 + size),
    ])


BOUNDARIES = gpd.GeoDataFrame(
    {
        "neighbourhood_name": ["ALPHA", "BRAVO"],
        "geometry": [_square(-113.52, 53.50), _square(-113.48, 53.50)],
    },
    crs="EPSG:4326",
)

# Stops: s1/s2 inside ALPHA, s3 inside BRAVO, s4 far outside every hood
# (regional), st1 a location_type-1 station.
DEFAULT_STOPS = [
    {"stop_id": "s1", "stop_lat": 53.505, "stop_lon": -113.515, "location_type": 0, "stop_name": "First"},
    {"stop_id": "s2", "stop_lat": 53.506, "stop_lon": -113.514, "location_type": 0, "stop_name": "Second"},
    {"stop_id": "s3", "stop_lat": 53.505, "stop_lon": -113.475, "location_type": 0, "stop_name": "Third"},
    {"stop_id": "s4", "stop_lat": 53.900, "stop_lon": -113.900, "location_type": 0, "stop_name": "Regional"},
    {"stop_id": "st1", "stop_lat": 53.507, "stop_lon": -113.513, "location_type": 1, "stop_name": "Central Station"},
]

DEFAULT_ROUTES = [
    {"route_id": "rb", "route_short_name": "1", "route_type_descr": "Bus"},
    {"route_id": "rl", "route_short_name": "Capital", "route_type_descr": "Tram, Streetcar, Light rail"},
]

# Service "wk" is active both weekday dates (weight 1); "sat" only Saturday
# (weight 0). 2026-01-05 Mon, 2026-01-06 Tue, 2026-01-10 Sat.
DEFAULT_CALENDAR = [
    {"service_id": "wk", "date": "2026-01-05", "exception_type": 1},
    {"service_id": "wk", "date": "2026-01-06", "exception_type": 1},
    {"service_id": "wk", "date": "2026-01-10", "exception_type": 1},
    {"service_id": "sat", "date": "2026-01-10", "exception_type": 1},
]

DEFAULT_TRIPS = [
    {"trip_id": "t1", "route_id": "rb", "service_id": "wk"},
    {"trip_id": "t2", "route_id": "rl", "service_id": "wk"},
    {"trip_id": "t3", "route_id": "rb", "service_id": "sat"},
]

# t1 (bus, weekday) serves s1 + s2; t2 (LRT, weekday) serves s3;
# t3 (bus, Saturday-only) serves s1 — must contribute nothing.
DEFAULT_STOP_TIMES = [
    {"trip_id": "t1", "stop_id": "s1"},
    {"trip_id": "t1", "stop_id": "s2"},
    {"trip_id": "t2", "stop_id": "s3"},
    {"trip_id": "t3", "stop_id": "s1"},
]


def _write(tmp_path, name, rows):
    path = tmp_path / name
    pd.DataFrame(rows).to_csv(path, index=False)
    return path


def _run(
    tmp_path,
    stops=None,
    routes=None,
    trips=None,
    stop_times=None,
    calendar=None,
    boundaries=None,
):
    return load_transit(
        _write(tmp_path, "stops.csv", stops or DEFAULT_STOPS),
        _write(tmp_path, "routes.csv", routes or DEFAULT_ROUTES),
        _write(tmp_path, "trips.csv", trips or DEFAULT_TRIPS),
        _write(tmp_path, "stop_times.csv", stop_times or DEFAULT_STOP_TIMES),
        _write(tmp_path, "calendar.csv", calendar or DEFAULT_CALENDAR),
        BOUNDARIES if boundaries is None else boundaries,
    )


# --- load_transit ------------------------------------------------------------


def test_per_hood_mode_totals(tmp_path):
    out = _run(tmp_path).set_index("neighbourhood_name")
    # ALPHA: t1 at s1 + s2, weight 1 -> 2 bus events; BRAVO: t2 at s3 -> 1 LRT.
    assert out.loc["ALPHA", "transit_dep_bus"] == pytest.approx(2.0)
    assert out.loc["ALPHA", "transit_dep_lrt"] == pytest.approx(0.0)
    assert out.loc["ALPHA", "transit_dep_total"] == pytest.approx(2.0)
    assert out.loc["BRAVO", "transit_dep_lrt"] == pytest.approx(1.0)
    assert out.loc["BRAVO", "transit_dep_total"] == pytest.approx(1.0)


def test_weekend_only_service_weighs_zero(tmp_path):
    # t3 (Saturday-only) serves s1; removing it must not change ALPHA.
    with_t3 = _run(tmp_path).set_index("neighbourhood_name")
    without = _run(
        tmp_path, stop_times=[r for r in DEFAULT_STOP_TIMES if r["trip_id"] != "t3"],
    ).set_index("neighbourhood_name")
    assert with_t3.loc["ALPHA", "transit_dep_total"] == pytest.approx(
        without.loc["ALPHA", "transit_dep_total"]
    )


def test_partial_weekday_service_weighted(tmp_path):
    # A service active on 1 of the 2 weekday dates contributes 0.5 per event.
    calendar = DEFAULT_CALENDAR + [
        {"service_id": "half", "date": "2026-01-05", "exception_type": 1},
    ]
    trips = DEFAULT_TRIPS + [{"trip_id": "t4", "route_id": "rb", "service_id": "half"}]
    stop_times = DEFAULT_STOP_TIMES + [{"trip_id": "t4", "stop_id": "s1"}]
    out = _run(
        tmp_path, calendar=calendar, trips=trips, stop_times=stop_times,
    ).set_index("neighbourhood_name")
    assert out.loc["ALPHA", "transit_dep_bus"] == pytest.approx(2.5)


def test_stop_outside_every_hood_is_unassigned(tmp_path, caplog):
    # t1 also serves the regional stop s4 — reported, not assigned anywhere.
    stop_times = DEFAULT_STOP_TIMES + [{"trip_id": "t1", "stop_id": "s4"}]
    with caplog.at_level("INFO"):
        out = _run(tmp_path, stop_times=stop_times).set_index("neighbourhood_name")
    assert out["transit_dep_total"].sum() == pytest.approx(3.0)
    assert "unassigned" in caplog.text


def test_unknown_stop_id_is_unassigned_not_crash(tmp_path, caplog):
    stop_times = DEFAULT_STOP_TIMES + [{"trip_id": "t1", "stop_id": "s9"}]
    with caplog.at_level("INFO"):
        out = _run(tmp_path, stop_times=stop_times).set_index("neighbourhood_name")
    assert out["transit_dep_total"].sum() == pytest.approx(3.0)
    assert "unassigned" in caplog.text


def test_orphan_stop_times_excluded_and_warned(tmp_path, caplog):
    # A stop_times row referencing a trip_id absent from trips.
    stop_times = DEFAULT_STOP_TIMES + [{"trip_id": "t9", "stop_id": "s1"}]
    with caplog.at_level("WARNING"):
        out = _run(tmp_path, stop_times=stop_times).set_index("neighbourhood_name")
    assert out.loc["ALPHA", "transit_dep_bus"] == pytest.approx(2.0)
    assert "trip_ids missing from trips" in caplog.text


def test_unknown_route_type_kept_as_other(tmp_path, caplog):
    routes = DEFAULT_ROUTES + [{"route_id": "rg", "route_type_descr": "Gondola"}]
    trips = DEFAULT_TRIPS + [{"trip_id": "t5", "route_id": "rg", "service_id": "wk"}]
    stop_times = DEFAULT_STOP_TIMES + [{"trip_id": "t5", "stop_id": "s1"}]
    with caplog.at_level("WARNING"):
        out = _run(
            tmp_path, routes=routes, trips=trips, stop_times=stop_times,
        ).set_index("neighbourhood_name")
    # In the total, NOT in bus or lrt.
    assert out.loc["ALPHA", "transit_dep_total"] == pytest.approx(3.0)
    assert out.loc["ALPHA", "transit_dep_bus"] == pytest.approx(2.0)
    assert "GONDOLA" in caplog.text


def test_calendar_type2_removal_subtracts(tmp_path):
    # Remove wk's Tuesday -> weight drops to 1/2 (1 of 2 weekday dates...
    # Tuesday itself stays a weekday date via another service).
    calendar = DEFAULT_CALENDAR + [
        {"service_id": "wk", "date": "2026-01-06", "exception_type": 2},
        {"service_id": "other", "date": "2026-01-06", "exception_type": 1},
    ]
    out = _run(tmp_path, calendar=calendar).set_index("neighbourhood_name")
    assert out.loc["ALPHA", "transit_dep_bus"] == pytest.approx(1.0)


def test_no_weekday_dates_hard_errors(tmp_path):
    calendar = [{"service_id": "sat", "date": "2026-01-10", "exception_type": 1}]
    with pytest.raises(ValueError, match="WEEKDAY"):
        _run(tmp_path, calendar=calendar)


def test_empty_calendar_hard_errors(tmp_path):
    calendar = [{"service_id": "wk", "date": "not-a-date", "exception_type": 1}]
    with pytest.raises(ValueError):
        _run(tmp_path, calendar=calendar)


def test_missing_column_hard_errors(tmp_path):
    stops = [{"stop_id": "s1", "stop_lat": 53.505}]  # no stop_lon
    with pytest.raises(ValueError, match="stop_lon"):
        _run(tmp_path, stops=stops)


def test_null_stop_coordinates_reported(tmp_path, caplog):
    stops = DEFAULT_STOPS + [
        {"stop_id": "s5", "stop_lat": None, "stop_lon": None, "location_type": 0, "stop_name": "NoCoord"},
    ]
    stop_times = DEFAULT_STOP_TIMES + [{"trip_id": "t1", "stop_id": "s5"}]
    with caplog.at_level("WARNING"):
        out = _run(tmp_path, stops=stops, stop_times=stop_times)
    assert out["transit_dep_total"].sum() == pytest.approx(3.0)
    assert "null coordinates" in caplog.text


# --- export_transit_stations_web ----------------------------------------------


def test_station_export_writes_type1_only(tmp_path):
    stops_csv = _write(tmp_path, "stops.csv", DEFAULT_STOPS)
    out_path = tmp_path / "web" / "transit_stations.json"
    n = export_transit_stations_web(stops_csv, out_path)
    assert n == 1
    data = json.loads(out_path.read_text(encoding="utf-8"))
    assert data == {"stations": [[-113.513, 53.507, "Central Station"]]}


def test_station_export_drops_null_coords(tmp_path, caplog):
    stops = DEFAULT_STOPS + [
        {"stop_id": "st2", "stop_lat": None, "stop_lon": None, "location_type": 1, "stop_name": "Ghost"},
    ]
    stops_csv = _write(tmp_path, "stops.csv", stops)
    with caplog.at_level("WARNING"):
        n = export_transit_stations_web(stops_csv, tmp_path / "out.json")
    assert n == 1
    assert "null coordinates" in caplog.text


def test_station_export_errors_when_no_stations(tmp_path):
    stops = [r for r in DEFAULT_STOPS if r["location_type"] != 1]
    stops_csv = _write(tmp_path, "stops.csv", stops)
    with pytest.raises(ValueError, match="location_type"):
        export_transit_stations_web(stops_csv, tmp_path / "out.json")


# --- export_transit_lines_web -------------------------------------------------


def _route_feature(route_id, name, coords):
    return {
        "type": "Feature",
        "properties": {"lrt_route_id": route_id, "lrt_route_name": name},
        "geometry": {"type": "MultiLineString", "coordinates": coords},
    }


def _write_routes(tmp_path, features):
    path = tmp_path / "lrt_routes.geojson"
    path.write_text(json.dumps({"type": "FeatureCollection", "features": features}))
    return path


def test_lines_export_flattens_multiline_and_rounds(tmp_path):
    feats = [
        _route_feature("021R", "Capital Line",
                       [[[-113.512345678, 53.501234], [-113.51, 53.50]],
                        [[-113.50, 53.49], [-113.49, 53.48]]]),
    ]
    out_path = tmp_path / "web" / "lrt_lines.json"
    n = export_transit_lines_web(_write_routes(tmp_path, feats), out_path)
    assert n == 2  # one path per MultiLineString segment
    data = json.loads(out_path.read_text(encoding="utf-8"))
    assert data["lines"][0][0] == [-113.51235, 53.50123]  # rounded to 5 dp


def test_lines_export_drops_heritage_streetcar(tmp_path):
    feats = [
        _route_feature("021R", "Capital Line", [[[-113.5, 53.5], [-113.4, 53.4]]]),
        _route_feature("HER", None, [[[-113.54, 53.53], [-113.53, 53.52]]]),
    ]
    n = export_transit_lines_web(_write_routes(tmp_path, feats), tmp_path / "out.json")
    assert n == 1  # HER excluded


def test_lines_export_skips_degenerate_single_point_paths(tmp_path):
    feats = [
        _route_feature("021R", "Capital Line",
                       [[[-113.5, 53.5]], [[-113.5, 53.5], [-113.4, 53.4]]]),
    ]
    n = export_transit_lines_web(_write_routes(tmp_path, feats), tmp_path / "out.json")
    assert n == 1  # the 1-point segment is dropped


def test_lines_export_errors_when_all_excluded(tmp_path):
    feats = [_route_feature("HER", None, [[[-113.54, 53.53], [-113.53, 53.52]]])]
    with pytest.raises(ValueError, match="drawable"):
        export_transit_lines_web(_write_routes(tmp_path, feats), tmp_path / "out.json")


def test_lines_export_errors_on_empty_file(tmp_path):
    with pytest.raises(ValueError, match="no features"):
        export_transit_lines_web(_write_routes(tmp_path, []), tmp_path / "out.json")


# --- derive_lrt_stations: the amenity-distance station set -------------------
#
# One real passenger station (P1, with a street entrance), one garage platform
# (G1, no entrance) and one bus-only station (B1) that LRT never serves. The
# membership rule is structural, so the fixture models the STRUCTURE: platform
# children under a parent, entrances only where a passenger can get in.
STATION_STOPS = [
    {"stop_id": "P1", "stop_name": "Real Station", "stop_lat": 53.540, "stop_lon": -113.490,
     "location_type": 1, "parent_station": None},
    {"stop_id": "P1a", "stop_name": "Real Station Platform", "stop_lat": 53.540, "stop_lon": -113.490,
     "location_type": 0, "parent_station": "P1"},
    {"stop_id": "P1e", "stop_name": "Real Station East Entrance", "stop_lat": 53.5401, "stop_lon": -113.4901,
     "location_type": 2, "parent_station": "P1"},
    {"stop_id": "G1", "stop_name": "Somewhere Garage Platform", "stop_lat": 53.560, "stop_lon": -113.470,
     "location_type": 1, "parent_station": None},
    {"stop_id": "G1a", "stop_name": "Garage Platform", "stop_lat": 53.560, "stop_lon": -113.470,
     "location_type": 0, "parent_station": "G1"},
    {"stop_id": "B1", "stop_name": "Bus Transit Centre", "stop_lat": 53.520, "stop_lon": -113.450,
     "location_type": 1, "parent_station": None},
    {"stop_id": "B1a", "stop_name": "Bus Bay", "stop_lat": 53.520, "stop_lon": -113.450,
     "location_type": 0, "parent_station": "B1"},
    {"stop_id": "B1e", "stop_name": "Bus Centre Entrance", "stop_lat": 53.5201, "stop_lon": -113.4501,
     "location_type": 2, "parent_station": "B1"},
]

STATION_STOP_TIMES = [
    {"trip_id": "t2", "stop_id": "P1a"},   # LRT trip
    {"trip_id": "t2", "stop_id": "G1a"},   # LRT trip passes the garage platform
    {"trip_id": "t1", "stop_id": "B1a"},   # bus trip only
]


def _stations(tmp_path, stops=None, stop_times=None, routes=None, trips=None):
    return derive_lrt_stations(
        _write(tmp_path, "st_stops.csv", stops or STATION_STOPS),
        _write(tmp_path, "st_routes.csv", routes or DEFAULT_ROUTES),
        _write(tmp_path, "st_trips.csv", trips or DEFAULT_TRIPS),
        _write(tmp_path, "st_stop_times.csv", stop_times or STATION_STOP_TIMES),
    )


def test_lrt_stations_keep_only_parents_with_a_street_entrance(tmp_path):
    """The T8 membership pass: a garage platform is named like a station and is not one."""
    out = _stations(tmp_path)
    assert list(out["station_name"]) == ["Real Station"]


def test_bus_only_station_is_not_an_lrt_station(tmp_path):
    """location_type == 1 alone is the WRONG set — it mixes in bus transit centres."""
    assert "Bus Transit Centre" not in set(_stations(tmp_path)["station_name"])


def test_dropped_stations_are_named_in_the_log(tmp_path, caplog):
    """A feed change must surface, not silently resize the amenity set."""
    with caplog.at_level(logging.INFO):
        _stations(tmp_path)
    assert "Somewhere Garage Platform" in caplog.text


def test_a_garage_that_gains_an_entrance_is_kept(tmp_path):
    """The rule is structural, so it follows the feed rather than a frozen name list."""
    stops = STATION_STOPS + [
        {"stop_id": "G1e", "stop_name": "Garage Entrance", "stop_lat": 53.5601,
         "stop_lon": -113.4701, "location_type": 2, "parent_station": "G1"},
    ]
    assert set(_stations(tmp_path, stops=stops)["station_name"]) == {
        "Real Station", "Somewhere Garage Platform",
    }


def test_no_station_has_an_entrance_raises(tmp_path):
    """Silently emitting zero stations would make every distance null."""
    stops = [s for s in STATION_STOPS if s["location_type"] != 2]
    with pytest.raises(ValueError, match="membership rule"):
        _stations(tmp_path, stops=stops)


def test_no_light_rail_route_raises(tmp_path):
    routes = [{"route_id": "rb", "route_type_descr": "Bus"}]
    with pytest.raises(ValueError, match="no light-rail routes"):
        _stations(tmp_path, routes=routes)


# --- load_future_lrt_stations: the hand-kept under-construction set ----------

_OPEN = pd.DataFrame({"station_id": ["1"], "station_name": ["Corona Station"],
                      "latitude": [53.54144], "longitude": [-113.49789]})


def _future_csv(tmp_path, rows):
    p = tmp_path / "future.csv"
    pd.DataFrame(rows, columns=["station_name", "line", "status", "latitude", "longitude",
                                "placed_by", "source_url"]).to_csv(p, index=False)
    return p


def test_future_stations_take_the_open_station_shape(tmp_path):
    p = _future_csv(tmp_path, [["Glenora", "Valley Line West", "under construction",
                                53.54624, -113.55127, "track at 133 St", "https://x"]])
    out = load_future_lrt_stations(p, _OPEN)
    assert list(out.columns) == ["station_id", "station_name", "latitude", "longitude", "lines"]
    assert out.loc[0, "station_id"] == "future:Glenora"
    assert out.loc[0, "lines"] == "V"  # "Valley Line West" codes by its first word


def test_future_station_on_an_unknown_line_is_refused(tmp_path):
    p = _future_csv(tmp_path, [["Somewhere", "Energy Line", "under construction",
                                53.5, -113.5, "x", "https://x"]])
    with pytest.raises(ValueError, match="LRT_LINE_CODES"):
        load_future_lrt_stations(p, _OPEN)


def test_future_station_status_outside_the_cut_is_refused(tmp_path):
    # Owner's cut 2026-12-01: under construction only. A funded-not-started row
    # must not slip in by a status typo.
    p = _future_csv(tmp_path, [["Castle Downs", "Metro Line", "funded",
                                53.6, -113.5, "x", "https://x"]])
    with pytest.raises(ValueError, match="status"):
        load_future_lrt_stations(p, _OPEN)


def test_future_station_without_a_source_is_refused(tmp_path):
    p = _future_csv(tmp_path, [["Glenora", "Valley Line West", "under construction",
                                53.54624, -113.55127, "x", None]])
    with pytest.raises(ValueError, match="source_url"):
        load_future_lrt_stations(p, _OPEN)


def test_future_station_that_has_opened_is_named(tmp_path, caplog):
    near = _future_csv(tmp_path, [["Corona", "Capital Line", "under construction",
                                   53.54150, -113.49790, "x", "https://x"]])
    with caplog.at_level(logging.WARNING, logger="load_transit"):
        load_future_lrt_stations(near, _OPEN)
    assert "has opened" in caplog.text and "Corona Station" in caplog.text


def test_future_station_that_has_opened_is_dropped(tmp_path):
    # GTFS serves it now, so the future set must not call it under construction.
    near = _future_csv(tmp_path, [
        ["Corona", "Capital Line", "under construction", 53.54150, -113.49790, "x", "https://x"],
        ["Glenora", "Valley Line West", "under construction", 53.54624, -113.55127, "x", "https://x"],
    ])
    out = load_future_lrt_stations(near, _OPEN)
    assert list(out["station_name"]) == ["Glenora"]


def test_committed_future_stations_file_loads_and_sits_in_edmonton():
    out = load_future_lrt_stations("data/future_lrt_stations.csv", _OPEN)
    assert len(out) == 19
    assert out["latitude"].between(53.39, 53.72).all()
    assert out["longitude"].between(-113.72, -113.27).all()


def test_future_station_blank_status_is_refused_readably(tmp_path):
    p = _future_csv(tmp_path, [["Glenora", "Valley Line West", None,
                                53.54624, -113.55127, "x", "https://x"]])
    with pytest.raises(ValueError, match="<blank>"):
        load_future_lrt_stations(p, _OPEN)


def test_future_stations_tooltip_matches_the_file():
    # The "Count stations under construction" tooltip names the set by hand.
    # Adding or removing a CSV row must fail here until the tooltip says so too.
    import re
    html = open("web/index.html").read()
    tip = re.search(r'id="amenity-future-row" title="([^"]*)"', html).group(1)
    df = pd.read_csv("data/future_lrt_stations.csv")
    counts = df["line"].value_counts().to_dict()
    assert counts == {"Valley Line West": 16, "Capital Line South": 2, "Metro Line": 1}
    assert "Valley Line West (16 stops" in tip
    for name in df.loc[df["line"] != "Valley Line West", "station_name"]:
        assert name in tip, name


# --- export_lrt_stations_web --------------------------------------------------


def _lrt_frame(rows):
    return pd.DataFrame(rows, columns=["station_name", "latitude", "longitude", "lines"])


def test_lrt_station_export_keeps_open_and_future_apart(tmp_path):
    out_path = tmp_path / "web" / "lrt_stations.json"
    n = export_lrt_stations_web(
        _lrt_frame([["Central Station", 53.541041, -113.491721, "CM"]]),
        _lrt_frame([["Glenora", 53.5426, -113.5545, "V"], ["Lewis Farms", 53.52308, -113.66633, "V"]]),
        out_path,
    )
    assert n == (1, 2)
    assert json.loads(out_path.read_text(encoding="utf-8")) == {
        "open": [[-113.49172, 53.54104, "Central Station", "CM"]],
        "future": [[-113.5545, 53.5426, "Glenora", "V"], [-113.66633, 53.52308, "Lewis Farms", "V"]],
    }


def test_lrt_station_export_without_a_future_set_writes_an_empty_list(tmp_path):
    out_path = tmp_path / "lrt_stations.json"
    assert export_lrt_stations_web(
        _lrt_frame([["Central Station", 53.54, -113.49, "CM"]]), None, out_path) == (1, 0)
    assert json.loads(out_path.read_text(encoding="utf-8"))["future"] == []


def test_lrt_station_export_refuses_no_open_stations(tmp_path):
    with pytest.raises(ValueError, match="no open LRT stations"):
        export_lrt_stations_web(_lrt_frame([]), None, tmp_path / "out.json")


def test_lrt_station_export_refuses_a_station_with_no_line(tmp_path):
    with pytest.raises(ValueError, match="no line"):
        export_lrt_stations_web(_lrt_frame([["Central Station", 53.54, -113.49, None]]),
                                None, tmp_path / "out.json")


def test_lrt_stations_carry_the_lines_that_stop_there(tmp_path):
    # P1 is served by a Capital trip (t2) and a Metro trip (t4): a shared station.
    routes = DEFAULT_ROUTES + [{"route_id": "rm", "route_short_name": "Metro",
                                "route_type_descr": "Tram, Streetcar, Light rail"}]
    trips = DEFAULT_TRIPS + [{"trip_id": "t4", "route_id": "rm", "service_id": "wk"}]
    st = _stations(tmp_path)
    assert st.set_index("station_id").loc["P1", "lines"] == "C"
    shared = _stations(tmp_path, routes=routes, trips=trips,
                       stop_times=STATION_STOP_TIMES + [{"trip_id": "t4", "stop_id": "P1a"}])
    assert shared.set_index("station_id").loc["P1", "lines"] == "CM"


def test_lrt_route_with_an_unknown_line_name_is_refused(tmp_path):
    routes = [{"route_id": "rl", "route_short_name": "Energy",
               "route_type_descr": "Tram, Streetcar, Light rail"}]
    with pytest.raises(ValueError, match="LRT_LINE_CODES"):
        _stations(tmp_path, routes=routes)


def test_lines_export_tags_each_segment_with_its_line(tmp_path):
    feats = [
        _route_feature("021R", "Capital Line", [[[-113.5, 53.5], [-113.4, 53.4]],
                                                [[-113.4, 53.4], [-113.3, 53.3]]]),
        _route_feature("022R", "Metro Line", [[[-113.5, 53.6], [-113.5, 53.5]]]),
        _route_feature("HER", None, [[[-113.54, 53.53], [-113.53, 53.52]]]),
    ]
    out_path = tmp_path / "out.json"
    export_transit_lines_web(_write_routes(tmp_path, feats), out_path)
    data = json.loads(out_path.read_text(encoding="utf-8"))
    assert data["route"] == ["C", "C", "M"]
    assert len(data["route"]) == len(data["lines"])


def test_lines_export_refuses_an_unknown_line(tmp_path):
    feats = [_route_feature("024R", "Energy Line", [[[-113.5, 53.5], [-113.4, 53.4]]])]
    with pytest.raises(ValueError, match="LRT_LINE_CODES"):
        export_transit_lines_web(_write_routes(tmp_path, feats), tmp_path / "out.json")
