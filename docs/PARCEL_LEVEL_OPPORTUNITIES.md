# Parcel-Level Opportunities

Future work whose value is **gated on parcel-level information** — i.e. analyses that
the current neighbourhood-level unit of aggregation limits, distorts, or can only
approximate. Collected separately from `ANALYSIS_BACKLOG.md` because the blocker here
is a **unit-of-analysis** choice, not a method: these items get materially better (or
only become possible) when we compute at the parcel and aggregate up, rather than
aggregating first.

_Started 2026-07-01._

## Why this is its own axis

The project deliberately aggregates to the neighbourhood (see `DATA.md` §2, Architecture
Decision — Phase 1). That choice is what forces the **land-use set-aside** machinery:
neighbourhood-level aggregation needs *explicit* categorization of non-developable land
that a parcel-level approach (e.g. Urban3, `FINDINGS_revenue_scale.md` §6.4) handles
**implicitly** — you just include/exclude parcels by their actual status. Several
backlog items are really the same limitation resurfacing, so they belong together.

## What parcel data we already have vs. would need

- **Available in the source datasets** (per-property / per-parcel): the assessment
  roll `q7d6-ambg` (per-property value, class, exempt flag) and the property-info
  dataset `dkk9-cj3x` (lot size, zoning, year built). No longer entirely aggregated
  away: since 2026-07-04/05 the Glass view's 100 m grid works per-property, and its
  lot-acre metric uses `lot_size` directly (the first true parcel-denominator metric
  — dedupe caveats in `docs/FINDINGS_lot_dedupe.md`). Parcel *geometry* remains the
  blocker below.
- **Would need acquiring / more work:** true parcel *geometry* (lot polygons) for a
  real parcel-level map; a clean parcel↔neighbourhood spatial join; confirming the
  assessment roll's coverage of non-taxable parcels (known gap — exempt institutional
  land is absent from the roll entirely, `FINDINGS_revenue_scale.md` §4–5).

## Acquisition status / blocker (parcel geometry)

Parcel lot polygons are **not free open data** for this project's purposes. Current
understanding (as of 2026-07-01):

- **Cost:** on the order of **~$300 for even a single download of a few
  neighbourhoods** — not a whole-city dataset at that price. A city-wide or
  subscription arrangement is an unknown, likely larger, cost.
- **Free route:** appears to require **partnering with a local educational
  institution** to obtain the data under an academic/research use arrangement — a
  one-shot pull at best, not open-ended access.
- **Timeline:** this is on the maintainer's real-world docket but **not happening in
  the near term**. Treat P1–P5 as **parked pending data acquisition**, not merely
  un-started.

Everything downstream in this doc (P1–P5) inherits this blocker: without parcel
geometry, the parcel-level map and the analyses that fall out of it cannot begin. The
neighbourhood-level pipeline remains the approximation in the meantime.

⚠️ **"Parcel-level" is not the same test as "needs parcel geometry", and this doc's
framing can park work that is not actually blocked.** The blocker is *polygons*.
Anything that only needs per-property **attributes aggregated to a neighbourhood**
is available today: `q7d6-ambg` (value, class) joins to `dkk9-cj3x` (`zoning`,
`lot_size`, `year_built`) on `account_number`, and both carry a neighbourhood field.
Worked example, 2026-08-01: **revenue by zoning category per neighbourhood** —
asked for as a readout row, assumed to be gated here, and found not to be. The
Glass view's lot-acre metric is the same shape and already ships. **Ask which of
the two you need before parking something against this page.**

---

## Opportunities

### P1. Replace / validate the set-aside with true parcel inclusion
The set-aside (`is_set_aside`, zoning-composition ≥0.90) is a **proxy** for "this land
isn't in the taxable comparison." At parcel level you'd exclude non-taxable /
non-developable parcels directly and aggregate the rest — no threshold, no zoning-share
approximation. Would both **validate** the current set-aside list and remove the
0.90-threshold judgment call. Cross-ref: `SPEC_revenue.md`, `DATA.md` §5.

### P2. Kill the low-acre-denominator artifact (ANALYSIS_BACKLOG item 1)
Neighbourhood revenue/acre can be spiked by a single large-value parcel in a small hood.
Computing revenue/acre **per parcel** and aggregating (or reporting the distribution
within a hood, not just the mean) removes the artifact and sharpens the outlier audit.

### P3. Mixed-use disambiguation without guessing (ANALYSIS_BACKLOG item 1)
Today `nonres` lumps commercial / industrial / mixed, and a hood's character is inferred
from zoning-composition fractions. At parcel level each parcel carries its actual
assessment class and use — so mixed-use and the outskirts high-performers can be
resolved from what each parcel *is*, not from a neighbourhood-level zoning share.

### P4. Richer ML feature matrix (ANALYSIS_BACKLOG item 2)
Per-parcel features (value, lot size, year built, class, frontage) give far more signal
than neighbourhood aggregates, and allow modelling at the parcel then aggregating — or
predicting parcel value and studying residuals. The neighbourhood matrix is a
lossy summary of this.

### P5. Urban3-style true parcel revenue/acre map (the gold standard)
The parcel-level 3D revenue/acre map is the method this project approximates at the
neighbourhood scale (`FINDINGS_revenue_scale.md` §6.4). A genuine parcel map is the
natural "Phase 3" once parcel geometry + a clean spatial join are in hand — and it
would make P1–P4 fall out for free.

### P6. True impervious-area stormwater (upgrade to the stormwater lens)
_Added 2026-07-05 with `docs/SPEC_utilities.md`._ The stormwater lens computes
A × I × R from `lot_size` and a **zone-average** runoff coefficient — faithful to
how EPCOR actually bills, but R is a class proxy for what physically drives the
cost: **impervious area** (the 2024 HDR cost-of-service study's stated basis).
With parcel polygons (+ building footprints / pavement classification) the lens
upgrades from zone-average R to measured per-parcel imperviousness — a cost
model finer than the billing formula itself. Same AltaLIS blocker as P1–P5;
partial credit is available sooner from building-footprint open data over
assessment lot areas (footprint ÷ lot as a lower-bound imperviousness), without
parcel polygons.

---

## Addendum 2026-12-16 — gaps found against an outside list

A Claude web reply listed what parcel data would unlock (saved at
`research/edmonton-tax-viz/parcel_unlocks_web_reply_2026-12-16.md`). Most of it
is already P1–P6 above; its "spread within a unit" idea is P2. These are the
parts the list above lacked, each checked against the repo.

### P7. Frontage and lot depth as the cost unit for linear infrastructure
Road and pipe cost scales with frontage, not lot area. `lot_size` gives area
only, so frontage needs polygons. ⚠️ Read `FINDINGS_road_per_dwelling.md` first:
road metres per dwelling here is ~79% density (r = −0.888 on logs), and the
Halifax settlement-pattern comparison does not transfer (§4). Frontage would
assign the residual road-supply variation to lots; it is not a new headline map.

### P8. Parcel-level permit activity map
Already named in `SPEC_development.md` (permits are point-located) but missing
from this list. Same polygon blocker.

### Not gated on polygons (don't park these here)
Re-aggregating to another unit mostly works today. Wards are an attribute
regroup (`DECISIONS.md` 2026-08-07). LRT catchments, walksheds and growth areas
are point-in-polygon on roll points, as the 100 m grid already is. Polygons add
only the split of a lot that straddles a boundary.

### What parcel data would not fix
- **Land vs improvement split.** The roll carries one assessed value
  (`SPEC_development.md`).
- **Income vs density confound.** Needs a census join (`SPEC_breakeven.md` §9).
- **Missing City cost data.** Snow by priority class, renewal after 2023 by
  neighbourhood and the rest of `SPEC_cost_gaps.md` §4 (A1–A9) are data gaps,
  not resolution gaps.

### Licence terms gate publishing, not just acquisition
The blocker above covers cost and route (~$300 for a few neighbourhoods, or an
academic partnership). Neither says whether derived output can go on a public
map. Read the licence before counting on P1–P8 for anything published; an
academic-use pull may allow analysis only. Unchecked as of this date.

### Data request
Parcel polygons (ADP/AltaLIS) are a data request. Data requests are planned
to move to the `data-issues` project with the A1–A9 asks; its scope and record
format are not settled (2026-12-16). Point this line at its record once it exists.
