# Findings: cold read of the public build (audit 24)

Run 2026-12-24 (S321 and S322) by Opus 5.6, the builder's model family: a fresh
look, not an independent one. Read at `08cb526`, re-pinned to `3925294` after
#1029 merged. Served data generated 2026-12-21.

**Verdict: WARN. No wrong dollar figure found on the map; nine stale or
overstated sentences on public surfaces.** Findings 1 and 7 are in the app; the
other seven are on the `/verified/` and `/notebooks/` pages.

## 1. What was read

- The static text, control titles and Data & Methods panel of `index.html`, and
  #1029's new wording.
- The four `/verified/` pages and `REPORT_FIGURES.md`.
- `/notebooks/index.html` and all six pages it links to, prose against the
  stored outputs. No notebook was re-run.
- Rendered readouts: the public build driven headless, the tooltip and click
  panel of DOWNTOWN, UNIVERSITY OF ALBERTA, SUMMERLEA, CHAPPELLE and MILL WOODS
  PARK (grey) in 20 states: 4 money metrics × 2 denominators, 2 change windows,
  2 development metrics × 3 windows, 3 services, Ratio.

**Not covered:** grid-cell tooltips (100 m and 50 m), the phone layout, and any
recomputation from raw City data. Readouts were compared with the served files,
so an error in a served file would pass; `FINDINGS_data_integrity_rerun.md` and
`FINDINGS_levy_as_revenue.md` cover that step.

## 2. Findings

| # | Where | What it says | What is true |
|---|---|---|---|
| 1 | `web/index.html`, title of the "Since 2019" button | "A seventh of neighbourhoods changed DIRECTION between the two windows" | About a tenth. 35 of 360 (9.7%) on the app's rate; 46 of 406 (11.3%) on the original percentage-point basis. The 14% (55 of 406, `ANALYSIS_BACKLOG.md` §10 Finding 4) ended at 2025, a year since withdrawn as incomplete |
| 2 | `notebooks/verified/02_methods.py` §3 | Grey means "this land is not on the taxable roll by design"; some of it is "never taxable" | All 48 grey neighbourhoods carry tax, $18.4M in total (0.7% of the levy). `03_assumptions` says "Their revenue is real" |
| 3 | `notebooks/verified/01_money_lens.py`, opening and "does not cover" | The public build has two lenses, Money and Development; services and ratio are `/full/` only | It has four: Money, Development, Services, Ratio |
| 4 | `web/notebooks/index.html` | "Re-verified" dates and check counts | They lag the linked pages: exemption 08-29, 11 of 11 (page 09-23, 12 of 12); roll year 08-29, 8 of 8 (11-24, 9 of 9); school 08-29, 4 of 4 (10-03, 5 of 5); 2024 gap 08-29 (11-24); permits 09-17 (11-24) |
| 5 | Snapshot line on the five evidence pages; also `EVIDENCE_NOTEBOOKS.md` and `STACK.md` | "Nothing re-runs these on a schedule" | `evidence-recheck.yml` has re-run all of `notebooks/standalone/` monthly since 2026-09-21. The page date is still only its own run (`DECISIONS.md` 2026-09-23), so "re-execute before citing" stands |
| 6 | `02_methods` §7 | The source table; the weekly job runs "this page and the Money lens notebook" | The table omits building permits (`24uj-dj8v`) and the historical roll (`qi6a-xuwt`), which feed public views. The job runs four pages |
| 7 | Ratio panel on grey neighbourhoods (`SET_ASIDE_RATIO_NOTE`, copy row F5) | "The resulting city tax is too low for comparison" | True for 47 of 48. MILL WOODS PARK pays $11,631 per acre, more than 42 of the 358 coloured neighbourhoods; its lifecycle road share is 6.9% against a median of 8.7%. The next highest grey one is $1,223. F5 is Peter's wording; whether one exception matters is Peter's call |
| 8 | `/notebooks/exemption-uncertainty.html` §5.1 | "The 95.5% agreement above" | The table above it prints 96.7%. The figure is typed into the prose (`exemption_uncertainty.py`), on a page that says no number is typed by hand apart from one mill rate |
| 9 | `/notebooks/permit-neighbourhood-list.html` | One retired id plus one live id means "a rename", and the rule leaves no row ambiguous | `CHAPPELLE AREA, HERITAGE VALLEY AREA` fits the pattern and is not a rename: this project placed those permits in CHAPPELLE by geocode (`DECISIONS.md` 2026-10-05). When the City respelled 15 of the rows `CHAPPELLE, HERITAGE VALLEY AREA`, the rule moved them to "genuine straddle". Same permits, different answer. One row still carries the old name (live query, 2026-12-24) |

Already known and still public: the reports index says 2,448 accounts are absent
from the 2024 slice; 2,448 is the 2025 count and 2024 is 2,322 (T-137).

## 3. Checked and right

- Every neighbourhood readout sampled, 305 scripted comparisons: values, both
  denominators, residential share, per-cut exempt share, permit counts for all
  three windows, road metres, both road costs, ranks, ratios. The 16 misses were
  my expected formats (§5). The change rates were checked by hand for DOWNTOWN
  and CHAPPELLE only.
- The Residential and Non-residential cuts read their own exempt share
  (`DECISIONS.md` 2026-11-20), so the levy audit's wrong shipped number is gone:
  SUMMERLEA and CHAPPELLE behave correctly on each cut.
- CHAPPELLE's 28 missing permit units are back (6,876 since 2009, panel and
  tooltip agree). HOLLICK-KENYON is unchanged and tracked as T-22.
- #1029's line: $500,000 × 7.7419 per $1,000 = $3,871; 25.2216 / 7.7419 = 3.3.
- "14 neighbourhoods show two azure prisms": 20 hoods are at or over a quarter
  exempt-candidate; 6 fall below the Ratio road floor.
- "About 11% above the levy the City reported" (+11.1%); "about five times more"
  ($50.00 / $9.32 = 5.4).

## 4. Owners

- **`edmonton-tax-viz-web`:** 1 and, if Peter wants it changed, 7.
- **`edmonton-tax-viz-report`:** 2, 3, 4, 6, 8, 9, and 5's notebook lines.
- **`edmonton-tax-viz`:** the two doc sentences in 5.

TODO items: T-138 (app), T-139 (pages).

## 5. What this run got wrong

- The comparison script expected `$13.62M` where the app prints `$13,623,500`,
  two decimals where it prints one, `0.0%` for `<0.1%`, and half-even rounding.
  All 16 misses were that; none was a page error.
- The harness set the denominator by writing `state` directly, so two captured
  blurbs said "per lot acre" on the ground-acre view. That is the harness, not
  the page: a reader's click goes through the control's own handler.
- The 2,448 error was drafted as a new finding before `TODO.md` was searched. It
  was already T-137.
- Finding 5 was first drafted as if the line had always been wrong. It was true
  and chosen on 2026-08-29; the monthly recheck overtook it.
