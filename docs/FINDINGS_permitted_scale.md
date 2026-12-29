# FINDINGS: the permitted-scale lenses (audit queue item 25)

S324, 2026-12-29, Opus 5.6. Scope: Permitted height, Permitted floor area, Room
to build and the LRT station ranking (T-123). All are full-build only; their
columns are in the public `value_grid.json`. ⚠️ Same model family as the builder:
a fresh look, not an independent one. Not covered: the future-station file, the
station rings, phone layout, and the rendered lenses (code and served data only).

**Verdict: no level UNSOUND.** The numbers match the bylaw and the arithmetic
reproduces. The weak points are what the grey means, and how much of Room to
build is our estimate.

| Level | Question | Verdict |
|---|---|---|
| L0 | Should these lenses exist, full build only? | SOUND |
| L1 | Are the bylaw limits right? | SOUND today; CONDITIONAL on someone noticing an amendment |
| L2 | Is coverage × storeys a fair stand-in where the bylaw sets no FAR? | CONDITIONAL: a ceiling few lots reach, and the lens leans on it |
| L3 | Is grey the right treatment of unknown land? | CONDITIONAL: right rule, wrong explanation, avoidable downtown |
| L4 | Does the station ranking hold? | CONDITIONAL on L3 |
| L5 | Is the code right? | SOUND |

## 1. Findings

**F1 (L3, WARN). The height blurb misexplains the grey.** It says "Direct Control
and special areas are not entered". Of 9,701 grey cells, unknown land is mostly
industrial in 3,444, rural or future urban in 1,947, parks or river valley in
1,744, institutional in 773. Direct Control leads 1,303 and special areas 484, so
the two named causes explain 18%. DATA.md §22 has it right ("every industrial,
institutional and open-space code"). Fix: the blurb (web session).

**F2 (L3/L4, WARN). Near stations, the largest cause of grey is eight downtown
zones we did not enter, and the bylaw prints their limits.** HDR, CMU, RMU, UW,
AED, HA, CCA and JAMSC lead 103 of the 250 grey cells within 600 m; Direct Control
leads 52. Each page gives a maximum height and FAR (e.g. UW 6.0 and 50 m, JAMSC 7.0
and 70 m). Entering all eight would take known cells near stations from 300 to 403
of 550. Three need a boundary as well as a code: CMU changes at 109 Street (no FAR
stated west of it) and 100 Avenue, HA at 102 Avenue, CCA at 100 Street. So
"Downtown can't be ranked" is our gap, not the bylaw's. Direct Control stays
unknown: one bylaw per site.

**F3 (L2, WARN). Room to build is mostly the built floor area map again.** 88% of
its 24,460 coloured cells rest entirely on the estimate, so the denominator is
nearly constant (1.35 or 1.65 in 81% of cells). Its rank correlation with
`built_far_known` alone is 0.94 city-wide and 0.82 near stations. It adds
information near stations, where 46% of cells include a bylaw FAR; elsewhere it
mostly shows house size against lot size.

**F4 (L2, sizes ASSUMPTIONS B9, which said "unmeasured").** On RS lots built since
2020 (2,896), the floor area built is 39% of the estimate at the median, 50% at the
90th percentile and 84% at the 99th; 0.4% reach it. Multi-unit-sized buildings
(400 m² or more, 246) reach 59% at the median and 87% at the 90th. RSF since 2020
(21,632): 33%, 39%, 44%. So 1.35 is reachable but rare. Zones with a real FAR limit
also build below it (RM h16 since 2020: 41% at the median, 150 lots), so this does
not show the estimate is worse than a bylaw FAR. It shows that "a low share means
more room" is a legal ceiling, not a likely outcome.

**F5 (L2, LOW). For Mixed Use the FAR is not a cap on homes, and no lens says so.**
MU 4.2 and MUN 4.2 leave residential floor area out of the FAR when 10% of the
dwellings meet the inclusive or family design rules. MU is 1.8% of known land
city-wide but 12.5% within 600 m of a station (58 of 300 cells). The scale file
notes it for MU, not for MUN. The floor area blurb names the General Commercial cap
but not this, so Room to build understates the room there.

**F6 (L1, WARN). Nothing watches the bylaw.** DATA.md §22 says to re-read a page
when the bylaw changes, but no script, workflow or runbook step looks. RS's height
was cut by Bylaw 21474, in effect 2026-08-01, and the City's amendments page lists
an omnibus on 2026-09-15. The file is right today only because it was read after
both.

## 2. Checked and right

- **Every limit in `data/zone_permitted_scale.json`**, re-read on 2026-12-29 from
  the ten zone pages: heights, FARs, coverage, modifiers, CG's 2.0 homes cap. The
  amendments page shows nothing newer than 2026-09-22.
- **The grid arithmetic.** An independent recomputation (own limits table and lot
  dedupe loop, the project's zone join and dedupe thresholds, 2026-09-03 raw data)
  against the 2026-12-28 grid: of 34,606 shared cells, permitted height differs in
  46, FAR in 51, known share in 40, built FAR in 498. The inputs are four months
  apart, which is enough to explain that; the cells were not traced one by one.
- **The station ranking**, re-run on the 2026-12-28 grid: both orders unchanged.
  The underzoned list (Avonmore, Holyrood, Grey Nuns, Strathearn, McKernan
  Belgravia, Bonnie Doon) does not depend on the size of the estimate, because RS
  is the lowest class at any discount.
- **RSM h14 = 4 storeys (B10)**: 149 lots city-wide, too few to matter.
- **The airport overlay** defers to federal and provincial rules near the
  city's south and north edges. Not modelled; not sized.

## 3. Sharpest argument against, by level

- **L0:** "underzoned" was the question, and Permitted floor area plus the ranking
  answer it. Room to build answers a different one, with a weaker number (F3).
- **L2:** a basement someone lives in counts as floor area in the bylaw's FAR
  definition (8.20), and coverage × storeys leaves it out. The blurb's "the most it
  could be" is true above ground only. It would change the verdict if the
  assessment roll's floor area turned out to include basements; not established.
- **L4:** 250 of 550 near-station cells are absent from the ranking.

## 4. Remedies and owners

- **Pipeline session (T-140):** enter the downtown zones (F2) and watch the
  amendments page (F6). Both need Peter's yes: a data-contract change and a new
  weekly check.
- **Web session (T-141):** the grey sentence (F1), the MU exemption (F5), and
  Peter's call on whether Room to build should say how much is estimate (F3, F4).

## 5. What this run got wrong

- **A one-sided discount nearly became the headline.** Scaling only the estimate by
  what new RS buildings reach (0.59) lifted built share near stations from 15% to
  26%, past the 23% on bylaw-FAR land, and I drafted "the underbuilt order flips".
  New RM h16 buildings reach only 41% of a real FAR, so the same discount belongs on
  both sides. Withdrawn; F4 says what survives.
- The first reading of F4 used all new RS lots, mostly single houses whose owners
  never tried to use the limit. The 400 m² cut was added to test that, and it raised
  the median from 39% to 59%.
- F2's 403 assumes every downtown lot resolves. CMU land west of 109 Street has no
  stated FAR, so the floor area count would be lower than the height count.
