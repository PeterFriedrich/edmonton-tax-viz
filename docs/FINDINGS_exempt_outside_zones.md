# Findings: institutions the exempt-candidate band can't see (T-133)

**Date:** 2026-12-23. Fresh pulls that day of `q7d6-ambg` and `dkk9-cj3x`
(439,778 rows each), zoning `fixa-tstc` and building permits `24uj-dj8v`.
**Status:** option (b) chosen 2026-12-30, with the main Rogers Place account added: 17 accounts in
`data/exempt_candidate_accounts.json` (`docs/DECISIONS.md` 2026-12-30). Option (c) is still open (`TODO.md` T-133).
The text below is as measured on 2026-12-23.

## Verdict

- **Both accounts in T-133 are health facilities in Direct Control zoning.**
  - `11495566`, 10410 111 Ave NW, Spruce Avenue, $115.8M: the CapitalCare
    Norwood site. Permits from 2014 to 2024 name Capital Care and Alberta
    Health Services.
  - `11226083`, 7319 29 Ave NW, Kameyosek, $85.0M: the Covenant Wellness
    Community Health Centre. **Mixed use:** the permits also name a dental
    clinic, a pharmacy, a coffee shop and a restaurant, so it is unlikely to be
    all exempt.
- **They are not the only ones.** 15 accounts outside the candidate zones,
  `11495566` included, have permits naming a hospital, college, school, library,
  museum, care home or place of worship. Together: $691.3M assessed, $17.4M of
  modelled levy.
- **Rogers Place is the largest single miss, and it is documented rather than
  suspected.** We model $15.6M a year of municipal levy on account `10827005`
  ($619.3M). The City says a tax agreement caps municipal property tax on the
  arena's own operations at **$250,000 a year**.
- **The band is a lower bound.** Adding everything below moves A1 from 16.3% to
  19.8% of non-residential levy, and A2 from 8.0% to 9.6% of total levy.

Except for the arena, **none of this establishes that an account is exempt.**
A permit names an occupant or a building, not the owner. MGA s.362(1) turns on
who holds the property as well as how it is used.

## Size

Cumulative, on the fresh pull:

| Step | Accounts | Assessed | Modelled levy | A1 (non-res) | A2 (total) |
|---|---|---|---|---|---|
| Current band (AJ/UF/UI/PU/PS) | | | | 16.3% | 8.0% |
| + institutions named in permits | 15 | $691.3M | $17.4M | 17.6% | 8.6% |
| + Kameyosek health centre (mixed) | 1 | $85.0M | $2.1M | 17.8% | 8.7% |
| + public venues and federal offices | 3 | $379.1M | $9.6M | 18.5% | 9.0% |
| + Rogers Place and its attached rink building | 3 | $674.7M | $17.0M | 19.8% | 9.6% |

Citywide the change is small. In a few neighbourhoods it is not. Share of the
neighbourhood's total levy in the band; the tooltip caveat starts at 25%
(`EXEMPT_UNCERTAIN_MIN`, `web/index.html`):

| Neighbourhood | Now | + named and Kameyosek | + venues | + arena | Newly past 25%? |
|---|---|---|---|---|---|
| Rural North East Horse Hill | 0.0% | 74.1% | | | yes |
| Kameyosek | 5.1% | 46.1% | | | yes |
| Edmonton Energy and Technology Park | 1.4% | 39.2% | | | yes |
| Downtown | 5.5% | 10.3% | 16.8% | 28.5% | only with the arena |
| Spruce Avenue | 43.0% | 55.9% | | | already past |
| Hazeldean | 7.1% | 19.9% | | | no |
| Mill Woods Town Centre | 5.2% | 19.1% | | | no |

## The accounts

**Named institutions (15).** "Named in permits" quotes or paraphrases the permit text.

| Account | Address | Zone | $M | Named in permits |
|---|---|---|---|---|
| 10713425 | 10215 108 St NW | UW | 116.0 | NorQuest College |
| 11495566 | 10410 111 Ave NW | DC2 | 115.8 | Capital Care Norwood |
| 11489149 | 17480 Fort Road NW | DC2 | 103.0 | hospital, "AHE" (read as Alberta Hospital Edmonton) |
| 10039208 | 7 Sir Winston Churchill Sq NW | CCA | 75.7 | Stanley Milner Library |
| 3603008 | 2 Sir Winston Churchill Sq NW | CCA | 44.2 | Art Gallery of Alberta (2009 only) |
| 3569951 | 10050 Macdonald Dr NW | CCA | 42.5 | EPSB Centre High, MacEwan |
| 3083128 | 9649 71 Ave NW | DC2 | 33.1 | Dr. Gerald Zetter Care Centre |
| 10032417 | 7110 Gateway Blvd NW | DC | 29.9 | NAIT South Campus |
| 10032628 | 14025 167 Ave NW | DC2 | 24.6 | North Pointe Church |
| 11227143 | 2610 Hewes Way NW | MU | 24.5 | Mill Woods library and seniors' facility |
| 1102474 | 1410 Horsehills Road NW | AG | 19.4 | Nanaksar Gurdwara |
| 11495607 | 10707 29 Ave NW | DC2 | 18.4 | Saint Joseph's Auxiliary Hospital |
| 1108000 | 14788 156 St NW | DC2 | 17.9 | Bethesda Church |
| 10005424 | 8555 Roper Road NW | BE | 13.5 | Provincial Archives of Alberta |
| 10034105 | 5940 159 Ave NW | DC2 | 12.8 | Edmonton Christian Northeast School |

**Public venues and federal offices (3).** `9968769` Edmonton Convention Centre
($178.4M), `3121522` Canada Place ($160.8M), `3794120` Citadel Theatre ($40.0M).
Who holds the convention centre and the theatre was not checked. Crown property
is exempt under s.362(1)(a), but the Crown can pay a grant in place of taxes
(`data/DATA.md`, "Tax-exempt flag"), so an exempt account can still bring in
money.

**Rogers Place (3).** `10827005` ($619.3M, $15.62M levy) and `10842669` ($1.4M),
both at 10220 104 Ave NW, and `10849069` ($54.0M, $1.36M levy) at 10214 104 Ave
NW, the attached community rink and Winter Garden building. The City's page says
the operator and affiliates "pay the City a maximum of $250,000 in municipal
property taxes annually, for EAC arena operations that are open during event
hours". It excludes areas held by third parties, public parking, gambling, and
retail that opens outside event hours. If the cap covers all of `10827005`, our
Downtown levy is about $15.4M too high, 10.5% of the neighbourhood's total.
**Not checked:** how the assessor splits capped and uncapped space between these
accounts, or whether the agreement's text has changed.

Sources: [City of Edmonton, Rogers Place](https://www.edmonton.ca/attractions_events/rogers-place)
(live 2026-12-23), and the older
[agreement page](https://web.archive.org/web/20250117152120/https://www.edmonton.ca/attractions_events/rogers_place/the-agreement)
(archived 2025-01-17), which states the same cap.
[MGA s.362(1)](https://www.calgary.ca/content/dam/arb/pdf/m26.pdf), a copy hosted by Calgary.

## Method and what it misses

1. Compute each account's levy with `apply_tax_rates` (2026) and its zone with
   `property_zone_codes`, the pipeline's own functions.
2. Take non-residential accounts outside `EXEMPT_CANDIDATE_ZONES`. Join permits
   on house number and street, with the unit prefix and the dash removed.
3. Keep addresses where at least half of the non-residential permits carry a
   building type of 610–660: government, police, schools, colleges, hospitals,
   libraries, care homes or religious. Read the permit text for the largest 55.
4. Keep those of about $12M or more whose text names an institution. Drop
   daycares, commercial schools, and addresses shared by several accounts.
   Venues and the arena came from reading the large accounts the type filter
   missed.

It undercounts, for three reasons:

- Permits start in 2009, and only 67% of non-residential levy sits at an address
  that has one.
- The same filter finds only 52% of the levy already in the band, so it would
  miss a comparable share outside it.
- Residential accounts were not searched. Non-profit and seniors' housing can be
  exempt by use (`docs/DATA_ISSUES.md` §4).

The list was selected by hand. It is evidence of a blind spot, not a register of
exempt property.

## Options (Peter chose (b), 2026-12-30)

- **(a) Leave the band as it is** and rely on A1/A2 saying it is a lower bound.
- **(b) Add a short, sourced list of named accounts to the band** (recommended).
  The list would hold the 15 institutions and Kameyosek. Three more
  neighbourhoods would show the caveat. No levy changes, but published
  uncertainty shares do.
- **(c) Handle Rogers Place on its own**, whichever of (a) or (b) is chosen. The
  evidence supports correcting the levy, not only marking it uncertain. That
  lowers a published Downtown number, so the split between capped and uncapped
  space needs checking first.
- **Not recommended:** adding DC, CCA or UW to `EXEMPT_CANDIDATE_ZONES`. That
  would mark West Edmonton Mall and most downtown office towers as possibly
  exempt.
