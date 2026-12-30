# Assumptions index

One line per premise a published number rests on that no guard proves. This is
an index, not an argument: each row points at the place that holds the
evidence, and the reasoning stays there. Sizes are not typed here. The ones
that can be recomputed are sized weekly by
`notebooks/verified/03_assumptions.py` (rendered as `03_assumptions.html`),
and this file says "03" for those.

**Status:** **VERIFIED** — a named test or invariant proves it. **SUPPORTED** —
evidence agrees, nothing re-checks it. **UNVERIFIED** — never checked.
**ACCEPTED** — known to be off by a measured amount, and used anyway.

**Build:** *public* reaches the public map; *full* is the specialist build only.

`tests/test_assumptions_index.py` fails when a sizing row is added to
`03_assumptions.py`, or a cost rate in `data/city_unit_costs.json` is marked
anything but ESTABLISHED, without a row here. It also fails when a file path in
this table stops existing. Section citations to `.md` files are checked by
`scripts/check_doc_citations.py`.

## Sized weekly (03_assumptions)

| # | Lens (as 03 names it) | Premise | Status | Size | Build | Evidence |
|---|---|---|---|---|---|---|
| A1 | Money (non-residential) | levy that may be exempt is counted as paid: exempt-candidate zoning plus 17 named accounts (`data/exempt_candidate_accounts.json`). ⚠️ The size is still a lower bound: the list was picked by hand from large accounts with permits | ACCEPTED | 03 | public | FINDINGS_blurb_claims.md §6; FINDINGS_exempt_outside_zones.md |
| A2 | Money (total) | the same premise, against the total levy, with the same lower-bound warning | ACCEPTED | 03 | public | FINDINGS_exempt_institutional.md; FINDINGS_exempt_outside_zones.md |
| A3 | Money / Glass | zone shares come from the bylaw map; the roll's own zoning field is often blank | ACCEPTED | 03 | public | FINDINGS_blurb_claims.md §6 |
| A4 | Money (lot acres) | the lot-acre denominator leaves out roads and unparcelled land | ACCEPTED | 03 | public | Methods §1 (`notebooks/verified/02_methods.py`) |
| A5 | Money | set-aside neighbourhoods are greyed, not ranked | ACCEPTED | 03 | public | FINDINGS_revenue_scale.md |
| A6 | Glass | one point per account, though a lot can be bigger than a grid cell | ACCEPTED | 03 | public | Methods §4 (`notebooks/verified/02_methods.py`) |
| A7 | Money | class percentages that don't sum to 100 are billed as stated | ACCEPTED | 03 | public | `src/apply_tax_rates.py` |
| A8 | Change over time | roll years 2024 and 2025 are omitted | ACCEPTED | 03 | public | SPEC_temporal.md §0 |
| A9 | Roads | arterial roads are left out of road metres | ACCEPTED | 03 | public | DECISIONS.md 2026-07-01 |
| A10 | Development (grid) | homes permitted with no location are off the grid | ACCEPTED | 03 | public | FINDINGS_blurb_claims.md F4 |

## Not sized by 03

| # | Premise | Status | Size | Build | Evidence |
|---|---|---|---|---|---|
| B1 | 2025 Farmland municipal rate = Residential (no row in the City's dataset, 2025 bylaw not read; equal every year 2014–2024 and in 2026). 2026, the year billed, is no longer assumed: signed Bylaw 21442 prints it | SUPPORTED | none on the current map; low if 2025 is billed again (farmland parcel count in DATA.md §4) | public | `data/mill_rates.json` `_assumed` (2025), `_source` (2026); DATA.md §4 |
| B2 | `bikeway_ops` source denominator: per what kind of km is unknown | UNVERIFIED | unknown | full | `data/city_unit_costs.json` `bikeway_ops`; DATA.md §13 |
| B3 | `bikeway_capital` source denominator: route-km or lane-km is unstated | UNVERIFIED | unknown | full | `data/city_unit_costs.json` `bikeway_capital`; DATA.md §13 |
| B4 | The road snow rate is blended over a network that includes arterials, so the local-road term is likely a little high | ACCEPTED | unmeasured; direction known (high) | public | DATA.md §13 |
| B5 | The bike snow rate is blended over a network that is mostly not bikeway | ACCEPTED | unmeasured | full | DATA.md §13 |
| B6 | Bike replacement value uses the future facility mix against the existing stock, so it likely understates | ACCEPTED | unmeasured; direction known (low) | full | DATA.md §13 |
| B7 | Utility figures are models, not bills | SUPPORTED | validation ratios | full | FINDINGS_utility_validation.md |
| B8 | Future LRT stations are placed at OSM platforms where they exist, else at the cross street the City names or its transit centre, not surveyed platforms | SUPPORTED | ≤ ~100 m (a staggered stop's platforms); every station within 50 m of its OSM track | full | DATA.md §23; `data/future_lrt_stations.csv` `placed_by` |
| B9 | Envelope FAR (coverage × storeys, `permitted_far_any` on RS/RSF/RSM land) assumes the full site coverage on every storey; setbacks, step-backs and the height limit usually allow less | ACCEPTED | RS lots built since 2020 (2,896) reach 39% of it at the median, 84% at the 99th percentile; 0.4% reach it. Direction: high | full | `docs/FINDINGS_permitted_scale.md` F4; `data/zone_permitted_scale.json`; DATA.md §22 |
| B10 | RSM h12 = 3 storeys and h14 = 4 storeys: the bylaw says "up to 3 or 4 Storeys" without tying either to a modifier, so the split is our reading. City rationale requested (eSCRIBE 248232, 189695) | UNVERIFIED | RSM h14 envelope 2.4 vs 1.8 if it were 3 | full | `data/zone_permitted_scale.json` RSM `envelope_source`; TODO.md T-123 |
| B11 | A known-scale point with no recorded floor area (null or 0 `gross_area`) has nothing built: its lot stays in `built_far_known`'s denominator, so where a building does stand, Room to build reads more room than there is | SUPPORTED | 2026-12-23 roll: 11.7% of known-scale land has no floor area and no `year_built`, and is valued like bare land; 0.4% has a `year_built` but no usable floor area, so the premise is false there. Dropping that 0.4% changes the colour class of 117 of 24,460 coloured cells (0.5%), 4 of 285 within 600 m of a station; also dropping unbuilt-looking points valued like built ones, 310 (1.3%). Direction: room reads high | full | DATA.md §2 "null and zero are different"; `src/export_value_grid.py` `_cell_lot_metrics` |
| B12 | The neighbourhood `far` (Infill's suitability term and its tooltip) counts a lot with a building but no recorded floor area as unbuilt | ACCEPTED | 2026-12-23 roll: 6.4% of all lot land, 96% of it Non Residential accounts, mostly on industrial zoning. Over half the lot land in 29 of the 355 neighbourhoods Infill scores, all non-residential; over 5% in 5 of 224 residential ones (Montrose 14%, the rest under 7%). `far` reads low there, 3× or more in the worst. Whether to change it is TODO T-136 | full | DATA.md §2 "null and zero are different"; `src/export_value_grid.py` `build_hood_lot_acres` |

## Not indexed yet

- **Fire, transit, stormwater and water** (full build) have no sized rows in 03.
  Their premises live in DATA.md and the FINDINGS files.
- **`[unverifiable]` rows in DECISIONS.md** are decisions, not premises, and
  stay there. Add one here only if a published number rests on it.
- **DATA_ISSUES.md** holds upstream defects. One belongs here only once a number
  we publish rests on working around it (A8 is one).
