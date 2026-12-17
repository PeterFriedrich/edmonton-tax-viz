# West Edmonton Mall against Urban3's mall benchmarks (2026-12-17)

**Question (Peter, through `edmonton-tax-viz`, 2026-12-17).** Work WEM up the way
Urban3 works up a mall, set it beside their mall examples, then run the same
table for Edmonton's other unusual large properties. This is for interpreting
the map and checking our methods, not a pipeline change.

**Inputs.** The local roll and Property Info pulled 2026-09-03 (`data/raw/`).
2026 municipal rates come from `data/mill_rates.json` through
`src/apply_tax_rates.apply_tax_rates`, and zones from
`src/revenue_by_zone.property_zone_codes` (point-in-polygon on
`data/raw/zoning.geojson`). The Urban3 figures were relayed in a Claude web
reply (`research/edmonton-tax-viz/urban3_mall_benchmarks_web_reply_2026-12-17.md`).
They were checked against sources in
`research/edmonton-tax-viz/urban3_mall_benchmarks_verification_2026-12-17.md`.

## 0. Bottom line

- **WEM is not a join or record artifact.** It is one account on one point,
  with a 1:1 join and a lot of 107.1 acres covering four legal lots. Its value
  and levy match the Methods page to the dollar.
- **Its level is far above Urban3's malls.** WEM is $12.0M CAD per lot acre,
  which is $8.4M–$9.0M USD at an assumed 0.70–0.75 USD/CAD. That is
  **4.7–11.7×** the three mall figures read in primary sources
  ($0.77M–$1.79M USD per acre), and about 3× the unverified Mall of NH figure
  ($2.8M).
- **Its contrast is inside Urban3's range.** The best lot-acre cell on the
  Methods page beats WEM **51×**. Urban3's mall-vs-downtown pairs run
  **24×–61×**.
- **The six large properties above WEM are almost all institutional campuses,
  and the roll flags none of them exempt.** Five of the six sit in our
  exempt-candidate zones (AJ, UI, UF), so the map's uncertainty band already
  covers them. One does not: account 11226083, KAMEYOSEK, DC2.
- **`Total Gross Area` is zero or null on 64% of large non-residential
  accounts.** WEM's "2 m²" is one case of a wide gap, not an isolated one
  (§5).

## 1. Urban3 figures: what survived checking

| Example | Figure as Urban3 states it | Value basis | Data year | Status |
|---|---|---|---|---|
| Northgate Mall, Chattanooga | 74 ac, **$768,756/ac**. Wider Northgate area $670,260/ac (162.9 ac, $109.2M). Taxes $4,282 county and $7,100 city per acre | "total value" (Hamilton County) | report undated, cites 2012 | **Verified**, River City Co. PDF p3 and p5 |
| Hamilton Place Mall, Chattanooga | **$1,786,508/ac** (mall only, 86.42 ac). NorthShore Condos are "28×" in property tax; Cherry St Townhomes are 26× Eastgate Mall | as above | as above | **Verified**, same PDF. The web reply did not include it |
| Grand Traverse Mall, MI | 64.5 ac, **$842,000/ac**. 101 N Park St is $51.6M/ac (**61×**) | Michigan "taxable value" | 2016-10-11 article | **Verified**, Traverse Ticker article read in full |
| Mall of NH, Manchester | $2.8M/ac vs a 20-storey building at $68M/ac (24×) | "assessed value" | undated | **Search summary only.** The page returns 403 to the box |
| Asheville Mall | $7,995 county tax/ac vs $250,125 for a six-storey downtown project (31×) | county tax | 2008 | **Search summary only** |
| "A closed mall" | $287,000/ac | Urban3 model value | undated | **Search summary only.** It is Redlands, CA (an urbanthree.com post); the URL returns 404 from the box |
| Modesto | 17 downtown acres equal a 90-acre mall | tax revenue | 2012 | **Search summary only.** The mall's acreage varies across sources (90, 94, ~100) |

**Corrections to the relayed reply.**
- It reports Northgate's taxes as "$4,282 and $7,100 in County and City". That is
  right for the 74-acre site. The wider area reverses the order: "$3,734 and
  $6,191 in City and County".
- "After the cardinality fix" is stale. There was never a fix, because the July
  audit found no bug (`FINDINGS_denominator_cardinality.md` Q1).
- The verified mall range is narrower than the reply's $0.3M–$3M: it is
  $0.77M–$1.79M. The reply's two ends both rest on unread sources.

## 2. WEM, worked up the Urban3 way

| | Value |
|---|---|
| Account | 3054384, 8882 170 St NW, SUMMERLEA. Classes COMMERCIAL 96% + 4%, roll exempt flag 0 |
| Legal | Plan 8421891 B28 L5 and L6, Plan 8421542 B22 L6A, Plan 8322082 B22 L7 (four lots, one account, one point) |
| Assessed value | $1,285,146,000 CAD |
| Lot | 433,592 m² = **107.14 acres** |
| Value per lot acre | **$11,994,685 CAD**, which is $8.4M–$9.0M USD at 0.70–0.75 |
| 2026 municipal levy | $32,413,438, which is **$302,525 per lot acre** (the Methods page's figure) |
| Share of SUMMERLEA value | 79.0% |
| Rank among the 2,015 Non Residential accounts with lot > 20,000 m² | 7th by value per lot acre. The group's median is $0.41M, p90 $2.45M, p99 $5.40M (CAD) |

Lot acres is the right denominator for this comparison. Urban3 divides by parcel
acres, which is what `02_methods.py` says and why lot-acre mode exists.

**Pairs.** The Methods page's top lot-acre 100 m cell carries $15,443,990 of
levy per lot acre against WEM's $302,525. That is **51×** (checked in
`FINDINGS_methods_notebook.md` §1). Urban3's pairs:

| Pair | Ratio | Basis | Status |
|---|---|---|---|
| Mall of NH vs 20-storey downtown building | 24× | value | unverified |
| Eastgate Mall vs Cherry St Townhomes | 26× | property tax | verified |
| Hamilton Place vs NorthShore Condos | 28× | property tax | verified |
| Asheville Mall vs downtown mixed-use | 31× | county tax | unverified |
| **WEM vs best Edmonton lot-acre cell** | **51×** | **municipal levy** | this repo |
| Grand Traverse Mall vs 101 N Park St | 61× | taxable value | verified |

The ratio is closer to like-for-like than the level, because each pair is
inside one jurisdiction's own base. Our side of the pair is one difference:
it is a 100 m cell, which can hold more than one account, while Urban3's
downtown sides are single buildings. This note does not identify which
building the cell holds.

## 3. Comparability caveats

- **Value base.** Edmonton's roll is an annual market-value assessment, used at
  100% as published. The US figures sit on bases that differ from it and from
  each other: Hamilton County "total value" and Michigan "taxable value". From
  memory, not verified this session: Michigan's taxable value is capped at no
  more than half of market value, and Tennessee assesses commercial property
  at 40% of appraisal. Both caps would push the US figures down relative to
  ours. Treat any level comparison as order-of-magnitude only.
- **Currency.** The USD conversions use an assumed 0.70–0.75 band, not a
  looked-up rate. The conclusions do not change anywhere in that band.
- **Vintage.** Urban3's figures are 2008–2016 values. Ours are 2026. US
  inflation alone would lift theirs by very roughly 35–60% (from memory, not
  looked up). Even at +45% on Hamilton Place, WEM stays about 3× above the
  highest verified mall.
- **Taxes.** Urban3's per-acre taxes stack county and city levies, and rates
  differ by jurisdiction. Levy-per-acre levels are not compared here, only
  value levels and within-city ratios.
- **Site outline.** Urban3 draws its own site boundaries. Northgate drops 13%
  when the outline widens. Ours is the assessor's account (§6).

## 4. Edmonton's other unusual large properties

Non Residential accounts with lot > 20,000 m² (2,015 accounts), ranked by
assessed value per lot acre, top 20. "Exempt cand." means the point falls in
an `EXEMPT_CANDIDATE_ZONES` polygon (AJ, UF, UI, PU, PS). That zone set
drives the map's levied/exempt uncertainty band. It is not an exemption
status, which Edmonton does not publish.

| Rank | Account | Address | Neighbourhood | Zone (polygon) | Value $M | Lot ac | $M / lot ac (CAD) | Share of hood | Exempt cand. | Gross area m² |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9996778 | 11203 87 AVENUE NW | UNIVERSITY OF ALBERTA | AJ | 430.8 | 7.8 | 55.41 | 19% | yes | 28,525 |
| 2 | 11495565 | 11404 UNIVERSITY AVENUE NW | UNIVERSITY OF ALBERTA | AJ | 437.7 | 11.5 | 38.03 | 20% | yes | 10,501 |
| 3 | 11495614 | 11305 83 AVENUE NW | UNIVERSITY OF ALBERTA | AJ | 577.1 | 21.8 | 26.41 | 26% | yes | 175,596 |
| 4 | 10288844 | 11763 106 STREET NW | SPRUCE AVENUE | UI | 270.5 | 14.6 | 18.47 | 24% | yes | 28,729 |
| 5 | 11226083 | 7319 29 AVENUE NW | KAMEYOSEK | DC2 | 83.2 | 5.3 | 15.71 | 20% | **no** | 32,623 |
| 6 | 11495590 | 10520 KINGSWAY NW | CENTRAL MCDOUGALL | UF | 273.8 | 20.0 | 13.69 | 24% | yes | 28,584 |
| **7** | **3054384** | **8882 170 STREET NW (WEM)** | **SUMMERLEA** | **DC** | **1,285.1** | **107.1** | **11.99** | **79%** | **no** | **2** |
| 8 | 11495616 | 11111 JASPER AVENUE NW | WÎHKWÊNTÔWIN | UF | 56.2 | 4.9 | 11.35 | 1% | yes | 70,924 |
| 9 | 11495587 | 11560 UNIVERSITY AVENUE NW | UNIVERSITY OF ALBERTA | AJ | 68.1 | 6.7 | 10.10 | 3% | yes | 41,287 |
| 10 | 10091865 | 5015 111 STREET NW | EMPIRE PARK | DC2 | 360.1 | 39.5 | 9.12 | 40% | no | 90,436 |
| 11 | 10779226 | 10240 PRINCESS ELIZABETH AVENUE NW | SPRUCE AVENUE | UI | 93.2 | 11.0 | 8.48 | 8% | yes | 14,760 |
| 12 | 10700411 | 11904 104 AVENUE NW | WÎHKWÊNTÔWIN | DC1 | 93.8 | 11.8 | 7.94 | 2% | no | 32,587 |
| 13 | 11495573 | 16940 87 AVENUE NW | WEST MEADOWLARK PARK | UF | 247.8 | 36.4 | 6.80 | 36% | yes | 51,980 |
| 14 | 11495606 | 1100 YOUVILLE DRIVE WEST NW | TAWA | UF | 196.9 | 30.0 | 6.57 | 38% | yes | 48,325 |
| 15 | 11495566 | 10410 111 AVENUE NW | SPRUCE AVENUE | DC2 | 115.8 | 17.7 | 6.53 | 10% | **no** | 10,914 |
| 16 | 10775643 | 3420 ALLAN DRIVE SW | AMBLESIDE | DC1 | 43.3 | 7.3 | 5.90 | 2% | no | 16,824 |
| 17 | 4230017 | 4208 GATEWAY BOULEVARD NW | CALGARY TRAIL SOUTH | CG | 53.5 | 9.2 | 5.80 | 14% | no | 18,237 |
| 18 | 11316500 | 4607 CALGARY TRAIL NW | CALGARY TRAIL NORTH | DC2 | 33.0 | 5.8 | 5.73 | 9% | no | 17,937 |
| 19 | 10730375 | 11803 26 AVENUE SW | HERITAGE VALLEY TOWN CENTRE AREA | TC-C | 33.7 | 6.1 | 5.52 | 6% | no | 1,570 |
| 20 | 7789001 | 10450 72 AVENUE NW | QUEEN ALEXANDRA | PS | 29.6 | 5.4 | 5.50 | 3% | yes | 19,050 |

Every row is COMMERCIAL at 100% except WEM (96% + 4%) and rank 18 (63% + 37%).
Each row is one account on its own point. Only 1 of the 2,015 accounts carries
the roll's exempt label.

**Against the Urban3 range.** At 0.70–0.75 USD/CAD:
- 53–65 of the 2,015 accounts exceed $2.8M USD per acre, the top of the
  unverified range.
- 186–216 exceed $1.79M, the top of the verified range.
- About half fall below $287,000.

The large non-residential stock as a whole is not out of line with Urban3's
malls. The top tail is.

**Methods audit, i.e. which rows need a record check before being read as findings.**
- **Ranks 1–4, 6, 8, 9, 11, 13, 14, 20** are in exempt-candidate zones. Their
  addresses look like university, college and hospital sites, but the
  institutions were not confirmed. Our pipeline bills them the full
  Non Residential levy, because the roll gives no exemption. If they are
  exempt, their levy per acre is not revenue. The map's band covers that.
  Urban3 would show such land as exempt (Grand Traverse: "30 percent of the
  land … is tax-exempt"), not as top producers. **None of these should be
  quoted as Edmonton's most tax-productive land.**
- **Rank 5 (11226083, KAMEYOSEK, DC2)** and **rank 15 (11495566, SPRUCE AVENUE,
  DC2)** fall outside the exempt-candidate zones. Rank 15 shares the
  114955xx/114956xx account series with the UF and AJ rows, and both are in a
  Direct Control zone the band cannot see. They need a record check: who owns
  them, and whether they are exempt.
- **WEM, rank 10 (EMPIRE PARK, DC2) and the retail rows (16–19)** look like
  genuinely taxed commercial sites. WEM's value-per-lot-acre is high by US mall
  standards, but nothing in its record or join is wrong.

## 5. Data defect: `Total Gross Area` on non-residential accounts

- WEM's `Total Gross Area` is 2 (m²), so its floor-area ratio is meaningless.
- Across the 2,015 large non-residential accounts, 944 are 0 and 353 are null
  (**64%**, carrying 38% of the group's value).
- Across all 23,235 Non Residential accounts, 21.0% are null and 40.2% are ≤ 10.
  For comparison, Residential is 0% null and 3.2% ≤ 10.
- WEM's exact value of 2 is unique among non-residential accounts.

**What this means here.** Any built floor-area ratio is unreliable wherever
non-residential land dominates. Under `DATA.md` §2, a zero-area row still adds
its lot to the denominator, which would push such a cell's FAR down. That is
how the Development lens's built FAR works, but this note did not measure the
effect on served cells. That belongs to the pipeline session. Not yet in
`DATA_ISSUES.md`.

## 6. Building vs parking

The assessor's single account already merges four legal lots, which points to
an assembled site. **It does not prove that all of WEM's surface parking sits
inside those 107 acres.** Confirming it needs parcel polygons, which the roll
lacks (`DATA.md` §2: centroid points only, parcel GIS moved to AltaLIS in
2021). That data request has gone to the data-issues session. See the
2026-12-16 addendum in `PARCEL_LEVEL_OPPORTUNITIES.md`. Until then, the
107.14-acre denominator is the assessor's, not a site outline Urban3 would
draw.

## 7. Reproduce

1. Read both `data/raw` CSVs and join on `Account Number` with
   `validate="one_to_one"`. The result is 439,622 rows, all `both`.
2. Strip `$` and `,` from `Assessed Value` and `,` from `lot_size`, because the
   v3 export formats both (the 2026-09-03 pull does not). Drop accounts with
   null or zero value.
3. Rename columns to the `apply_tax_rates` contract (`assessed_value`,
   `assessment_class_N`, `assessment_class_pct_N`) and call it with year 2026.
4. Compute lot acres as `lot_size / 4046.8564224`. Share of hood is the
   account's value over the sum of its `Neighbourhood`'s values.
5. Zone the points with `property_zone_codes` (it needs `latitude`,
   `longitude` and `neighbourhood_name`), then test membership in
   `load_zoning.EXEMPT_CANDIDATE_ZONES`.
6. The group is `Tax Class == "Non Residential"` and `lot_size > 20000`.

This note is scratch-derived and was not re-run in CI. The roll has moved since
2026-09-03, so re-run before citing a figure.
