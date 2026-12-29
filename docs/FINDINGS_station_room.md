# FINDINGS: LRT stations ranked on what their zoning permits (T-123 step 4)

**Question** (Peter, T-123): which LRT station areas are underzoned? Step 4 asked
for a ranking on Room to build. The first measurement (S282) showed that ranking
mixes two different stories, so there are two lists (Peter, S282: "Two lists"):

- **Underzoned**: little floor area is *permitted* near the station.
- **Underbuilt**: much more is permitted than is *built*.

A station can be either, both, or neither. Coliseum and Quarters top the
underbuilt list on zoning of FAR 3.5–7.2, so they are not underzoned. The
Valley Line SE stops (Avonmore, Holyrood, Grey Nuns, Strathearn, Bonnie Doon) and
McKernan Belgravia top the underzoned list and also rank high on underbuilt,
because their permitted figure is small to begin with.

## Method

`scripts/station_room_rank.py --write` regenerates the tables below from the
committed `web/data/value_grid.json`, the road graph and the GTFS stations.

- **Catchment** is the map's own LRT band: cells whose `dist_lrt_m` (the median
  road-network walk of the cell's properties) is within 600 m.
- **One station per cell**: the nearest by walk from the cell's centre (Peter,
  S282), so adjacent downtown stations don't count a cell twice.
- **Stations** come from the local GTFS (`data/raw`); the header prints its
  date. They must be the set the grid's `dist_lrt_m` was built with, which the
  weekly refresh downloads afresh; a station opening between the two would be
  credited cells from the old band.
- **Known** follows the app: floor area greys when scale is known on under half
  the cell's land or no permitted FAR exists (`farKnown`); Room to build also
  greys on a null built FAR (`roomKnown`). `tests/test_station_room_rank.py`
  holds the script's thresholds to `web/index.html`'s.
- A station is ranked only with at least 10 known cells. Every other station,
  including one with no cell in the band, is listed under "Not ranked".

## Read this before quoting a row

Counts quoted in this section were measured on the grid generated 2026-12-02;
the tables below are the authority after a re-run.

- **The underzoned list rests on an estimate.** On rows 1–6, 79–99% of the known
  land is RS/RSF/RSM, where the bylaw sets no FAR and `permitted_far_any` is our
  coverage × storeys envelope (DECISIONS 2026-12-02; RSM's storeys are
  ASSUMPTIONS B10). Setbacks usually allow less, so the true permitted floor area
  there is at most this, and those stations are, if anything, more underzoned.
- **University Station and the Valley Line's Churchill Stop reached no cell until
  T-126** (fixed 2026-12-04). Each sat by a 2- or 4-node road fragment that no
  walk reached, so their cells went to the next station. They now snap to the
  main road network: University gets 2 cells and Churchill Stop 12, taken from
  Central, Churchill Underground, Health Sciences and Quarters. Neither reaches the
  10-known-cell floor, so neither is ranked. The served `dist_lrt_m` changes on
  the next grid build.
- **Downtown can't be ranked, nor Davies.** Near Central, Corona, Bay
  Enterprise, MacEwan, 102 St and Davies, 0–1 cells have known scale: the land
  is in zones outside the scale table's 10 standard ones (DATA.md §22), so it is
  grey on the map and absent here. That is a gap in our
  table, not "nothing permitted": the bylaw prints limits for the eight downtown
  zones (T-142; `FINDINGS_permitted_scale.md` F2).
- **Small samples.** 10–45 known cells per ranked station, 100 m each.
- **The catchment definition moves counts.** Measuring from cell centres instead
  of the properties' median walk put 578 cells within 600 m against the band's
  543, with 502 in both (S282 scratch). The ranking uses the band so it matches
  what the map shows.
- Not a published number. Nothing here is in the app or the report.

## Tables

<!-- BEGIN station_room_rank.py output -->
Grid `web/data/value_grid.json` generated 2026-12-02; 30 stations from the local GTFS (2026-09-03), which must be the station set the grid's `dist_lrt_m` was built with; 600 m LRT band (`dist_lrt_m`), 543 cells, each credited to its nearest station by walk; 0 reached no station and are not in any row. Ranked when a station has at least 10 known cells. *Estimated* is the mean over the row's known cells of each cell's share of known land whose permitted floor area is the RS/RSF/RSM coverage × storeys estimate.

### Underzoned: share of known land permitted up to 1.5× the lot

| # | Station | Cells | Known | Estimated | ≤ 1.5× | Median permitted FAR |
|---|---|---|---|---|---|---|
| 1 | Avonmore Stop | 48 | 45 (94%) | 99% | 98% | 1.35 |
| 2 | Holyrood Stop | 31 | 28 (90%) | 92% | 89% | 1.35 |
| 3 | Grey Nuns Stop | 25 | 20 (80%) | 89% | 80% | 1.35 |
| 4 | Strathearn Stop | 35 | 33 (94%) | 82% | 70% | 1.35 |
| 5 | McKernan Belgravia Station | 20 | 19 (95%) | 86% | 68% | 1.35 |
| 6 | Bonnie Doon Stop | 29 | 27 (93%) | 79% | 67% | 1.35 |
| 7 | Stadium Station | 13 | 10 (77%) | 31% | 30% | 2.38 |
| 8 | Belvedere Station | 22 | 12 (55%) | 28% | 17% | 3.00 |
| 9 | Kingsway RAH Station | 27 | 18 (67%) | 9% | 0% | 2.38 |
| 10 | Coliseum Station | 24 | 17 (71%) | 4% | 0% | 3.50 |
| 11 | Government Station | 29 | 15 (52%) | 0% | 0% | 5.50 |
| 12 | Quarters Stop | 24 | 21 (88%) | 0% | 0% | 7.21 |

### Underbuilt (Room to build): median built ÷ permitted floor area

| # | Station | Cells | Known | Estimated | Median built | ≤ 20% built | Median permitted FAR |
|---|---|---|---|---|---|---|---|
| 1 | Coliseum Station | 24 | 17 (71%) | 4% | 8% | 82% | 3.50 |
| 2 | Quarters Stop | 24 | 17 (71%) | 0% | 12% | 82% | 7.21 |
| 3 | Grey Nuns Stop | 25 | 20 (80%) | 89% | 13% | 80% | 1.35 |
| 4 | Avonmore Stop | 48 | 45 (94%) | 99% | 14% | 98% | 1.35 |
| 5 | Holyrood Stop | 31 | 28 (90%) | 92% | 15% | 89% | 1.35 |
| 6 | Stadium Station | 13 | 10 (77%) | 31% | 17% | 70% | 2.38 |
| 7 | Strathearn Stop | 35 | 32 (91%) | 84% | 17% | 62% | 1.35 |
| 8 | Bonnie Doon Stop | 29 | 27 (93%) | 79% | 19% | 52% | 1.35 |
| 9 | McKernan Belgravia Station | 20 | 18 (90%) | 91% | 21% | 44% | 1.35 |
| 10 | Kingsway RAH Station | 27 | 14 (52%) | 11% | 30% | 36% | 2.30 |
| 11 | Government Station | 29 | 15 (52%) | 0% | 47% | 7% | 5.50 |

### Not ranked (fewer than 10 known cells in a list)

| Station | Missing from | Cells | Known (floor area) | Known (room) |
|---|---|---|---|---|
| 102 St Stop | both | 16 | 0 | 0 |
| Bay Enterprise Station | both | 23 | 0 | 0 |
| Belvedere Station | underbuilt | 22 | 12 | 8 |
| Central Station | both | 17 | 0 | 0 |
| Century Park Station | both | 5 | 1 | 1 |
| Churchill Station Underground | both | 9 | 4 | 4 |
| Churchill Stop | both | 12 | 2 | 2 |
| Clareview Station | both | 5 | 2 | 2 |
| Corona Station | both | 36 | 0 | 0 |
| Davies Station | both | 19 | 0 | 0 |
| Health Sciences Jubilee Station | both | 9 | 2 | 2 |
| MacEwan Station | both | 14 | 0 | 0 |
| Mill Woods Stop | both | 17 | 5 | 5 |
| Millbourne/Woodvale Stop | both | 6 | 6 | 6 |
| Muttart Stop | both | 11 | 1 | 1 |
| NAIT-Blatchford Market Station | both | 1 | 0 | 0 |
| South Camputs Ft. Edmonton Station | both | 3 | 0 | 0 |
| Southgate Station | both | 11 | 5 | 5 |
| University Station | both | 2 | 1 | 1 |
<!-- END station_room_rank.py output -->
