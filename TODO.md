# TODO — living backlog

This is the **authoritative list of what's left**, edited in place as items open
and close. It holds only **non-derivable** work: things not yet started, and open
decisions. For mechanical state (branch, commits, test count, what files exist),
check `git` / `pytest` directly — do not restate it here, it only goes stale.

Session summaries (`session-summary/`) are dated *narratives* of what happened and
why. This file owns *what's left*. When they disagree, this file wins.

**Closed items live in `docs/TODO_archive.md`, not here** (moved 2026-07-30).
`## Open work` carries only live work; `## Done` keeps a one-line entry for every
closed item, so **the *never redo a closed item without asking* rule still works
by grepping `## Done`** — the reasoning is one hop away in the archive. This file
is read at the start of every session, so it should hold what is still true, not
the whole history. Keep it that way: when an item closes, move its body to the
archive and leave a `## Done` line.

**Item IDs** (`tools/todo_ids.py`, checked by `tests/test_todo_ids.py`; ported from
the template 2026-11-29): each item line starts `- [ ] **T-<n>. Title.**`. An ID is
never reused or renumbered, and the `## Done` stub keeps it. `python
tools/todo_ids.py --next` gives the next free one. Sub-steps are cited as
"T-<n> step 3". `Owner runs:` lines take no ID.

## Open work

### Waiting on the owner

- [ ] **Owner runs:** `conda create -n evidence python=3.12 pandas=3.0 openpyxl matplotlib certifi jupyterlab jupytext ipykernel` on the laptop, then `git pull` — to hand-check the evidence notebooks in notebooks/standalone/ there · confirm: `conda run -n evidence python -c "import pandas, openpyxl, jupytext"` exits 0 on the laptop · when that hand-check starts; not a blocker · since 2026-11-24
- [ ] **Owner runs:** `send City emails #1, #3, #6 and #9 to opendata@edmonton.ca, one per issue, from /home/opc/research/edmonton-tax-viz/human_verification/city_send_pack_2026-11-24.md` (#4 after re-reading its Ministerial Order and Calgary sources) — the upstream defects in `docs/DATA_ISSUES.md` count as reported only once sent, and nine issues have had zero contact · confirm: `grep -nE '^\| (1|3|6|9) \|' docs/DATA_ISSUES.md` shows a sent date in each row's status cell · release prep, no hard deadline · since 2026-11-24

### Release order (from the 2026-12-30 triage, `docs/FINDINGS_backlog_triage.md` §3)

T-133 · T-1 · T-5 · T-6 · T-76 · T-150 · T-8 · T-46 · T-3 · T-122 (a) · T-25 · T-131.
Everything else is later. T-145 is dated, not ranked.

- [ ] **T-145. Roll the activity windows forward once 2026 is over.** `docs/RUNBOOK.md` §1 step 4:
  `FIRE_YEARS`, `PERMIT_YEARS` and `PERMIT_YEARS_RECENT` in `main.py`, then `WINDOWS` in
  `web/index.html`, then the construction-price deflator. Code PR. The assessment-roll half of §1
  waits for the City's new roll and rates.

### Portfolio case study (OPEN 2026-12-14)

- [ ] **T-131. Revise the portfolio case study once the written report is ready (Peter, 2026-12-14: "def presentable. it'll just have to be updated once the report is ready").** The case study lives only in the portfolio repo, at `docs/case-studies/edmonton-tax-viz.md` (format: `~/PeterFriedrich.github.io/docs/SIBLINGS.md`). This repo holds no copy. Read portfolio's copy read-only with `git -C ~/PeterFriedrich.github.io show origin/main:docs/case-studies/edmonton-tax-viz.md` (or the `claude/case-study-tax-viz` branch while PR #25 is open). Revise Results from the report, citing `docs/REPORT_CLAIMS.md` rows. Bump `Last reviewed`, then SendMessage `portfolio` the full file or a diff, headed "revision of PeterFriedrich.github.io@<sha>". Status was sent as presentable on 2026-12-14, on top of ee63329.

### Release assurance: the automatic side (OPEN 2026-11-26, Peter)

- [ ] **T-1. A completeness check for the roll (Money-path checks F1; code PR, Peter's call).** Missing accounts never stop the publish: 1% of accounts dropped at random publishes with no signal at all (MILL WOODS PARK −32%), and the top 1% dropped (−42.9% levy) only opens a revenue-delta issue after publishing. `check_roll_year_against_fir.py` reads residential only, by design. Proposal: also band the non-residential and total taxable base against FIR, set on today's residual (`FINDINGS_levy_as_revenue.md` §0.2, +11.2% on levy). Measure the band against the last 10 refreshes before choosing fail vs warn.
  - **Folded in 2026-12-30: T-77, T-100, T-101** (full history in `docs/TODO_archive.md`). Known case: Misericordia, absent until 2026-08-03; #818 (`9977123`, VIRGINIA PARK, $67.5M) has the same shape. After each refresh, re-query that account, its lot (Plan 9926758 Block F) and any new account near 53.5607, −113.4464.
  - `tools/audit_roll_continuity.py` lists parcels missing from the roll: 1,531 / $1.11B on 2026-10-10, baseline `data/roll_continuity_candidates_2026-10-10.csv`. They are candidates, not verdicts: a demolition is permanent too, and no transient gap appeared between 08-30 and 10-10. Pass a fresh `--cache-dir`, don't widen `--tolerance-m`, and never drop the parcels.
  - **Peter's call (was T-101):** also run it in `refresh.yml`? It would flag a departure, which nothing does today, but one run can't tell a dropout from a demolition. If built: warn only, exit 0, before the commit step.
- [ ] **T-3. `verify-smoke.js` zero-readout check can red a correct page (Money-path checks F3; latent; code PR).** UNIVERSITY OF ALBERTA FARM's `rev_frac_exempt` is 0.999997; when it rounds to 1.0 the tooltip's low endpoint is a true computed `$0`, and the check (which only blanks zero *properties*) stops the publish on both builds. Seen under two mutations, not on real data.
- [ ] **T-4. Decide whether to use the GitHub wiki for reader docs (Peter's call).** Checked 2026-11-26: the wiki is enabled on this public repo and has no pages (`.wiki.git` does not exist yet). Before choosing it: a wiki is a separate git repo with no PRs and no CI, so `check_doc_citations.py` and the other doc guards can't see it, and pages drift from `docs/` with nothing to notice (this project's standing failure mode). Who may edit is a repo setting; check it before the first page. Options: (a) wiki pages generated one-way from repo docs by a script; (b) keep reader docs in `docs/` or on the Pages site and give the wiki one page of links; (c) turn the wiki off. Candidates for reader pages: `MONEY_PATH_CHECKS.md` once it exists, and the checks page.

### Change over time before first release (OPEN 2026-11-23, Peter: do after the verification discussion)

- [ ] **T-5. Hide the public Change over time lens for the first release, then bring it back.** The math is sound. It measures share of the assessment base, so it reads as decline: 295 of the 360 neighbourhoods it rates lost share since 2012 (median -1.7%/yr). The Methods page does not explain it. Restoring it needs that section and a human check.
- [ ] **T-6. Add a visible note for Virginia Park (#818).** Account `9977123` ($67.5M) is absent from the City's roll, and the hood's value reads $164.7M in 2023 and $113.7M in 2026. Hiding the lens does not remove this from the hood panel's history chart.

### Levy-as-revenue audit follow-ons (OPEN 2026-11-10, docs/FINDINGS_levy_as_revenue.md)

Fable 5.2 ran `docs/FABLE_AUDIT_levy_as_revenue.md`. No level is UNSOUND. The
model reads **+$282.0M, +11.2%** over the levy the City filed for 2026.
"Blocks" below is the audit's recommendation; the decision is Peter's.

- [ ] **T-8. `dev_grid.json` is not pinned.** It is columnar and read by
  `columns.indexOf` like the value grids, so a dropped column hides its
  Development layer on a green publish. Needs its own pinned list (different
  schema). Found by `/code-review` on the grid pin, pre-existing.
- [ ] **T-9. Decide, not blocking: 15 caveat-only hoods are drawn solid at the
  levied endpoint**, the one FIR says is too high ($40.0M). Spruce Avenue
  ranks 6 and would be 15; Central McDougall ranks 7 and would be 48. This is
  DECISIONS 2026-08-16 working as designed (both endpoints sit near the colour
  clamp). Re-open only if the top ten should not show them at full height.
- [ ] **T-11. Docs: `docs/FINDINGS_exempt_institutional.md` still calls on-roll
  institutional land "taxed" and "taxable"** in its method and tables; the
  2026-08-07 correction fixed the opening sentence only. FIR contradicts it
  for about $8.7B.
- [ ] **T-12. PROPOSAL (separate PR): the FIR row in `03_assumptions.py`, per class,
  alarming on the non-residential residual** (roll − FIR − candidate-zoned;
  today $0.294B, 0.66% of base), printing the FIR vintage, holding when roll
  year ≠ FIR year. Not one total: the two residential classes gained $1.24B in
  ten weeks against a fixed FIR figure, so a total drifts up all year. The
  monthly evidence recheck already catches a year drift; this row would tie
  the *served* levy to FIR. Findings §6. Changes a verified notebook, so
  propose first.
  - **Folded in 2026-12-30: T-20** (size ASSUMPTIONS A9 per neighbourhood in the same notebook: arterials are over half the road in 49 published neighbourhoods, `docs/FINDINGS_roads_release.md` §5) **and T-99** (the FIR anchor, since audited in `docs/FINDINGS_levy_as_revenue.md`). Still unknown from T-99: whether the City apportions where we bill 100% of assessed value.
- No action proposed: the 46 unflagged hoods at 10–25% exempt-candidate
  ($34.6M). Lowering the gate to 0.10 would flag 67 of 358 hoods and dilute
  the flag; the sized sentence above covers them. The apartment gap (≈$33.4M)
  cannot be located without exemption data, and part of it is in-year growth.

### Roads release audit follow-ons (OPEN 2026-11-10, docs/FINDINGS_roads_release.md)

Fable 5.2 ran `docs/FABLE_AUDIT_roads_release.md`. No level is UNSOUND and no
shipped roads number is wrong, so **nothing here blocks the release**. Each
item says whether it is worth settling first.

- [ ] **T-13. PROPOSAL (Peter): canonicalise comma-name keys through `NAME_CORRECTIONS`
  before the `PERMIT_NAME_CORRECTIONS` lookup** (from #790's review). Split the
  permit name on commas, map each part through the shared aliases, rejoin, and
  look that up against keys canonicalised the same way. Targets stay
  hand-enumerated, so this is not the prefix/keyword matching DECISIONS
  2026-06-29 bans. **Measured 2026-11-10 on the live feed:** it changes the
  resolution of 0 of the 93 distinct comma names, and none of the 10 comma keys
  collide. It would have caught the CHAPPELLE respelling by itself.
  ⚠️ **It is narrow.** It covers only a part the City respells to or from an
  alias that `NAME_CORRECTIONS` already holds, and only 2 of the 10 keys have
  such a part (`CHAPPELLE AREA`, `LEWIS FARMS INDUSTRIAL`). It misses
  `HERITAGE VALLEY AREA` → `HERITAGE VALLEY`, any new alias, and every other
  key. The unmatched-name baseline guard (built S243) catches all of those.
  **Recommendation:** build the guard first. This change is optional hardening
  on top, and the #790 second key already covers today's case. A `src/`
  change: a PR for Peter, plus a test that a respelled-alias variant resolves.
- [ ] **T-16. Not watched: unit growth under a baselined straddler name.** The
  permit-name guard (#793) watches the SET of unmatched names, so new permits
  filed under one of the 14 known comma names (e.g. a big one under
  `HOLLICK-KENYON, …`) leave a hood reading low with no signal. Possible fix:
  store per-name units in `permits_not_in_boundaries` and flag growth above a
  tolerance. Size it first: how often do new permits still arrive under comma
  names? From #793's review. Does not block.
- [ ] **T-17. Does not block: say that leaving out arterials raises the Ratio
  reading most downtown and on commercial and industrial land, or accept.**
  Median 1.68× on 117 non-residential neighbourhoods against 1.22× on 223
  residential; Downtown 2.8×; 5 of the top 20 change. No served number moves.
  Findings §5.
- [ ] **T-19. Does not block: the three Services maps are one picture** (cost maps
  identical to 2.6×10⁻⁶ of range). Accept, or say so in one clause.
  Findings §2.
- The S202 set-aside boundary split (5 published neighbourhoods above 5%,
  ARGYLL +9.2%) is carried under its own item, unchanged.

- [ ] **T-153. The roads notebook says the City's road file has only length and
  class; it also has pavement type and thickness.** `notebooks/exploration/05_roads_cost_ideal_vs_ours.py`
  §1 says "length and functional class and nothing else", and the gaps table
  repeats it. `9j8t-zm52` carries `surface_layer_type` and
  `surface_layer_thickness`; type is filled for 2,127 of 3,670 km (58%) of City
  collector and local road (`data/raw/roads.geojson`, 2026-12-31, before the
  neighbourhood clip). Fix the wording, note the columns in `data/DATA.md`, then
  decide whether they explain any cost variation. Owner: report session. No
  served number moves.

### GTFS Calendar Dates follow-on (refresh RED 2026-10-05, ✅ GREEN again 2026-10-08)
- ✅ `f2sy-bth7` was reloaded full by the City (13,551 rows, re-measured 2026-10-10);
  the 10-08 dispatched refresh (run 37846984412) published. `DATA_ISSUES.md` §8 is
  RESOLVED UPSTREAM. Since S216 a 0-row source fails at "Download source data" by name.
- [ ] **T-148. GTFS fallback, Peter decides:** whether to add a fallback to ETS's own zip (`calendar_dates.txt`,
  identical service_ids) when the Socrata table is empty. New download source + CI
  behaviour change, so it needs Peter's OK before it's built.

### Services/Development panel follow-ons (OPEN 2026-10-05 S215, `docs/FINDINGS_services_ranks_dev_zerofill.md`)
- ✅ **F1 fixed S216:** comment corrected; `CHAPPELLE AREA, HERITAGE VALLEY AREA`
  → CHAPPELLE in `PERMIT_NAME_CORRECTIONS` (8 of 8 geocoded rows in Chappelle;
  8 permits / 28 units). River Valley Glenora's false industrial "none" (full) stays
  with the open 14-name decision.
- [ ] **T-149. F2 (full build):** the water panel prints "$0 … 352nd highest of 406 … a
  utility charge paid to EPCOR" for 43 industrial/commercial hoods that the
  residential-only model does not cover. Null out-of-scope, or change the panel
  wording (Peter).

### README + licence follow-ons (OPEN 2026-10-05 S215, `docs/FINDINGS_readme_claims.md`)
- ✅ **F1 fixed S216:** ~448,000 → ~440,000; the issue/notebook counts became a
  pointer to `docs/DATA_ISSUES.md`, which cannot drift.
- [ ] **T-151. F2:** the school-coverage bullet under "defects in Edmonton's published open
  data" follows Peter's issue-5 decision (withdraw → drop; narrow → reframe).
- [ ] **T-150. F3 (licensing, Peter; before release):** `output/historical_roll_gaps.json`,
  `web/notebooks/`, `web/verified/` (and `notebooks/` prose) are in no LICENSE
  carve-out, so they are MIT by default. Add them to carve-out 2 (data) /
  carve-out 1 (prose) and to the README table.

### Light-mode audit follow-ons (OPEN 2026-10-09 S221, `docs/FINDINGS_light_mode.md`)
- ✅ **F1 fixed S222:** `getTooltip` clears deck.gl's inline background/colour/padding so `.tip`
  applies, in both themes. Guard: `verify-smoke.js` C12 (deploy gate, both themes), red on
  the unfixed build in dark and light.
- ✅ **F2 fixed S234 (Peter: drop the row below the title):** `syncControlsTop` measures whether
  `#views` reaches the title, mill rates or search/? buttons, and drops `#controls` under them
  if so (no fixed band). `syncTemporalPos` clears any control row in its column.
- [ ] **T-128. LRT station rings: #933 review leftovers (legend, verify, fetch retry)**
  **S289 (branch `feat/lrt-line-colours`):** Peter's redesign: rings in their line's colour (City
  colours), a faint line-coloured track under them, shared stations neutral, future stations a light
  tint of their line, and a legend row (DECISIONS 2026-12-05). This supersedes the S287 "whole other
  colour" item below. It also fixes the red `verify-theme` on master ("every themed colour is drawn":
  `255,255,255,240; 0,0,0,170`): the rings were drawn, but at alpha × fade, which the check's exact
  match never sees, so it was also blind to a ring stuck on its dark colour. Colours are now declared
  as drawn, and the height state ticks `future=1`. S290: dark-theme Valley lifted to `#46A660`
  (Peter, option C). **#946 merged 2026-12-05 19:07 UTC.**
  **Trial closed S294: ring kept** (Peter, from renders); the `&marker=cell` code and hash key are
  deleted (DECISIONS 2026-12-05).
  (Peter, S284 "tough on our resolution"; S285 settled the size and brightness.) The rings are
  now sized on the ground (100 m radius, 3 px floor, 13 px cap) so they shrink as you zoom out,
  and the open ring draws at 70% strength (DECISIONS 2026-12-04). S285 also thinned the lines (open 1.25 px, future 1 px) and added a "Show
  stations on the map" checkbox (`rings=0`); further tuning is Peter's call. S296: `verify-lrt-rings.js` pins the gates (11 cases: height, floor area, room,
  infill; lrt/lrt800; future; `rings=0`, its share link and ticking it back; legend keys; six
  mutants each red it). Its two review nits are fixed (S298): `ensureLrtStations` rebuilds on
  `lrtRingsDrawn()`, and the legend keys wait for the station data (a stations-404 case pins it). Still open from the
  #933 review: a failed fetch never retries. All ten sibling fetches share that design ("missing
  file => no layer"), so a retry is one change across them, and must not refetch a 404 on every
  rebuild; Peter's call whether it is worth it. The legend part is half done (S295
  check): `lrtLegendRow` names the line colours and Shared, but nothing keys the future-station
  tint or the track (Peter's wording call, a COPY_DECISIONS row).
  **S297 (#963, merged 2026-12-08):** zoomed out, rings and track fade to a faint outline (Peter:
  "too thick on zoom out ... I just need a faint outline"). Ring strokes and the track are sized in
  metres, capped at their old pixel widths, so z13+ is unchanged; below z13 the track floors at
  0.75 px, the ring stroke at 0.5 px, the halo at 0; ring radius floor 3 → 2 px. Colours untouched.
  The Services-view transit lines (`lrtLinesLayer`, 2 px) were NOT changed; Peter's call.
  S299: Peter on the fade, "I like it for now" (2026-12-11).
- [ ] **T-127. Decide whether a long re-snap to the main road network should count as walk**
  (Peter, S283: "we could think about the cost some other time"). Since T-126 a property by an
  unjoined road fragment re-snaps to the main network and the straight-line hop counts as walk:
  +11 m median, +150 m max over 331 properties (2026-12-04). Options when this comes up: leave it;
  cap the hop and emit `null` past it; or flag those cells. Small (≤ 25 cells), so not urgent.
- ✅ **F4 fixed S222:** `themed()` throws on a missing or mis-sized light value (the page dies at
  load, so smoke goes red), and `test_every_themed_colour_has_a_light_value` checks every call
  has two same-length arrays. RIVER, ARTERIAL and HOVER mutants each red the pytest; the HOVER
  mutant now crashes smoke too.
- ✅ **F5 fixed S234 (Peter: outline, both themes):** 1px inset `--border-strong` on `#revmix`
  swatches and the panel's `.mixbar` segments.
- ✅ **F6 fixed S222:** `color-scheme: only dark` on `:root`, `only light` in both light blocks;
  under emulated forced dark the stored-light chrome stays light.
- ✅ **F7 fixed S222:** `applyTheme` calls `syncPinnedPanel()`; an open revenue-mix panel matches a
  fresh open after the switch (two hoods with theme-dependent swatches).
- ✅ **F8 fixed S222:** `print-color-adjust: exact` on `#legend .bar` and `.sw`; checked in a `page.pdf()`.
- ✅ **F9 fixed S234 (Peter: yes):** `applyTheme` restores Glow on the way back to dark unless the
  reader picked a ramp in light. Guard: `verify-theme.js`, two "reader:" checks.
- ✅ **F10 + F12 fixed S222** except the badge comment, which waits on F3: ARCHITECTURE tier table,
  UI.md `THEMES` lines, the `#title-p` and guide comments, "plain landmarks".

### Alpha-build notice on the specialist build (OPEN 2026-10-10 S227, Peter's ask; not scoped yet)
- [ ] **T-25. Anyone who lands on the specialist (full) build gets a pop-up on arrival.** Peter's wording:
  "you've been linked to the alpha build, experimental lenses intended for development or
  specialist use only". Full build only; the public build shows nothing. Peter called it a
  tooltip and described a pop-up "in their face", so build it as a notice over the map.
  Settled by Peter 2026-10-10: it shows on **every visit**, it closes with an **X**, and it
  must be practically impossible to miss. At build time, first ask a research round whether
  the notice has legal or other implications (wording, disclaimers).
  Reader-facing copy, so it gets a row in `docs/COPY_DECISIONS.md`. Web change: Peter merges.

### Social sharing (OPEN 2026-11-30 S266, Peter's ask; not scoped yet)
- [ ] **T-122. Make views shareable on social media: a link to a combo, an image of a
  view, and a preview that pops up with the right thing.** Peter: "I want people to be
  able to extract views and links to combos and stuff, with relevant things popping up."
  **What exists:** Copy link (`#share`, since 2026-10-01) already copies a hash link to
  the view and its options (`docs/CONTROLS_MATRIX.md` §8, guarded by
  `verify-url-state.js`). **What's missing**, as three separable pieces:
  - **(a) Link previews.** `web/index.html` has no `og:`/`twitter:` meta tags, so a
    pasted link unfurls as bare text. ⚠️ Crawlers don't run JS and drop the `#hash`, so
    one static tag set gives every link the same card. A card per view would need
    static pages per view (e.g. `/v/<view>.html`, made by `build_site.py`, each with
    its own `og:image` and redirecting to the hash link). That changes the build, so
    propose it first.
  - **(b) Extract a view as an image.** A "Save image" next to Copy link: deck canvas
    plus title, legend and source line, so a screenshot posted alone still says what
    it shows and where it came from. The canvas needs `preserveDrawingBuffer` or a
    redraw-then-read, and the basemap tiles must allow CORS. Measure both first.
  - **(c) "Relevant things popping up"**, Peter to confirm which is meant: the shared
    link opening with a neighbourhood selected and its panel open, and/or the camera
    framed on it. Both are **excluded from the URL by decision** (DECISIONS 2026-09-28
    and §8's "possible level 3"), so this reopens that row: ask, don't assume.
  - **(d) Places to share it.** Today the only route is Copy link. On phones,
    `navigator.share` opens the system share sheet (every installed app, no list to
    maintain). On desktop, share buttons are plain intent URLs (Bluesky, Reddit, X,
    Facebook, LinkedIn, email), with no third-party scripts. Which platforms is Peter's
    call. Each one unfurls through (a), so build (a) first or the buttons share bare text.
  - The link format is frozen (§8 "a shared link is a contract"). New keys add to it,
    never rename. T-54's audit of the hash is still owed and reads the same code.
  - Reader-facing copy (card titles and descriptions, button label) gets a row in
    `docs/COPY_DECISIONS.md`. Web change: Peter merges.

### Permitted scale near LRT (OPEN 2026-11-30 S266, Peter's ask; step 1 done)
- [ ] **T-123. Show which LRT station areas are underzoned: what the zoning permits within
  a walk of each station, dev build first.** Peter: "the main thing we want is the
  corridors that are underzoned." A first look (S266, scratch, cell-centre zone, 600 m
  network walk from the 33 stations): the Valley Line SE mature stops (Avonmore 98%,
  Holyrood 89%, Strathearn 78%, Grey Nuns 72%, Bonnie Doon 69%) plus McKernan Belgravia
  and Southgate are mostly small-scale residential; north and downtown stations are not.
  Small cell counts (1–40 per station); not a published number. Steps:
  1. ✅ **Permitted limits per zone code** (`data/zone_permitted_scale.json`, DATA.md §22):
     10 standard zones, 97.3% of res + com + mix area.
  2. ✅ **Pipeline** (S267, PR open): `value_grid.json` gains `permitted_h_m`,
     `permitted_far`, `scale_known_frac` and `built_far`, weighted by lot area
     (DATA.md §22, DECISIONS 2026-11-30). A missing or unreadable modifier WARNs
     every run. Local run on stale raw data: only 550 cells within 600 m of a
     station, 310 with known scale. ✅ The four are pinned for `value_grid.json` in
     `check_served_columns` (S269; the pin is per grid now, DECISIONS 2026-11-30).
  3. ✅ **Dev-build mode** (in Uses). **Built S270, merged S271 (#894, 2026-12-01), deployed**;
     `verify-height.js` (36 checks), DECISIONS 2026-12-01, COPY_DECISIONS BH1. First read:
     249 of the 546 cells within 600 m are grey (DC/special areas near stations), so
     step 4's ranking must carry the known share. Plan locked S269 (Peter picked all three
     recommended options; DECISIONS rows land with the PR, citing its tests):
     - A `#usesmode` toggle in Uses, *Land use* / *Permitted height*, following the
       `#devmode` pattern: an internal view (like `infill`) with the Uses button kept
       active. Full-only comes free (Uses is full-only).
     - A flat 100 m grid from `value_grid.json` only (the scale columns are not in the
       50 m grid); pinned to `CELLS.cellGlass` as Infill is.
     - **Colour: six stepped classes** on the bylaw steps, ≤10 · ≤12 · ≤16 · ≤23 · ≤45 ·
       >45 m, sampled from the chosen palette. Served cells cluster at 10/12/16/23 m
       with a tail to 85 m, so a continuous ramp would spend its range on the tail.
     - **Grey where `scale_known_frac` < 0.5 or null** (~1,140 partial + ~8,600 none).
       A NEW grey, guarded distinct from `SET_ASIDE_COLOR` and `GLASS_PLANE_COLOR` in
       `tests/test_set_aside_colour.py`.
     - **Walk filter: LRT 600 m AND a new LRT 800 m band** in Uses; the school band
       stays Infill-only and Infill is unchanged. This amends DECISIONS 2026-08-26
       (amenity filter Infill-only; `verify-amenity.js` asserts it) — mark that row.
     - ⚠️ **Open (Peter's call): no readout on a phone.** Hover is per cell and touch has
       no hover, and a tapped cell names no hood, so `temporalClick` only closes the peek
       card: on a phone no height can be read anywhere. Found by `/code-review` on #894;
       CONTROLS_MATRIX §4 records "no touch readout" but no decision does. Options: a
       small cell card on tap (the Services lesson: the card is a phone's only readout),
       or decide it stays full-build/desktop-only and add a DECISIONS row.
       Note `AMENITY_BANDS` holds one LRT value today.
     - Tooltip: permitted height, permitted FAR (or "no FAR limit"), known share,
       built FAR. Blurb via a new COPY_DECISIONS row (B8 shape) before the copy ships.
     - A verify script: coloured / grey / in-band counts re-derived from the raw
       columns (the `verify-amenity.js` pattern); URL state (`view=uses&mode=height`).
     - Touch points in `web/index.html`: `applyView`, `syncAmenityControls`,
       `amenityInBand`, `buildLayers` (uses ~4736), tooltip (~6446/6549),
       `refreshLegend` (`usesLegendCats`), blurb dispatch (~1647), URL write/read
       (~8284/8386), CONTROLS_MATRIX §2/§4.
     - Then, separately (CI change, own plan): the weekly issue for a new zone code or
       modifier (the `check_permit_names` pattern).
     - ✅ **Count stations under construction** (S272, `feat/future-lrt-stations`): a
       modifier under the LRT bands reads `dist_lrt_future_m` (19 hand-kept stations,
       DATA.md §23, DECISIONS 2026-12-01). It moves with the bands in step 3b.
  3b. **Plan agreed S272: move to Development, go public, add floor area and Room to
     build.** Peter confirmed in S272; his words are quoted in the report session's
     message. One PR each, full build first:
     - ✅ **P1 move** (S274, PR `feat/height-to-development`; DECISIONS 2026-12-02): `#devmode` = Housing built · Permitted height · Infill; `#usesmode` is
       deleted (Uses is land use only again). The internal view stays `height`, so the
       bands and state carry over. URL `view=development&mode=height`; old
       `view=uses&mode=height` links forward. Amends DECISIONS 2026-12-01 (Uses
       placement) on placement only. Peter: "may need to wrangle button order etc."
     - ✅ **P2 data** (S275, PR `feat/permitted-far-any`; DECISIONS 2026-12-02). Built as
       planned below. Coverage RS 45% / RSF 55% / RSM 60%; storeys 3 / 3 / RSM h12 3, h14 4,
       so envelopes 1.35 / 1.65 / 1.8 / 2.4. ⚠️ **OPEN — revise when the City's rationale
       lands:** RSM's Purpose says "up to 3 or 4 Storeys" and names no modifier, so
       h12 = 3 / h14 = 4 is OUR READING (ASSUMPTIONS B10). Requested 2026-12-02 from
       `civic-docs-index` (queued `wanted` in its WANTED.md, laptop download, no date):
       eSCRIBE 248232 "Zoning Bylaw 20001 - Mark-up and Rationale" (2025-02-03, first)
       and 189695 "UPE01636 Zoning Bylaw Renewal Report 6 - Draft Zoning Bylaw". That
       session messages the text path when ingested. If they say otherwise, edit RSM's
       `storeys`, `envelope_source`, the literal in
       `test_envelope_far_is_coverage_times_bylaw_storeys`, ASSUMPTIONS B10 and DATA.md §22.
       Original plan:
       **P2 data:** `zone_permitted_scale.json` gains `max_site_coverage` and `storeys`
       (from bylaw wording, never height ÷ 3 m). `envelope_far` = coverage × storeys only
       where `max_far` is `no_limit`; new 100 m columns `permitted_far_any` and
       `far_est_frac`. `permitted_far` keeps its meaning. Overturns the 2026-11-30 row's
       "for small-scale land the comparable limit is height" clause (Peter: "yes i'll
       take the recommendations"); the estimate is always labelled as one.
     - ✅ **P3 Permitted floor area mode** (S276–S277, PR #915 merged; DECISIONS 2026-12-02). Verified on the refreshed grid (height 67/67, url-state 340/340); class steps held against the real distribution; Peter chose floor area first, approved BF1 and the CG cap in the blurb (DECISIONS 2026-12-02). Design: same internal view `height`, `state.scale` = `floorarea`|`height`, bands shared; classes ≤1.5 · ≤2 · ≤2.5 · ≤3.5 · ≤5 · >5; copy row BF1 (proposed). The CG 2.0 cap went in the blurb, not the tooltip (no per-cell zone breakdown). Original plan: Plain words, FAR in brackets. Peter: "if we can
       state far as floor area, we could actually put it first", so the order (floor area
       or height first) is decided with a render. CG at total 3.5, the 2.0 residential
       cap in the tooltip. New COPY_DECISIONS row.
     - **P4 Room to build** — ✅ **lens built S280, PR #924 merged; wording locked S281**
       (button after Permitted floor area; `state.scale = "room"`; copy row BRB1: title,
       "Not known" and button place locked from renders S281, tooltip's estimate and grey lines still PROPOSED; `verify-height.js` +24 checks (91 total) incl. the lens row at 390 px).
       Re-measured on the 2026-12-03 grid with `built_far_known`: median 19%, p95 34%,
       20 cells over 100% (2 within 600 m); city 32/24/20/21/4/0.1%, 600 m 44/22/13/7/13/0.7%;
       538 cells change class vs `built_far`, 11 go grey (no floor area on the known land).
       Plan as locked:
       **plan locked S278** (Peter: "yeah this is all fine for now";
       DECISIONS 2026-12-03). Measured on the 2026-12-02 grid: built ÷ permitted median 19%,
       p95 34%, 22 cells over 100% (2 within 600 m); 81% of cells sit on one estimated
       envelope (1.35 or 1.65), so city-wide the lens mostly redraws built FAR (Spearman
       0.94; 0.82 within 600 m) and its information is near stations. Two PRs:
       (a) ✅ data: `built_far_known` (PR #917 merged, `aa94f24`); ⚠️ NOT yet in the
       grid: the refresh that would add it failed (T-124). (b) the lens, after
       that refresh: `built_far_known ÷ permitted_far_any`; classes ≤15 · ≤20 · ≤25 ·
       ≤35 · ≤100 · >100% (city 32/24/20/20/4/0.1%, 600 m 45/22/11/9/13/0.7%); grey =
       floor area's rule + null `built_far_known`; legend "% of permitted floor area
       built"; tooltip "Built 0.24 of 1.35 permitted (18%)" + the estimate line when
       `far_est_frac` > 0; blurb (new COPY_DECISIONS row): "Each 100 m cell's built
       floor area as a share of what its zoning permits. A low share means more room to
       build. In small-scale residential zones the permitted figure is our estimate from
       site coverage and storeys; setbacks usually allow less, so the room shown is the
       most it could be." **`#devmode` WRAPS to two lines** (Peter, S279: "wraps to two lines"),
       not a select: the app has no `<select>` anywhere and every picker is a button row;
       `#views`/`#metric-row`/`#revcut`/`#moneymode` already wrap on small screens
       (`web/styles.css` `flex-wrap: wrap`). All five lenses stay visible, and the 7
       verify scripts that click `#devmode button` don't change; the band rows move down
       ~24 px when it wraps. Build it with the lens; its DECISIONS row (amending the
       2026-12-03 row's "becoming a select") lands in that PR with a verify check that
       all five buttons are visible and clickable at phone width.
       Original plan: built_far ÷ permitted_far_any. Grey when built_far is null
       (never 0%), over 100% its own class, RS/RSF shown and marked estimated
       ("setbacks usually allow less"). Last because it is the hardest, not a lower
       priority (Peter).
     - **P5 public promotion**, one mode per PR (the spirit of DECISIONS 2026-07-28 "one
       at a time"). Infill stays full-only. Each brings its blurb under
       `verify-blurbs.js` and the B8/BD1 shape (one caveat; BH1 has two and sits at
       398/400), and the grey reads "not covered by the data". The phone fit of 4–5
       buttons can't be measured on this box (no web fonts): a select past 3 buttons,
       or a render on Peter's device.
  4. ✅ **Station ranking** (S282; DECISIONS 2026-12-04): two lists, underzoned and
     underbuilt, one station per cell, in `docs/FINDINGS_station_room.md` from
     `scripts/station_room_rank.py --write`. On the 2026-12-02 grid: 12 stations ranked
     on floor area, 11 on room; 19 not ranked (downtown and Davies have 0–1 known cells). Not published;
     an app panel or report use is a later call.

### A data graph for each lens (OPEN 2026-10-17 S233, Peter's ask; not scoped yet)
- [ ] **T-26. One graph per lens whose nodes are its sources, pipeline steps and joins**
  (source dataset → `load_*` → clean/classify → spatial join or key join →
  aggregate → served column). Peter: "it may just be notebooks, but maybe
  something more". The prose already exists: the per-lens "Also in the flow"
  paragraphs in `docs/ARCHITECTURE.md`, plus `notebooks/verified/` (money and
  roads only so far). Open questions for scoping: hand-drawn or generated from
  the code (a generated graph can't drift, a drawn one will); where it lives
  (verified notebooks, docs, or the Data & Methods pod); whether joins show
  their match/drop counts, which would make the graph a check, not just a
  picture. Propose first: likely a new tool or output.

### Map labels and reference layer follow-ons (OPEN 2026-10-13 S229)

- [ ] **T-27. Low priority: the overlay over-covers when the data beats the map's
  first `idle`.** Served from localhost with no delay, the basemap gate is the
  late one and the overlay stays about 0.5 s after the prisms are up
  (`DECISIONS.md` 2026-10-13). Not seen on a real network. Re-measure first.

### Harness research follow-ons (OPEN 2026-10-12 S228, Peter's ask; all three propose-first)
Source: two Claude web reports evaluated 2026-10-12, kept outside the repo at
`/home/opc/research/claude-code/` (`harness_engineering_data_projects_reply_2026-10-12.md`,
`harness_research_reply_2026-10-12.md`). The same list went to the `template` session, which
owns `scripts/handoff_gap.py`. Its reply (2026-10-12): it takes item 1 and builds it, and adds
items 2 and 3 to its CLAUDE.md skeleton as Code Style lines (its TODO G and H, template PR 23).
- [ ] **T-28. 1. Show open automated-check issues at session start.** Today a session sees them only
  by running `gh issue list` (CLAUDE.md "Session Management"). The SessionStart hook cannot
  wait on the network, so it must read a cached list. If it lands, shorten that CLAUDE.md
  paragraph. **Do not build it here:** the template session is building it as a separate
  script (its TODO H) and asked this project to hand-port it when it lands, so no second fork.
- ✅ **2. One wrong-data fixture per guard — measured 2026-10-12 (S228): already in place, nothing to build.**
  The item's premise was wrong. All 13 `scripts/check_*.py` guards, `vintage_report.py` and
  `recheck_evidence_notebooks.py` have tests that drive a failing path (crude keyword count,
  7 to 41 per guard), and `docs/FINDINGS_vacuous_guards.md` (2026-09-07) falsified the guards
  that existed then. The two that have never fired in production were run end to end on the
  real served file from the scratchpad: revenue-delta flags one neighbourhood doubled and is
  silent on the unmutated control; colour-clamp flags all four metrics with values scaled 1.5x
  under unchanged clamps, and exits 7 with one clamp changed under an unchanged legend.
  - [ ] Left over, low priority: `check_decisions_log.py`, `check_suite_share.py` and
    `recheck_evidence_notebooks.py` were added after the 2026-09-07 audit and have not had the
    same end-to-end run. Each has failing-path tests.

### Smoke gate reads no panel text (OPEN 2026-10-05 S215, `docs/FINDINGS_s187_remedies.md` F1)
- ✅ **F1 fixed S216:** §C now runs the same scan over the Ratio, Services (every
  offered driver) and revenue-mix panels; +3 s per build; three panel mutants each
  red by name on both builds. History and Development panels are not covered
  (they read other files). Only O1 below is still open.
- `verify-smoke.js` §C's zero-token sweep covers `viewTooltip` only. A mutant
  open-coding `"$" + Math.round()` in the Services panel printed "$0 / acre / yr"
  over $0.436 on the public build and every check stayed green. Proposal: run
  the same NaN-substitution scan on `#temporal-read` after `openTemporal` per
  hood per view. Measure the runtime first; CI-adjacent, so Peter decides.
- [ ] **T-152. O1:** one retry of ❓ notebooks in `recheck_evidence_notebooks.py` before the
  monthly report (a transient empty 200 from budget.edmonton.ca produced a ❓
  on 2026-10-05).

### Services cost lens audit — ✅ all 4 calls made 2026-09-07; ⚠️ FOLLOW-ONS BELOW STILL OPEN (opened 2026-09-05 S142)

The ledger's #1 candidate ran: `docs/FABLE_AUDIT_services_cost_lens.md` (brief)
→ `docs/FINDINGS_services_cost_lens_verdict.md` (verdicts). **1× UNSOUND, 5×
CONDITIONAL, 1× SOUND.** The UNSOUND one is **decided and executed**; the three
below are still calls, not tasks.
⚠️ **UPDATE 2026-09-07: ALL FOUR ARE NOW MADE.** The composite was retired
(09-05), the rate re-scoped and the blurb's wrong-base sentence deleted with it
(09-06), and the break-even tension recorded as deliberate (09-07).
⚠️ **The audit itself was wrong in three places**, all caught by re-measuring
rather than by executing what it said — see the last item. **Worth carrying: an
audit's findings are claims to reproduce, not a task list.**

- [ ] **T-33. ⚠️ OBSERVED MONEY SAYS THE $50/m/yr IS A FLOOR — measured 2026-09-03,
  no value changed.** `docs/FINDINGS_nrp_reconstruction_cross_check.md`. The
  Neighbourhood Renewal Program **does** publish per-neighbourhood spend and it
  was already in `data/capital_budget.csv`; **14 full-reconstruction profiles
  covering ~24 neighbourhoods run $3,151/road-m aggregate (median $3,528)
  against the City's published $1,900/m renew-and-replace** — 10 of 14 above the
  published rate, 6 above twice it.
  **This is the first time the roads model has been checked against dollars
  rather than against another published unit rate off the same page.**
  - ⚠️ **NOT actionable as a rate yet, and do not re-pin anything on it.** Two
    biases of opposite sign: the numerator bundles alleys/sidewalks/lighting/
    drainage with no sub-asset detail published (alley-only profiles alone run
    $521/road-m), while cycle-boundary tails and sub-area projects understate
    others. ⚠️ **The three cheapest profiles are the three that read as
    partial** — the flattering evidence is the least trustworthy.
  - ⚠️ **A first run of this overstated every $/m by ~16%** by taking hood acres
    from the served GeoJSON, which carries a setback + simplification. That is
    `FINDINGS_utility_validation.md` §4's documented gotcha, walked into anyway.
    **Any hood total needs `load_boundaries()` full-res `area_acres`.**
  - **It compounds with the open 25-vs-50 life question rather than offsetting
    it** — both push the same direction. `roadway_om_renewal.sensitivity`
    already calls $50 "a mild lower bound"; this is a third, larger reason.
  - **Unblocking it needs one thing:** a published sub-asset decomposition of an
    NRP reconstruction (§4.2 of the send-back brief, sent by 2026-09-10 — reply pending). Nothing in the
    profile listing or the API carries it.
  - ⚠️ **Touches the LIFECYCLE basis only** — nothing here spoke to the
    $12-vs-operating gap above, which was closed on 2026-09-06 by re-scoping the
    operating rate to $9.32/m/yr. **This finding is unaffected**: both bases now
    read as floors, for independent reasons.
  - ⚠️ **2026-12-31: a cost split now exists, and "floor" is not supported by
    these budgets alone.** A 2026 City slide splits Neighbourhood/Alley Renewal
    into Roads 47%, Concrete 30%, other 23%. On the 2026-10-04 figures ($3,139/m,
    median $3,488/m), roads alone are 0.78× / 0.86× the $1,900/m; with all
    concrete, 1.27× / 1.41×. The sign turns on how much of the concrete is curb,
    which no source states. The split is program-wide, not rebuild-only, so it
    doesn't show $50 is too high either; the rate stays. **Peter agreed the
    rewording 2026-12-31:** `REPORT_CLAIMS.md` R10 now, by the report session.
    Held until the industry-source round is in, so each is edited once:
    `roads_lifecycle_rate.py` §8 and its `.ipynb`, `SPEC_cost_gaps.md` §3.1,
    `FINDINGS_road_life_crossread.md` and `FINDINGS_roadway_implied_life.md`
    (the 1.66× lines), the `floor` note in `data/city_unit_costs.json`, and
    `notebooks/exploration/05_roads_cost_ideal_vs_ours.py` and its `.ipynb` (§4
    effect, §8, and the closing table's lifecycle and check-against-money rows).
    Evidence, outside the repo:
    `/home/opc/research/edmonton-tax-viz/road_cost/road_prices_eval_2026-12-31.md`.

- [ ] **T-34. PETER'S CALL — road-per-dwelling is a good DIAGNOSTIC and a bad MAP.**
  Measured 2026-09-03 on a fresh pull:
  `docs/FINDINGS_road_per_dwelling.md`. It discriminates ~1.8× better than the
  shipped `road_m_per_acre` (p90/p10 2.8× vs 1.6×) and orders hoods exactly as
  built form predicts — Garneau 1.09 m/dwelling, Laurier Heights 18.52.
  ⚠️ **But road supply per acre is nearly flat across residential Edmonton (3.1×
  total range, r = −0.10 with density), so the ratio varies almost entirely
  because the DENOMINATOR does — density explains ~79% of it (log r = −0.888).
  A road-per-dwelling map would re-plot dwelling density under a cost-sounding
  name**, which is the objection that made the franchise lenses columns-only on
  2026-07-07. The decision needed is whether that is acceptable; the residual
  ~21% is real road-supply variation and the rank order does change (Spearman
  0.567 vs road/acre).
  - ⚠️ **Four hoods must be excluded BY NAME if this is ever published** —
    WESTVIEW VILLAGE (1,059 dwellings, **1** road metre), MAPLE RIDGE, EVERGREEN,
    CALLINGWOOD SOUTH. **Private internal roads, not a clipping artifact.** The
    per-acre metric hides them; per-dwelling divides by ~nothing.
  - ⚠️ **A per-dwelling denominator is a different normative claim than
    per-acre** — this is a denominator decision like the 25-vs-50 life, not a
    build task.
  - **Already built, do not re-derive:** the dwelling model
    (`load_water.build_connections`, 552,113 dwellings), `road_m_per_acre`, and
    road-per-dwelling itself as an analysis variable
    (`FINDINGS_land_use_diversity.md` §3.2, 2026-07-07, where it is a **null**
    against land-use diversity). ⚠️ **The project has NO population-by-hood
    source**, so the per-capita variant of this cannot be computed at all.
    ⚠️ **Stale 2026-11-16:** the pipeline ingests none, but the portal has the
    2021 federal census by neighbourhood (`docs/SPEC_cost_gaps.md` §3.4).

- [ ] **T-37. ⚠️ TWO CONSUMED RATES HAVE UNEXAMINED DENOMINATORS — `bikeway_ops` is the
  live one.** The `source_denominator` field (added 2026-09-09, S150,
  `data/DATA.md` §13) forced the question once per rate and **the answers are
  mostly "nobody asked"**: only `roadway_ops` is ESTABLISHED. **The exposure
  worth acting on is `bikeway_ops`, because it IS consumed**
  (`bike_ops_dollars_per_m` → `transport_cost_ops_per_acre`) and **both halves
  are unexamined**: (a) **$178/km comes from the same Taproot article, same
  sentence family, as the RETIRED $1,285/km** — the article that attaches
  *"linear kilometres"* to the ~11,000 (the City's own 2023-24 Snow & Ice
  report says *"linear km"* too — `docs/DATA_ISSUES.md` G);
  (b) the **$20,100/km snow half** divides ~$30.15M by a ~1,500 km *"cleared
  network"* whose **membership** is already flagged (`denominator_mismatch`)
  but whose **unit** is not. ⚠️ **This bites harder on bikeways than on roads:**
  a bikeway is frequently one direction per side of a street, so route-km and
  lane-km can differ by ~2× on the same street. `bikeway_capital` (678 km, Bike
  Plan Table 3) is also UNEXAMINED but **inert** — not consumed by anything —
  so it has no live exposure. ⚠️ **DO NOT RESOLVE THESE BY ARITHMETIC.** The
  standing rule holds: rates come from a named City publication after a scoped
  question. The right move is a bikeway question in the next research round,
  the same shape as Q1(a). ⚠️ **And do not fill the field in to look tidy** —
  UNEXAMINED is the honest state and the tests permit it.

### Reader-facing copy decisions — 18 open rows in `docs/COPY_DECISIONS.md` (OPEN 2026-09-14 S157)

Opened when Peter asked what "municipal levy" means in the Services panel: *"that's
the big unintuitive addition that makes my eyes glaze when i open that panel"*. The
term is never defined on any surface, and the same quantity carries **four different
nouns** (Tax Revenue / Revenue / municipal levy / municipal property-tax revenue).

Full list, with the measured counts and the two locked rows, in
**`docs/COPY_DECISIONS.md`**. Decide a row there, apply it to every surface it
names in one pass, then add a `DECISIONS.md` line citing the id.

✅ **10 OF 17 ROWS APPLIED 2026-09-18 (S172)** — N1–N6, C1, C3, J4, S2, on
Peter's call, in one pass (`DECISIONS.md` 2026-09-18). **The noun is `city tax`
/ `city property tax`**; `municipal levy` is gone from every reader-facing
string. The Services panel headline now leads *"City property tax collected
here / $X per acre each year / City portion only — school taxes go to the
province"*, and the cost groups head *"To run and eventually rebuild"* /
*"To run it this year"* instead of *"lifecycle basis"* / *"operating basis"*.
⚠️ **Nine verify scripts asserted on the old strings and moved with the copy** —
`verify-revenue-panel.js` alone had four, and the fourth was missed on the first
pass and **caught by the guard**.

⬜ **STILL OPEN — 4 rows, and one of them got MORE visible today:**
- ✅ **S1 APPLIED 2026-09-18** — Canadian `modelled` throughout, **17
  occurrences on 16 lines** (`grep -c` counts LINES; one tooltip carried it
  twice, which is why the first count said 16). No element id moved.
- **C2** — anchor "per acre" in houses. Drafted 2026-12-24 with **J1** as one
  example in the tax-rate pod, not a per-neighbourhood figure; applied (PR #1029).
- **F4** — the Development history summary line ignores the window picker.
- ✅ **FILED AS S3 AND APPLIED 2026-09-18** — `fmtSvcRatio` floors at
  `<0.1%`. Measured: **24 of 1,624 rendered rows were nonzero and printed
  `0.0%`**, 17 bikeway, smallest `0.0000%`. ⚠️ **`f > 0` is load-bearing — 135
  rows are EXACTLY zero and must keep saying `0.0%`**, so the guard asserts both
  signs plus non-vacuity. Both mutations caught
  (`verify-services-panel.js` §3c); `DECISIONS.md` 2026-09-18.
  ✅ **SWEPT 2026-09-19 (S175), PR #483** — all 22 formatters enumerated, call
  sites traced, each one's real input distribution measured. **11 carry the
  defect, ~1,190 values.** The **dollar half is FIXED** (S5: shared `money0`,
  floors `<$1` at the rounding boundary, 7 formatters; S6: `fmtMix` gained the
  `v > 0` guard it lacked — it called a true zero `<0.1%`, correct only because
  its caller filtered first). Guard at **`verify-smoke.js` §C9**, chosen because
  **smoke is the only verify script CI runs**; non-vaciuity at
  `verify-services-panel.js` §3d. Both mutations caught and distinguishable
  (21 nonzero / 352 true zeros). `DECISIONS.md` 2026-09-19.
  ✅ **The sliver question is ANSWERED (2026-09-20) and it shrank S7 as hoped.**
  They were artefacts: Beacon Heights' whole bike network was **one overlay
  piece of 11 micrometres**, and 3.8e-08 was the distribution's **minimum**,
  not its typical value (median 7.07). Fixed upstream — `MIN_PIECE_M = 1.0` in
  `src/load_bike.py`, 13.5 m of 981.4 km, exactly 3 hoods zeroed.
  **`fmtBike` 3 → 0**, so bike is out of S7 entirely and needs no floor
  (live from the next weekly refresh). `DECISIONS.md` 2026-09-20.
  ✅ **S7 IS DECIDED AND APPLIED (2026-09-20) — per unit, not as one rule.**
  All five remaining surfaces measured against the served file (hash-matched to
  the live site first); every count reproduced. **Bike was the only artefact.**
  `fmtDev`'s 378 are each backed by an **integer count ≥ 1**, and only the
  **Infill** view rendered the rate without that count beside it — so it names
  the count now rather than gaining a floor. `fmtFire`/`fmtTransit`/`fmtPct`
  floor at `<0.01` via a shared `under2dp` guard. **`fmtFar` closed as
  CORRECT** (FAR divides by deduped LOT area; smallest implied floor area is a
  real 17.7 m², and a near-unbuilt hood genuinely has FAR ≈ 0).
  Guards: `verify-smoke.js` §C10 (3 checks — the third caught a 100× widened
  floor the first two missed), `verify-infill.js` (2, over 139 rows × 6
  combos), `verify-services-panel.js` §3e (non-vacuity).
  `DECISIONS.md` 2026-09-20. ⏳ Live from the next weekly refresh.
  ❓ **One thing left unresolved, deliberately:** 238 exact zeros in temporal
  `share` (287 in `commercial`) can't be told apart from values quantised to
  zero by the export's 1e-6 `share_scale`. Probably benign (greenfield hoods
  had no 2012 assessment) but **not shown to be**, and not settleable from the
  served file — it needs the pre-export values.

⚠️ Two rows are **not** open questions and must not be re-derived:
- **F2** — the gold >100% bar re-introduces the break-even verdict locked against on
  `DECISIONS.md` 2026-07-16 (magnitude, never "pays its way").
- **F3** — a road-cost Ratio *denominator* would duplicate the road-metre map: both
  cost columns are exact constant multiples of road metres ($50.000000/m,
  $9.320000/m, stdev < 0.0001 across 400 hoods). That denominator also already
  existed and was retired 2026-09-05.

**F1 is BUILT — 2026-09-15, PR #399** (`## Done`). The panel follows
`state.svcDriver`; storm/fire/water state their scope rather than showing an empty
group. `verify-services-panel.js` gates it and was merged RED first (#398).

### Controls that reach nothing — audit EXECUTED 2026-09-15 (S159); two decisions open

Brief + instrument: `docs/FABLE_AUDIT_controls_state_space.md`,
`tools/profiling/audit-controls-diff.js`; findings
`docs/FINDINGS_controls_state_space.md`; ledger row 2026-09-15 (S159). Both
builds swept, 9/9 readouts live: **no control reaches nothing** — every finding
is in the `panel` column. T1 is public (3 of 10 service rows). T2 closed (`## Done`).

- [ ] **T-38. T3 — `#revcut` does not reach the panel, though `#metric-row` above it
  does.** Measured: `revenueMix` reads no cut, so under **Residential** the map
  is residential $/acre and the panel is headlined with the **total** levy
  (`$146.40M municipal levy · 5.26%` for DOWNTOWN, byte-identical across cuts);
  the residential share is a row inside the mix. Judgement, Peter's: leave it
  (the mix is the decomposition the cut belongs to), light the selected cut's
  row the way `#millrates` lights the rate, or headline the cut's own levy.
  `lab / labcut` is the same three cuts; settle together.
- [ ] **T-39. T4 — `#budget-pod`: the yield was decided, the toggle was not.** The
  CSS yield to `#temporal` is deliberate (`styles.css` at `#budget`, `DECISIONS.md`
  2026-08-16) and copies the mill-rates pod — but `body.mills` is **derived** by
  `syncMillRates` and `body.budget` is a **reader toggle**, so §3's "cannot both
  think they own the slot" does not transfer. Measured (findings §4 table):
  with the panel open the opener is **lit over an invisible pod** (no CSS
  exception is possible — `#budget-pod` is not `#temporal`'s sibling), and a
  press under the open panel toggles state with nothing visible but the button,
  so whether the pod is there when the panel closes depends on press parity.
  Remedies are a decision, not a patch: (1) a press under the panel closes the
  panel; (2) opening the panel clears `body.budget`; (3) keep the yield and
  un-light the button from `openTemporal`/`closeTemporal`. Peter's call.
- [ ] **T-40. L2 — `~0.9% of units` in the Infill blurb is a typed-in measurement** (S56's
  D3, 2026-07-16) that nothing re-derives, while the permits feed refreshes weekly.
  **Re-derive from the feed, or drop the figure.** ⚠️ Not mechanical — dropping it
  loses a real disclosure, so it is a copy decision, not a guard gap. Findings §4.
- [ ] **T-42. T5 is NOT a cleared row.** The two Detail selectors read invariant on
  tooltip/peek only because the probe feeds a hood feature to `viewTooltip` in
  grid modes too. Needs a cell-grain capture before it means anything.

### Audit backlog S173–S196 — 14 targets marked, #1–#4, #10, #11, #12 and #13 (roads half) run (OPEN 2026-09-22 S187, extended S197)

Fourteen sessions ran on Opus 5 alone with no cross-model check. The ranked
list lives in `docs/AUDIT_LEDGER.md` → "Queued"; run them one per session at
`high` effort via `edmonton-audit`, strike each there when its Executed row
lands, close this item when the list is empty. ⚠️ #6 gates the Colour
legibility item below; #7 waits for the 2026-09-28 refresh.

### Findings-register open items (OPEN 2026-09-26)

Three findings the register backfill (`docs/AUDIT_LEDGER.md` "Findings register") found still open with no item here.

- [ ] **T-43. The 58 `transit_stations.json` context dots mix LRT stations with bus transit centres** (S116, `data/DATA.md` §20). The export docstring intends both; DATA.md calls the set wrong. Decide which it is, then either filter to the 30 passenger stations or reword DATA.md. `/full/` only.

### Methods-notebook audit follow-ons (OPEN 2026-09-25 S197)

From `docs/FINDINGS_methods_notebook.md`. No printed figure is wrong; these are about when the page runs and what its guards see.

- [ ] **T-46. F3/F4 — Peter's call, partly done:** the full-only layers (fire, storm, water, the Ratio fire denominator) are now labelled *in development* on the Methods page (Peter, S197). Still open: the page omits the public Development and Change lenses, and prints modelled stormwater without the unbilled-land pairing.

### Colour legibility — two measured defects in the CURRENT dark map (OPEN 2026-09-22 S186)

⚠️ **Neither of these is light-mode work.** Both were found while verifying the
light-mode research reply (DECISIONS 2026-09-22) and both are defects in the map
as it ships today. They would also have to be re-solved in any light ramp family,
so fixing them first makes that build cheaper — but they do not wait on it.
Measurement script and method: `light_mode_theme_verification_2026-09-21.md` in
`/home/opc/research/edmonton-tax-viz/` (⚠️ **outside the repo — `git pull` does
not restore it**; the numbers below are the durable record).

- [ ] **T-48. Half the neighbourhoods sit inside ~20% of the ramp.** On the landing
  view (`revenue_per_acre`, sqrt colour, `colorClamp` $50,000, `current` ramp),
  the interquartile range is **$15.1k–$27.8k/acre → t 0.55–0.75**. Decile-to-
  decile ΔE76 runs **6.1–8.6** across p20–p80 (**cividis is worse: 4.4–6.0**,
  at/near the just-noticeable threshold for patches that are not adjacent),
  while the tails get ΔE **48.8** (p0→p10) and **30.1** (p90→p100). So the ramp
  spends its dynamic range where almost nobody is. This is the biggest practical
  legibility limit in the map and it is entirely theme-independent.
  ⚠️ **In tension with a LOCKED decision — do not just change the transform.**
  `colorClamp` is a deliberate literal precisely so two visits stay comparable
  (see the `METRICS.revenue_per_acre` comment and `check_colour_clamps.py`); a
  percentile/log transform would spread the bulk and break that. The open
  question is whether there is a fix that keeps cross-visit comparability —
  decide it, don't silently trade it away. **Not yet reproduced visually** (arithmetic re-confirmed 2026-10-05, identical deciles on the 09-28 data — `docs/FINDINGS_colour_claims.md`) — the
  numbers are ΔE76 (a screening metric, not ΔE2000) on the opaque default view;
  shoot the real map before acting.
  **S218 measured the ramp-side fix and it is a trade:** one shared ramp can't spread
  both bulks (Revenue, Residential and Value at t 0.55–0.75; Non-residential at 0.17–0.43).
  A mild warp: landing middle ΔE2000 3.2 → 5.6, Non-res 3.5 → 2.4, linear mode
  4.7 → 3.1. The light ramps ship unwarped (`docs/UI.md` → Phase 2 status).
- [ ] **T-49. Cividis: the arterial-road grey sits ΔE2000 4.3 from the ramp** (found
  S216 while fixing the set-aside collision). `ARTERIAL_COLOR` (116,120,132) is
  drawn beside ramp-coloured collector/local roads on the Roads driver, so under
  cividis a mid-ramp road can read as an arterial. Default 28.1, glow 27.6. Lines,
  not fills, and arterials are labelled in the legend; not rendered yet, so size it
  on screen before deciding.

### Verify runtime — from the S206 audit (`docs/FINDINGS_verify_runtime.md`)

Done so far: the runner preload (#620, 82 → 57.5 min), the harness reds (#621),
the probe renames (#622), `url-state` sharded (#637/#638, 8.5 → 4.0 min) and its
public walk split (#642, → ~3 min run). **Audited and swept S213**
(`docs/FINDINGS_verify_runtime.md` §7): sweep 62.0 min, no real red, and the
preload still holds (12/12). What is left:

- [ ] **T-51. Run the full verify sweep on GitHub Actions, weekly and non-blocking**
  (Peter, S257: "yeah sure" to doing it after the change-class table;
  `docs/FINDINGS_verify_selection.md` §4). A matrix job per script per build,
  `workflow_dispatch` plus weekly after the refresh, files one issue on red
  (`vintage-digest.yml` pattern). CI change: plan first, Peter merges.
  ✅ Prerequisites done: the pinned-literal read (S258, every script read; seven
  scripts now derive from the served files, and the rest are pinned on purpose,
  `docs/FINDINGS_verify_selection.md` §4b), and F4 was already in (#650).
  **Stage 1 BUILT (S259):** `verify-sweep.yml`, manual only, 16 shards, one
  issue (`RUNBOOK.md` §0g). **Stage 2, open:** after it merges, run it 2–3 times
  with `issue` off, calibrate `verify-loading-overlay`'s 250 / 8000 / 40 ms (and
  any other runner-only red), then add `workflow_run` on "Refresh map data"
  completed, with checkout pinned to `ref: master` as `deploy.yml` does. That
  closes this item. Unmeasured until then: SwiftShader on x86 runners.
  - **Folded in 2026-12-30: T-119.** Since it was written, `verify-smoke.js` gates `deploy.yml` and `url-state` gates PRs. Left from it, Peter's call: also run smoke on `web/**` PRs before merge (about 82 s; a browser flake could block a merge).

### Peter's list, 2026-09-25 (S196) — not scoped yet

- [ ] **T-52. Backdrop grid: BUILT (S220, #695), city masked (S220); one question open.** Peter picked the square grid
  from four textures (none / cross-hatch / diagonal / grid), faint in both themes.
  A 16 px cell drawn as its own `background` layer (`bg-grid`), alpha 0.06 white in dark
  and 0.045 black in light (ΔE2000 3.7–4.0 and 2.3). Guarded by `test_backdrop_grid.py`
  (5 checks, 5 mutants each red by name). Open:
  1. ✅ **Masked inside the city** (Peter: "mask the city for sure"). A `city-mask` fill
     of the city limit in the backdrop colour sits over the grid; guarded by
     `verify-smoke.js` A9 and `verify-theme.js`.
  2. **It subdivides on zoom:** the cell grows 16 → 27 px across each zoom level, then
     snaps back to 16 at the next whole zoom (MapLibre pattern behaviour, measured
     flat over open backdrop). A fixed-km grid would need a line layer instead.

- [ ] **T-53. Mobile panel before it opens: more colour and height so it reads as
  tappable.** First pin down which element this means (the peek card, or the
  collapsed hood panel?) and measure its current size on a phone viewport.
  The mobile coverage figures on record (DECISIONS 2026-08-04, 27.9% default)
  are the budget any extra height spends.

- [ ] **T-54. Audit the shareable URL hash (#608), cross-model.** Brief:
  `docs/FABLE_AUDIT_url_state.md`; queue item 15 in `docs/AUDIT_LEDGER.md`.
  `verify-url-state.js` now gates web/ PRs (S207, `tests.yml` `url-state`
  job). ⚠️ **A same-model run executed 2026-09-28 (S204,
  `docs/FINDINGS_url_state.md`)**; the cross-model read is still owed and
  should target that run's SOUND verdicts on L1–L4.
- [ ] **T-55. Roads end-to-end audit follow-ons (S202, `docs/FINDINGS_roads_end_to_end.md`).**
  - **Peter's call (§1):** road on a boundary with a SET-ASIDE hood is split
    equally, so half goes into the grey hood. Sized: 22.9 km; excluding River
    Valley / Parks sharers moves 53 published hoods, 5 > 5% (ARGYLL +9.2%).
    (a) record as a sized limitation in `DATA.md`, or (b) exclude River Valley
    sharers in `split_boundary_pieces`, which needs the set-aside reason upstream
    of `load_roads` (data-contract change, propose first).
  - ✅ (S223) `why_the_renewal_half_alone` now notes its $4.635 is as of the 2026-08-07 decision; $9.32 since 2026-09-06.
  - ✅ (S223, no change needed) a double count is already caught before publish: `04_roads_lens.py`
    asserts "clipping to neighbourhoods adds no road length" (`km_assigned <= km_in`), and the
    verified notebooks gate `refresh.yml`'s publish — the remedy the findings offered as the alternative.
- [ ] **T-56. Run the verified notebooks at merge time, not only in the weekly
  refresh.** `tests.yml` doesn't run them, so a PR that changes a `src/`
  function they call passes CI and breaks the next Monday's publish (loudly, but
  days late). CI change, so propose it first. It needs the served data available
  in `tests.yml`; check what `run_verified_notebooks.py` reads.

### Data-integrity re-run follow-on (OPEN 2026-11-03 S239, `docs/FINDINGS_data_integrity_rerun.md` §6)

- [ ] **T-57. [fold into per-cut exempt share PR 2, Peter 2026-11-15: not worth its own high-tier PR] Delete `load_assessment`'s unused `is_exempt` column.** Computed, documented and returned; no pipeline code reads it (`src/`, `scripts/`, `main.py`, grepped 2026-11-03). It IS asserted in `tests/test_load_assessment.py`, carried in other test fixtures, and printed in the dataframe preview on the published `web/verified/01_money_lens.html`, so the PR changes that page's table. No number changes; `src/` PR, Peter merges.

### `/code-review` control-run finds (OPEN 2026-11-04 S240; merged #725 and #742, no later fix)

One small tools/tests PR, Peter merges. Neither touches a published number.

- [ ] **T-58. Overpass and `verify.js --serve` hardening.** Smaller, optional, same PR if cheap: `_overpass` treats a 200 with `remark: "runtime error…"` as success, so it never tries a mirror (pre-existing; `HIGHWAY_MIN_KM` 700 catches most truncation). `verify.js --serve`: no spawn `'error'` listener; the `python3` fallback is 3.6 on Oracle (no `--directory`); the page fetch has no timeout; `--page` without `--serve` is silently ignored.
  - **Folded in 2026-12-30, same PR:**
    - T-35: `check_doc_citations.py`'s `"/" not in name` test can never fire, because the name regex can't match a `/`. Test the character before the match instead.
    - T-59: two comments overclaim. `vintage-digest.yml:14` says an issue is filed every month, but a crash files none; `tools/profiling/verify.js` calls the md5 comparison "the point" when port 0 already prevents the collision.
    - T-69: `refresh.yml` blames a failed metadata fetch for every exit 4, but `check_year_alignment.py` also returns 4 when the fetch worked and the metadata is stale. Print the script's own message. CI file: propose first.
- [ ] **T-121. Port the template's two fixes to the ID tools.** Unblocked: template PR #108 merged 2026-11-30 as `ac85259`. Copy `tools/todo_archive.py`, `tools/todo_ids.py` and `tests/test_todo_ids.py` (2 new tests) from `~/cc-data-project-template` at that commit (code PR, Peter merges): `title_of` keeps the text after a bold span that holds only an ID, and `OWNER_RUNS` accepts a struck-through line. Our three bare-ID items were fixed by hand in #881, so nothing is wrong today.
  - **Folded in 2026-12-30: T-61, T-62, T-63** (from `template`'s guards audit, its PR #82 `docs/FINDINGS_merge_gate_guards.md`). Peter's call: port all the template's remaining fixes together?
    - T-61: the 2026-08-28 row, both 2026-09-01 rows and the 2026-09-15 row in `docs/DECISIONS.md` reverse earlier rows that carry no mark. Mark those, then widen `check_decisions_log.py`, which sees only five verbs in one word order.
    - T-62: four DECISIONS rows reported with no pointer cell. A crude scan on 2026-12-30 found none empty: re-check first.
    - T-63: one backticked `§2.2` citation goes red once the template's P1 fix is ported. Fix it in the same PR.
- [ ] **T-60. Report session (`edmonton-tax-viz-report`):** each verified notebook hard-codes its own `*.figures.json` name (`02_methods.py:507`, `03_assumptions.py:319`, `04_roads_lens.py:336`). All three are right today, but no test checks the name against the notebook stem and `render_report_figures` doesn't either, so a copy slip would credit figures to the wrong notebook without any error. Derive it from `__file__`, or add a test. Same source as above.

### Assumption follow-ons from the WEM benchmark (OPEN 2026-12-22 S307, Peter's yes; evidence in `session-summary/archive/2026-12-18-s305.md` §2)

- [ ] **T-142. Permitted scale: downtown zones and a bylaw watch (pipeline session;
  plan first, needs Peter's yes).** (a) Enter HDR, CMU, RMU, UW, AED, HA, CCA and
  JAMSC in `data/zone_permitted_scale.json`; known cells within 600 m of LRT would
  go from 300 to about 403 of 550. CMU, HA and CCA also need a street boundary.
  (b) Check `zoningbylaw.edmonton.ca/amendments` for a new bylaw and file an issue;
  nothing looks today. Evidence: `docs/FINDINGS_permitted_scale.md` F2, F6.
- [ ] **T-136. Neighbourhood `far` counts buildings with no recorded floor area
  as unbuilt** (ASSUMPTIONS B12, found by T-132). 29 of the 355 neighbourhoods
  Infill scores have over half their lot land in that state, all of them
  non-residential, so none can show as an opportunity; but they stay in the
  z-score. The tooltip prints White Industrial (76%) and Poundmaker Industrial
  (41%) as "0.00 FAR", which `DECISIONS.md` 2026-09-20 read as near-unbuilt.
  Tried on the 2026-12-23 roll: leaving that land out moves 19 of 224
  residential verdicts (5-year homes), all small shifts across the ±0.4 line
  (largest 0.054). Options: (a) leave it and keep B12; (b) null `far` where the
  gap passes a share of the land; (c) leave the land out of the denominator.
  Peter's call; (b) or (c) changes a served number.
  - **Folded in 2026-12-30: T-47**, the FAR coverage audit; this item measured it. The fix is not a `fmtFar` floor (`docs/FINDINGS_readout_floors.md` §5).
- [ ] **T-133. Rogers Place: correct the levy, or leave it marked uncertain (Peter).** We model
  $15.6M a year on account `10827005`; the City states a $250,000 cap on the arena's own
  operations, which excludes third-party space, parking, gambling and some retail. Unknown: how
  the assessor splits capped from uncapped space. Ask the City before changing a number.
  - ✅ Done 2026-12-30: 17 named accounts, this one included, join the "may be exempt" band
    (`data/exempt_candidate_accounts.json`, `docs/DECISIONS.md` 2026-12-30). No levy changed.
    Never list an account as exempt, or without a source that names it.
  - ✅ The caveat says "land that may not be taxed in full" (#1067, copy row F6). Its
    second line becomes "the City does not publish which properties are exempt" (Peter, 2026-12-30;
    web session's PR), because the roll does publish a Tax Class.
  - After that refresh: claims E2 and E4 in `docs/REPORT_CLAIMS.md` get new figures.
  - **Folded in 2026-12-30: T-97**, whose one open question is the same: should the model treat AJ/PU/UI/UF land differently? The roll doesn't state exemption status. Describe the $125.4M a year as gross modelled, never "revenue lost" (`docs/DECISIONS.md` 2026-08-08), and don't use the GIPOT figure without a primary source.

### Cost-side data gaps (OPEN 2026-11-16, S248, `docs/SPEC_cost_gaps.md`)

- [ ] **T-140. Read the 11 cost-side council PDFs when they arrive.** Queued 2026-12-29 in `civic-docs-index` `docs/WANTED.md`; Peter downloads them on the laptop, then that session sends the text paths to `-web` and `-report`. Chosen by title, so none is known to hold its fact (A-numbers are `docs/SPEC_cost_gaps.md` §4). First batch: 291701 Parks and Roads package (A2, A5, A8), 189922 snow budget 2022–26 (A4), 313896 snow service levels (A4), 313897 snow annual report 2025–26 (A4), 292806 sample curvilinear renewal projects (A1), 312682 alley renewal report (A1). Second: 242220 asset management plan (A1), 209133 turf and horticulture (A5), 313065 ETS ridership audit (A6), 291704 ETS package (A6), 317298 debt update (A9). **2026-12-30:** City copies or substitutes for 313897, 313896, 313065 and 242220 are read into `docs/SPEC_cost_gaps.md` §3.2, §3.5 and §4 (A1, A4, A6); Peter needn't download those. Still to come: 189922, 291701, 292806, 312682, 209133, 291704, 317298. The text goes in a private repo: never copy it here.
  - **Folded in 2026-12-30: T-64.** Read these two in full first; both are in hand in `/home/opc/civic-docs-index/data/raw/private/text/` (never copy them here): `164273.txt` (completed renewal projects 2009–2022) and `286336` (the renewal audit, 19 pages). A keyword scan found no split of reconstruction cost by asset, the fact `docs/SPEC_cost_gaps.md` §3.1 needs.
- [ ] **T-65. Peter's call: which of §5's prompts to run** in the claude.ai Project (P1–P5 draft report passages; P6–P10 search for missing facts). File each reply before mining it.
- ✅ **Three stale statements fixed S254:** `SPEC_breakeven.md` now calls the $174.4M line Neighbourhood Renewal (with a note on the FY2025 `Alley Renewal` booking), and Task 1b says `dwelling_count` is on the full frame since 2026-07-07 but not served. That claim was already wrong when written, and is checked in `src/join_and_calculate.py` `FRANCHISE_COLUMNS`. The two `TODO.md` lines were annotated S248.
- [ ] **T-66. Ingest the §3 cost-gap datasets.** Not started, no decision taken: ingesting any dataset in §3 (snow priority routes `8pdx-hfxi`, parks `gdd9-eqv9`, trees `eecg-fc54`, 2021 census `xgkv-ii9t`). Each is a new module, so propose first.

### Test-estate audit follow-ons (OPEN 2026-11-15, S247, `docs/FINDINGS_test_estate.md`)

- ✅ **F1 fixed S251:** `test_the_real_file_is_in_band_today` replaced by `test_the_real_files_parse_and_yield_the_money_metrics`, with no count or band assertion. Falsified with the findings' M5 (17 of 358): the guard exits 0 and pytest is green, where the old test was red.
- [ ] **T-67. F2 and F3, one decision (Peter's call).** `refresh.yml` runs all of `tests/`, so docs and process tests gate the weekly publish, against the 2026-07-30 and 2026-08-09 rows. Either (a) append a DECISIONS row correcting the 2026-08-09 one and fix `docs/ARCHITECTURE.md` "Testing" to match the wiring, or (b) partition `tests/` and have the refresh skip the repo-state part (a CI change). Recommended (a): 0 of 55 runs. The three duplicate merge-gate steps stay either way.
- ✅ **F4 fixed S254:** the 5-file `tests/` tree in `docs/ARCHITECTURE.md` "Testing" is replaced by a one-paragraph description and a pointer to `docs/FINDINGS_test_estate.md` §1. Not done (outside this item): "What to test per module" there still covers only the five Phase-1 modules, and `tools/profiling/README.md` is still titled for profiling only (findings F4).

### General backlog — the flat list (no parent item; predates the `###` headings above)

⚠️ **Everything from here down is its OWN top-level work, not a child of the
Services audit above.** `## Open work` was a flat `- [ ]` list until 2026-09-01;
the three `###` headings were added above it on 2026-09-04, and the Services one
was later marked closed **in place** — which left ~55 unrelated live items
rendering as its children. Re-parented 2026-09-09 (S152) after measuring it.
**Do not archive a `###` heading's span on the strength of the heading alone**:
`tools/todo_archive.py` is safe here (it splits on top-level `- [x]` boxes,
ignores `###` headings, refuses when a closed parent carries unchecked children,
and there are currently zero closed top-level items — verified by running it on
an isolated copy), but the hand rule in `CLAUDE.md` (*"move its body to the
archive"*) is not, and this span is 2,533 lines.

- [ ] **T-70. DEV HISTORY FOLLOW-ONS — three, none blocking (opened 2026-09-14, S156,
  after PR #389 merged).**
  - **Nothing verifies `dev_history.json` in CI.** The feature was verified by a
    throwaway probe (25/25) that was **deleted on merge**, so the panel, the
    teaser, the zero-based baseline and the all-zero wording now have **no
    standing check at all** — the one surface where a regression would be silent.
    A `verify-devhistory.js` is ~40 lines and the probe's assertions are recorded
    in the S156 handoff. ⚠️ **Note the honest caveat:** the 42 `verify-*.js`
    scripts gate NOTHING (its own open item below), so this buys a runnable
    check, not an enforced one.
  - **The panel has never been opened on a phone.** Same class as the Services
    panel item below. The chart is 300×96 inside a bottom-sheet at 390px — the
    y-gutter and the two year ticks are the parts most likely to collide.
  - ✅ **`#temporal-close`'s aria-label** now says "Close the neighbourhood panel",
    true in all four panel modes (S220).

- [ ] **T-71. ⚠️ 537 UNITS (14 NAMES) STILL UNATTRIBUTED BY DECISION — was 565/15 until
  S216 placed `CHAPPELLE AREA, HERITAGE VALLEY AREA` (28u) by geocode, 8 of 8 in
  CHAPPELLE — the straddling half of the
  comma-list permit names. The other 1,245 units are FIXED (2026-09-14, S156).**
  ✅ **Fixed:** 8 unambiguous names corrected in `PERMIT_NAME_CORRECTIONS` —
  WÎHKWÊNTÔWIN 1,229 → 2,066 (+68%), SOUTH TERWILLEGAR 823 → 1,189 (+45%),
  plus ELSINORE/RUTHERFORD/RITCHIE/MCCONACHIE. Citywide unchanged at 162,414
  (attribution moved, not totals — the invariant that says units were placed,
  not invented). 5 tests, 3 falsified.
  ❗ **STILL OPEN — Peter's call, 537 units across 14 names:** the rows that
  genuinely straddle 2+ hoods (`RUTHERFORD, HERITAGE VALLEY TOWN CENTRE` 327u;
  `THE HAMPTONS, GRANVILLE` 119u; `HOLLICK-KENYON, BRINTNELL, MILLER, BRINTNELL`
  60u across 3). Choose one of **even split / assign to the first-named hood /
  drop loudly**; a test currently pins the non-fix so a later tidy-up cannot
  quietly invent a split. ⚠️ **Not a spatial problem** — 14.9% geocoded, and
  `THE HAMPTONS, GRANVILLE` is 0%.
  ➡️ **Also filed as an upstream defect: `docs/DATA_ISSUES.md` issue 6 (NOT
  SENT, and the only one of the six with NO published notebook)** — asking for a
  single-valued field, ideally the numeric `neighbourhood_id` the City already
  publishes on three other datasets. And as **`AUDIT_LEDGER.md` never-audited
  candidate 8** (the name-join layer).

  <details><summary>Original finding (2026-09-14) — how it hid</summary>

  The
  unmatched permit-side names are rows whose `neighbourhood` field holds a
  **comma-joined LIST** of hoods (`OLIVER, WÎHKWÊNTÔWIN`,
  `SOUTH TERWILLEGAR, SOUTH TERWILLEGAR`), and **every one of them predates
  2021** — which is exactly why this hid: the 5yr window loses **1 unit** and the
  3yr window **0**, so `load_permits`' docstring called it "immaterial" and was
  right about the windows anyone had measured. The anchored `_long` window
  ("since 2009", a **published** column + choropleth since 2026-07-21) loses
  **23 names / 1,810 units / 1.11% citywide**, and the citywide figure badly
  understates the per-hood damage:

  | unmatched name | units | goes to | shown now | understated by |
  |---|---:|---|---:|---:|
  | `OLIVER, WÎHKWÊNTÔWIN` | 837 | WÎHKWÊNTÔWIN | 1,229 | **+68%** |
  | `SOUTH TERWILLEGAR, SOUTH TERWILLEGAR` | 366 | SOUTH TERWILLEGAR | 823 | **+45%** |
  | `CHAPPELLE AREA, HERITAGE VALLEY AREA` | 28 | HERITAGE VALLEY AREA | **0** | shows nothing |

  **Split by how fixable each is** (measured, `/tmp` script — re-run before
  acting): **Tier 1, 1,273 units (70%), unambiguous** — every comma-part
  resolves to ONE rendered hood, because the row is either the same hood twice
  (`RITCHIE, RITCHIE`) or the Oliver→Wîhkwêntôwin **rename** carrying both names.
  These belong in `PERMIT_NAME_CORRECTIONS` and need no decision beyond a yes.
  **Tier 2, 537 units, genuinely straddles 2+ hoods** (`RUTHERFORD, HERITAGE
  VALLEY TOWN CENTRE` 327u; `THE HAMPTONS, GRANVILLE` 119u;
  `HOLLICK-KENYON, BRINTNELL, MILLER, BRINTNELL` 60u across 3) — a name
  correction cannot split these.
  ⚠️ **THE SPATIAL FIX IS DEAD — measured 2026-09-14, and this corrected an
  unverified claim written into this item the same hour.** I wrote "many ARE
  geocoded, so point-in-polygon is available"; measuring it inverted the answer.
  Tier 2 is **14.9% geocoded (23.8% of units)**, and the two biggest rows are the
  worst: `RUTHERFORD, HERITAGE VALLEY TOWN CENTRE` has 59 of 327 units geocoded
  (18%) and `THE HAMPTONS, GRANVILLE` has **0 of 119**. Point-in-polygon would
  resolve 128 of 537 units and leave the big ones untouched. So the real choice
  is a 3-way judgment call — **even split / assign to the first-named hood /
  drop loudly** — not an engineering task. (Tier 1 is 34.6% geocoded and does not
  need geometry anyway.)
  **Scope is CONTAINED to permits** (measured across all five hood-bearing raw
  sources): `fire_response`, both Property CSVs and the historical assessment
  file carry either a numeric `neighbourhood_id`/`Neighbourhood ID` or clean
  single names — **zero comma rows**. In the raw permits file the pattern is 546
  rows / 92 distinct names (0.22%), and **92 of the 95 names that miss the
  boundary file are this one pattern** — so handling comma-lists makes the permit
  name join essentially clean. Not an architectural name-vs-geometry problem.
  ⚠️ **It also cannot GROW**: every affected row predates 2021, so the January
  `PERMIT_YEARS` roll never makes it worse. Safe to defer.
  ⚠️ **One correction to the tier split recorded above:** the first pass called
  it 1,273 / 537 by checking each comma-part against the boundary names *without*
  applying `NAME_CORRECTIONS` first. Re-derived with corrections applied, it is
  **1,245 / 565** — `CHAPPELLE AREA, HERITAGE VALLEY AREA` (28u) is genuinely
  ambiguous, because `CHAPPELLE AREA` resolves to CHAPPELLE, a different real
  hood. It had been about to be "fixed" into the wrong hood.

  </details>
  ⚠️ **This is `a-finer-rendering-audits-the-aggregate` again** — the per-year
  series surfaced a two-month-old defect in the aggregate on its first run.
  ⚠️ **And `check_unmatched_names.py` does NOT cover this path** — it guards the
  assessment money path only; the permit join is warn-not-fail by design, so the
  warning has been printing into the pipeline log unread (the project's standing
  failure mode). Consider whether the guard should extend here.
  - **Folded in 2026-12-30: T-22.** HOLLICK-KENYON is 10.3% low (582 → 642) for want of one 60-unit 2012 permit. The totals disagree (537 units / 14 names here, 565 / 11 in T-22): re-measure before deciding. `docs/FINDINGS_roads_release.md` §10 D2.

- [ ] **T-72. RATIO vs MONEY — the two remaining colour mismatches, DEFERRED by Peter
  2026-09-12 ("eh leave it till later").** Found while fixing the third (the
  institutional band, now shipped — `DECISIONS.md` 2026-09-12). Both are
  measured, neither is started. Same palette in both views; what differs is what
  the ramp MEANS:
  - **(a) Anchors + transform.** Money is sqrt from **true zero**, user-
    toggleable to linear. Ratio is **log from p2.5**, hardcoded. So the darkest
    colour means *$0* on one view and *"$268/road metre or less"* on the other,
    and **9 kept hoods pile up at that floor rendering identically** (RIVER
    VALLEY GOLD BAR at $161 draws the same as a hood at $268, 1.7x apart); 9 more
    clamp at the top. The legend does label it `≤ $268`, so it is disclosed, not
    hidden. ⚠️ **The log was chosen deliberately** (`FINDINGS` §6.4: raw skew
    19.7, log 0.32) — changing it will flatten the visible spread hard, so
    **re-measure the distribution before touching it**; this is not a one-line
    swap.
  - **(b) `#coloradj` is hidden in Ratio**, so a reader who sets "Colour: linear"
    on Money switches to Ratio and silently gets log anyway, with no control and
    no indication the setting stopped applying. Independent of (a) and much
    smaller — but note it cannot simply be shown until (a) decides what the
    toggle would even switch between here.
  ⚠️ **Do not treat (a) as a bug to fix on sight** — it is a live design
  question (is cross-lens colour comparability worth flattening the lens's own
  signal?), and Peter has seen it and chosen to defer.

- [ ] **T-73. INVESTIGATE — `lot_size` holds ownership shares for an unknown number of
  records; 7,984 rows are under 1 m².** Opened 2026-09-01, found by the
  50 m Glass grid (`docs/DATA_ISSUES.md` §E has the full measurement).
  ⚠️ **The MAP half is CLOSED and LIVE (2026-09-02, #312 + refresh) — what is
  still open here is the DATA question only:** what produces the other 7,981
  rows, which is the bar for making this sendable. **Do not re-open the
  rendering side.** (Also: they are commercial storefronts, not condos as
  first recorded.)
  - Confirmed for exactly one parcel: three WESTMOUNT accounts
    (4259396/4259412/4259420, $859,500) whose `lot_size` reads
    0.505/0.218/0.277 — **summing to 1.000**, i.e. shares, not m².
  - ⚠️ **The hypothesis does NOT generalise yet** — only 3 of 158 coordinate
    groups containing sub-1 m² lots sum to ~1.000. What produces the other
    **7,981** rows is unestablished, and it may be several different causes.
    **Do not write a report until that is settled**; a publisher who finds one
    counter-example bins the whole thing.
  - ⚠️ ~~**Not user-visible**~~ — **WRONG, and it was wrong when written
    (corrected 2026-09-02, Peter found it on the live public site).** It checked
    picking and colour and missed **height**: `gridScale` anchors spike
    elevation on the MAXIMUM cell, so this artifact set the vertical scale for
    all 93,201 cells and squashed p97.5 to **0.249%** of full height. Public
    root, Money → Revenue *or* Value → 50 m grid → Lot acres.
  - ✅ **THE MAP DEFECT IS FIXED (2026-09-02)** — `MULTI_UNIT_MIN_LOT_M2`
    (`src/export_value_grid.py`): a **multi-record** point totalling under
    10 m² of lot area leaves the lot-acre metric. `lot_needle_ratio` 79.01 →
    13.93; 50 m and 100 m now agree (13.93 vs 12.82). Cost: 4 changed fields,
    all WESTMOUNT, all ≈0.05%. **What remains open below is the DATA question,
    not a rendering one.**
  - ⚠️ **Do NOT widen the rule to single-record points.** 381 of them hold real
    tiny parcels (median 8.4 m², median value $500 — stalls, slivers). And a
    record-level floor at 1 m² is worse: sub-1 m² values are a *continuous
    graded series* (0.279/0.558/0.837/1.394/5.02 — multiples of one base share)
    inside 400-unit towers, so it halves a coherent population and cascades 66
    points into `majority_null`, dropping **$1.43B (0.598% of city value)** to
    remove $859,500. Tests pin both directions.
  - ⚠️ **The dedupe heuristic is NOT the bug** (`FINDINGS_lot_dedupe.md` §3):
    the three values are distinct and unrepeated, so the rule passes them
    through. Don't "fix" `SHARE_MAX_M2`.
  - ~~Blocks re-tightening `lot_needle_ratio`~~ — **re-pinned 2026-09-02 to
    6.96–20.89 (reading 13.93)**, the condition its own note set. ⚠️ **The old
    band could never have caught this**: 39.5–118.52 was fitted *around* the
    needle, so 79 sat comfortably inside it. Still ±50%, not ±25% — the new
    value has zero observations in the post-fix regime. Also re-pinned:
    `ineligible_points` 28–84 → 42.5–127.5, of which **only +1 is this rule**;
    the rest was the organic drift its own note predicted (56→58→60→**84**),
    which had hit the band ceiling exactly and would have red the next weekly
    publish on its own.
    ⚠️ **That anchor reads `value_grid_50.json`, NOT the served default**
    (2026-09-01, `check_value_anchors.py`) — the 100 m grid merges these three
    records with neighbours holding real lots and the needle disappears
    entirely, so guarding the default would mean this item's defect is no
    longer detected at all. Do not "simplify" the guard back onto the
    canonical file.
  - To promote to a numbered issue it needs a standalone notebook that
    reproduces the population from a live fetch — the bar all five numbered
    issues clear.

- [ ] **T-76. OUTREACH TRACKER — FIVE sendable issues (1, 3, 4, 6, 9), ZERO sent. Every one
  is Peter's call.** ⚠️ **AUDITED 2026-10-03 (S214, `docs/FINDINGS_upstream_defect_claims.md`): 1, 3, 4, 6 are ready to send (re-measure on the day); issue 5 must NOT be sent as drafted — Alberta already publishes the school list.** ⚠️ **"NOTHING IS BLOCKED ON WORK" STOPPED BEING TRUE ON
  2026-09-20** — it held from S169, when issues 1 and 3–6 all had published
  evidence plus drafted report text, but **`DATA_ISSUES.md` §7 (`stt5-pzaa`,
  new 2026-09-20) has NEITHER a notebook NOR a draft.** So: **five need only the
  decision to send; the sixth needs work first.** ⚠️ **Counts restated
  2026-09-20 with their definition, because the previous "TEN data issues / 10
  rows / 11 NOT SENT" does not reconstruct against the file** — nothing was
  lost, the convention was just never written down. As counted today:
  **7 numbered issues** (6 theirs + issue 2, which is ours and FIXED) **plus 7
  lettered candidates A–G** under "Possible issues", which are unconfirmed and
  not yet sendable. **Use those two numbers, not a single total.** ⚠️ **Count corrected 2026-09-16 (S166): the item said "five",
  and `DATA_ISSUES.md` now carries 10 rows and 11 `NOT SENT` markers. The
  substance did not go stale — it got BIGGER, and "zero sent" is still exactly
  true.** This is the project's standing failure mode in its purest form: a
  finding that never leaves the repo. ⚠️ **`docs/DATA_ISSUES.md` "Status at a glance" is
  AUTHORITATIVE** — this is a one-line mirror so the count is visible from the
  file that gets read every session. If the two disagree, that file is right and
  this is stale.
  - Channel: **`opendata@edmonton.ca`** (portal footer, read 2026-08-25).
    Assessment & Taxation is the *escalation*, not the first stop.
  - **A SECOND channel, added 2026-09-10 (S154): `infrastructure@edmonton.ca`**
    (listed on *Development Impact on Infrastructure*). **One email, NOT SENT,
    not written**, carrying three asks: **Q1(a) bullet 2** (the $600k / $1.9M /
    $1.5M per km — centreline or lane-km?), the **lane-km-by-road-class table**,
    and **`DATA_ISSUES.md` G** (the Snow & Ice report's p4 "linear km" vs p16
    lane km). Detail in the Q1(a) item above. ⚠️ **Deliberately NOT a row in
    the table below** — that table mirrors `DATA_ISSUES.md`'s numbered issues,
    and G is still a candidate there. **Q1(a) is the load-bearing ask** — the Q1
    rewrite is held on it.

  | # | issue | blocked on |
  |---|---|---|
  | 1 | `Period of Coverage` names the wrong year | **nothing — the draft is written**, `docs/DRAFT_bug_report_coverage_year.md` |
  | 3 | `qi6a-xuwt` drops 2,448 accounts | **nothing — the draft is written**, `docs/DRAFT_bug_report_historical_dropout.md` |
  | 4 | no per-parcel exemption status | **nothing — the draft is written**, `docs/DRAFT_open_data_request_exemption_status.md` |
  | 5 | 3 of 5 school boards absent | **do NOT send as drafted**: Alberta already publishes the list (S214) |
  | 6 | `24uj-dj8v` `neighbourhood` holds a list of hoods | **nothing — the draft is written**, `docs/DRAFT_bug_report_permit_neighbourhood_list.md` |
  | 7 | `stt5-pzaa` frozen two annual cycles | **needs a notebook and a draft** |
  | 9 | `24uj-dj8v` stopped geocoding most new-construction permits (2026-11-13) | **nothing — the draft is written**, `docs/DRAFT_bug_report_permit_geocoding.md` |

  - ✅ **REPORT TEXT WRITTEN FOR 1, 3 AND 5 ON 2026-09-17 (S169).** **All four
    sendable issues now have both published evidence and a drafted message, so
    nothing is blocked on work any more — the only thing left is Peter's send
    decision.** Each draft re-verified its own premises against the live portal
    the day it was written, because a report whose premise moved is worse than
    none: the coverage string is still wrong **and survived the 2026-09-14
    refresh** (a new fact — it is unmaintained, not merely stale);
    `qi6a-xuwt` has not been republished since **2026-01-12**, so the dropout
    stands; and the school absence was re-searched and still holds. The live
    residential base re-measured to **$162,309,281,500**, matching August
    exactly. ⚠️ **Each draft carries a re-check instruction in its own "Notes"
    section** — an absence can be falsified between writing and sending, and a
    corrected field means the report should be dropped, not sent.
  - **Issue 4 is the only one that could go today.** ⚠️ **Do not put the
    $125.4M figure in it** — that asserts an exemption status no public source
    states.
  - **1 and 3 are one email's work each** now that both pages are live and
    linkable; 1 is the cheapest of all five (a single field edit on their end)
    and has never had a draft.
  - **Issue 2 is not outreach** — it is ours, caused by issue 1, and needs a
    decision rather than a message (its own item below).
  - ⚠️ **Detailed context lives in the two long items further down** (the
    `qi6a-xuwt` bug report, and the open-data request). **Do not duplicate their
    content here** — this item exists to make "zero sent" impossible to miss,
    which is exactly how the `qi6a-xuwt` report went invisible for six days
    inside a closed parent.
  - **Folded in 2026-12-30: T-23, T-36, T-85, T-98** (the "items further down" and "above" now live in `docs/TODO_archive.md`). Rules that still hold: issue 3 states the symptom and leaves the cause to the City, with figures taken from the published page; issue 4 stays out of issue 3's message, never quotes the $125.4M, and never says Calgary publishes exemption status as open data (it doesn't).
  - **From T-36:** the Q1 rewrite stays held until the City says whether its $600k / $1.9M / $1.5M per km is centreline or lane-km. Until then publish the flip in neither direction and keep both rows of the conditional table.

- [ ] **T-78. PETER'S CALL — the amenity bands are FIXED at 600 m / 800 m
  (`AMENITY_BANDS` in `web/index.html`).** Built and live behind the weekly
  refresh 2026-08-23; the filter works, the numbers in it are conventions.
  ⚠️ **The control is INFILL-ONLY as of 2026-08-26** — built in Glass, extended
  to Infill 2026-08-25, and the Glass copy removed on Peter's call
  (`DECISIONS.md` 2026-08-26). One place to change now, not two.
  - **What a change would cost:** the band value is repeated in each row's
    tooltip copy, so `AMENITY_BANDS` and the two `title=` strings move together
    (the code comment says so).
  - **Undecided:** whether the LRT band should follow the activity window
    picker — the 3yr kernel wants 800 m where the 5yr wants 600 m. A band that
    moves under the reader needs a reason better than symmetry.
  - **Not urgent.** 600 m is the TOD walkshed convention and 800 m the usual
    school-walk figure; both are defensible as they stand.
  - ⚠️ **Do NOT fold distance into the Infill score** without deliberately
    reopening `DECISIONS.md` 2026-08-22 — proximity is a desirability input, and
    a weighted term nothing can falsify is exactly what that decision refused.
    The Infill highlight grid is a filter overlay, not a step toward this.

- [ ] **T-79. PETER'S CALL — the road service life is 50 years and the City page's
  base-case reading is 25.** Both readings sit on the SAME City page we
  already cite (`city_unit_costs.json` → `roadway_om_renewal.source`,
  "Development Impact on Infrastructure"), which publishes the life as *"usually
  25, extended to 50 with proper maintenance"*. Your call 2026-07-15 took 50.
  - ⚠️ **This is a denominator choice, NOT a data discrepancy** — same $600,000/km
    O&M numerator either way. Do not "reconcile" it by changing the value.
  - **What the choice is worth:** the O&M half is **$12,000/km/yr** at 50 yr vs
    **$24,000/km/yr** at 25 — exactly 2×. The full lifecycle rate the site
    actually ships is **$50,000/km/yr**; at 25 yr it would be **$100,000/km/yr**
    (already recorded as `roadway_om_renewal.sensitivity`).
  - ⚠️ **CORRECTED 2026-09-17 — this item used to open *"and figures in public
    circulation use 25"*, and that framing was comparing two different
    quantities.** The circulating 25-year figure is **$24,000/km/yr**, which is
    the **$600k O&M half alone** over 25 years — NOT the $2.5M lifecycle bundle
    over 25 years, which is the $100,000/km/yr our own sensitivity names. The
    op-ed wording, retrieved verbatim 2026-09-17, is *"about $600,000 per
    kilometer over its 25-year life ($24k per km/year), plus about $1.5 million
    in initial construction costs"* — O&M and capital stated separately, with no
    renewal term at all. **So the public number is not the 25-year version of
    ours; it is a different quantity on a different basis.** The $50k-vs-$100k
    arithmetic below is unaffected. What does NOT survive is the premise that a
    reader who has met the circulating figure is seeing "half of" our number —
    they are seeing our **O&M half doubled**, which collides with `_two_bases`
    rather than with the service-life choice.
  - **A NEW argument for 50, and unlike the 3% rule it is not circular.** The
    page's own causal claim is that the road *"will usually last 25 years, but
    proper maintenance and renewal could extend its life to 50 years"* — and the
    $600k + $1.9M **is** that maintenance and renewal. Annualizing the bundle
    over 25 years charges the cost of the extension while refusing to count the
    extension. Verified verbatim off the rendered page 2026-09-17 (see the unit
    resolution below); the page's own total, *"about $4 million ... about 2.5
    times the initial capital investment"*, reconciles exactly to
    $1.5M + $600k + $1.9M and confirms it describes ONE scenario, not two.
  - ⚠️ **THREE City-published routes now land BELOW 50, and one of them is on
    the RIGHT POPULATION.** (a) The 2020 *Infrastructure State and Condition*
    Appendix A p31 expected asset life **per road class** — Local 28, Collector
    20, **25.9 yrs lane-km weighted across the collector+local network this
    metric charges** (`docs/FINDINGS_road_class_inventory.md` §4). (b) The
    audited **Schedule 1 implied average life, 36.4–38.0 yrs**, all roads
    (`docs/FINDINGS_roadway_implied_life.md`). (c) The 2023 report's **33 yrs**,
    all roads — ⚠️ **and that one is now IN DOUBT as a roads figure**, see the
    row-label flag below. None settles the call — each document states its own
    limits — but (a) is the first life figure measured on the population the
    site actually charges, and the evidence base is no longer one-sided.
  - ⚠️ **BUT (a) FLIPPED ON 2026-09-17 (S171) AND NOW SUPPORTS 50** —
    `docs/FINDINGS_road_class_inventory.md` **§4a**. Appendix A's **physical
    condition** column had been omitted from the transcription, and §4 had read
    "average age past expected life" as a renewal backlog. Condition is what
    discriminates a backlog from a successfully extended life, and it says the
    latter: **local roads are 10 yrs past a 28-yr life at 70/17/13 A+B/C/D+F,
    collectors 75% past a 20-yr life at 62/34/5.** The **alley** row is the
    backlog control inside the same table — 64% D+F at 30 yrs against a 28-yr
    life — and **alleys are already excluded from `road_m_per_acre`**, so the one
    class here that is genuinely failing is one the metric does not charge. The
    expected asset life is a design life the City is demonstrably not replacing
    on; **the observed life, in acceptable condition, is longer than 28 and the
    mean-age arithmetic puts it above 50.**
  - ⚠️ **"We only charge local roads, so shouldn't it be ~25?" — NO, and it does
    not favour 25 either way.** The charged network is **25% collector by
    centreline length and 35% by replacement value** (collectors cost 1.49× per
    lane-km), measured from `data/raw/roads.geojson` under `load_roads`' own
    filters. Local-only would give **28**, i.e. *higher* than the 25.9 blend. And
    the weighting actually correct for a $/m/yr charge is by replacement cost,
    Σvalue ÷ Σ(value/life) = **24.5** — the lowest of four reweightings, not the
    highest. **All four land in 24–28; none of them is near either 25 as a clean
    number or 50.** Asserted in `FINDINGS_road_class_inventory.md` §6.
  - ⚠️ **What the two numbers actually mean, which this item never said.**
    *"Usually 25, extended to 50 with proper maintenance"* is **not two estimates
    of one event — it is two different events.** ~25 is when the pavement
    structure is due for intervention; 50 is the interval to **full
    reconstruction**, bought with the resurfacing and renewal in between while
    the base persists. **`road_m_per_acre` charges the whole bundle (capital +
    O&M + renewal), so its denominator is the interval over which that bundle
    recurs — the reconstruction interval.** This is the same point as the
    non-circular argument above, stated as a definition rather than an inference.
  - ⚠️ **A FOURTH CITY-ATTRIBUTED FIGURE, AND IT IS THE ONLY ONE ABOVE 50 —
    60 yrs, on the right population.** ConstructConnect / *Journal of Commerce*,
    Sept 2016, quoting the City on **Neighbourhood Renewal**: *"The results of a
    complete reconstruction are expected to endure for 60 years, so long as
    preventative maintenance is carried out as scheduled — such as road
    microsurfacing at 10 years and again at 40 years, along with a roadway
    overlay completed after 30 years."* Fetched and matched verbatim 2026-09-18.
    ⚠️ **[SECONDARY]** — a trade publication quoting a named staffer, not a City
    document; do not cite it as City-published. **It is the only source that
    states the maintenance schedule and the resulting interval together**, which
    is what makes it explain the Development Impact sentence rather than compete
    with it. `docs/FINDINGS_roadway_implied_life.md` §5a. **Winnipeg prints the
    identical structure** — asphalt regional streets *"designed for 25 years"*,
    rehabilitation extending service life *"to 60"*.
  - ⚠️ **THE STRONGEST EVIDENCE IN THIS FILE IS NOW A TREND, NOT A LEVEL — the
    Roads poor-condition share has not moved in five years.** From the **live**
    2025 State and Condition report (`edmonton.ca`, fetched 2026-09-18) whose
    Appendix B p37 prints 2025 and 2023 side by side, plus 2020's Appendix A:
    **D+F = 11.0% (2020) → 11.4% (2023) → 11.2% (2025)**, while the roads
    portfolio grew $9,614M → $10,484M. **A renewal backlog is a RISING D+F
    share.** `docs/FINDINGS_road_class_inventory.md` §4b; asserted in §6 and
    falsified against 4 mutations. ⚠️ **Do not read the Good column as
    improvement** — it jumps 61→72.9 across a stated methodology change.
  - ⚠️ **The current edition no longer publishes expected asset life per road
    class**, so the 2020 Appendix A figures (Local 28, Collector 20) may be the
    last ones published. Keep the §1 transcription; the archived PDF is not
    replaceable by the live report.
  - ⚠️ **THE TWO FIGURES ON THE RIGHT POPULATION DISAGREE WITH EACH OTHER MORE
    THAN EITHER DISAGREES WITH 50** — 25.9 (expected asset life) vs 60
    (reconstruction interval). **That is the tell that they measure different
    events.** `road_m_per_acre` charges capital + O&M + renewal, so its
    denominator is the interval over which the *bundle* recurs — reconstruction,
    not resurfacing — and on that reading 50 is the conservative end of 50–60.
  - ⚠️ **CONFLICT OF INTEREST, BOTH WAYS — this needs a cross-read before it
    closes.** §4 was written by a model that had just produced three figures
    cutting against the shipped number; §4a and §5a were written by a model
    answering a question from Peter, and **both** land on the shipped number
    being right. §4/§4a rest on the same four cells of one table; §5a's quote is
    verbatim from a live URL but the reading built on it is an argument, not a
    measurement. `measurements-that-favour-me`. ~~**Get a different model to read
    `FINDINGS_road_class_inventory.md` §4a and `FINDINGS_roadway_implied_life.md`
    §5a together.**~~ ✅ **DONE 2026-09-18 (S172, Fable 5.1) —
    `docs/FINDINGS_road_life_crossread.md`.** Every transcription checks.
    **§4b is demoted** — the three "Roads" rows are differently-composed
    aggregates (2020 carries alleys at 64% D+F; 2025 carries a $2.1B curbs line
    at 7% that dilutes Paved Roads' **12.5** to the printed 11.2; the paved
    sub-row reads 11.5 → 12.5 and §6's `< 0.5` assert fails on it), and a flat
    D+F measures spend keeping pace under the $174M/yr levy, which both lives
    predict. **§4a survives narrowed** — "70% good" is the whole class incl.
    every post-1990 suburb; the past-life cohort is bounded ~45/31/24 (not
    failing like alleys, not "still 70% good"); **the mean-age → 76 route is
    withdrawn** (a mean age of 38 reflects near-zero replacement before the
    2009 levy, not an interval). **§5a holds** as structure; 60 is a forward
    claim for new construction, and Calgary's primary "up to 20 years" was
    filed as verification rather than weighed. ⚠️ **Net: 50 still looks right,
    but on the page's own $1.9M-exceeds-$1.5M arithmetic (the non-circular
    argument above, which predates S171), not on the ISC trend.** Strike "the
    mean-age arithmetic puts it above 50" and "strongest evidence is now a
    trend" from this item when it is next rewritten.
  - **Why 50 still looks right — but on weaker ground than this item claimed
    until 2026-09-03.** The same page's ~3%/yr set-aside rule on $1.5M/km ≈
    **$45,000/km/yr** does point at the 50-year $50,000 rather than the 25-year
    $100,000. ⚠️ **But it is NOT an "independent cross-check" and this item used
    to call it one.** The City defines that 3% as covering
    operate+maintain+renew+replace — the same $2.5M bundle over the same life —
    so it is the same page's arithmetic restated, and $45k vs $50k is just a
    rounded 3% against the bundle's actual **3.33%/yr**. The rule is
    asset-specific in the source too (fire stations get "at least 6%").
    **What survives:** it still *discriminates* 50 from 25 directionally, since
    the life is the only free variable (3.33% vs 6.67%). **What does not:**
    calling it independent confirmation. Full reasoning in
    `city_unit_costs.json` → `roadway_om_renewal.cross_check`. **This does not
    reopen the 50-year choice** — it removes one supporting argument, and the
    choice was Peter's call on the page's own "extended to 50 with proper
    maintenance", not on the 3% rule.
  - **The decision is only whether the methodology note should SAY SO.** Right now
    nothing in the UI or `DATA.md` explains why a reader who has met the 25-year
    figure elsewhere sees half of it here. Verified 2026-08-20 against served
    output, not config (least-squares back-solve on
    `neighbourhood_value_per_acre.geojson`: road $50.0001/m/yr, fire
    $3,142/event, 404 hoods).
    - ✅ **THE ARGUMENT NOW EXISTS AS AN ARTIFACT, 2026-09-18 (S172):**
      `notebooks/standalone/roads_lifecycle_rate.py` — the whole chain
      (published figures → centreline unit → 50-yr denominator → three
      cross-checks → the withdrawn trend claim → the funded side → limits),
      **40 invariants, every figure re-fetched live from public URLs**, and it
      imports nothing from `src/`. ⚠️ **NOT PUBLISHED** — built "internal
      first" on Peter's call; its HTML is deliberately NOT in `web/notebooks/`,
      because that folder deploys to GitHub Pages whether or not `index.html`
      links it. **Peter's call: does it go public, and does the methodology
      note link to it?** That is now the remaining half of this bullet.
  - ⚠️ **The secondary write-up that carries these figures is NOT a citable
    source and must not be named** in `DATA.md`, methodology notes, UI copy, or
    commits — it publishes them with no footnote. We cite the City page
    directly; that we independently hold the same numbers is a confidence
    signal, not a citation. An accompanying *"30% of road users are not
    Edmonton taxpayers"* claim is traceable to nothing in our reference list and
    must not be repeated even informally.
  - [ ] **DEFERRED 2026-09-03 (Peter: "later") — verify the four external
    service-life figures before any of them informs this call.** Relayed
    road-cost research surfaced: a **60-year** reconstruction life from a City
    staffer (ConstructConnect/Journal of Commerce, 2016, with microsurfacing at
    10 and 40 yrs and overlay at 30); **Alberta Transportation's 20-year**
    pavement design life (provincial highways, not municipal local roads);
    **Calgary "up to 20 years"** for full reconstruction; **Winnipeg 25 years**
    for asphalt *regional* streets (not local). ✅ **A fifth, PRIMARY and checked
    (2026-09-10, S154):** the City's *2023 Infrastructure State and Condition
    Report* p27 gives Roads **average age 43 yrs vs expected life 33 yrs**
    ($9,747,485,291 replacement value). ⚠️ **Asset-class figure** — all roads,
    arterials included, not a neighbourhood street — so it is context, not a
    third reading of the 25-vs-50.
    - ⚠️ **THE 33 IS IN DOUBT AS A *ROADS* FIGURE — CHECK THE ROW LABEL BEFORE
      QUOTING IT (flagged 2026-09-17).** The **2020** edition of the same report
      puts **33 on p19 against the "Goods and People Movement Portfolio"** (roads
      + bridges + active modes + LRT + transit bus; bridges carry a 57-yr life,
      which is what lifts the average), while its **Roads row is expected life
      24**, not 33. Our note also cites **p27**, which in the 2020 edition is the
      *Ancillary Infrastructure* page. **Not asserted wrong** — ours is the 2023
      edition and was not re-obtained (the live City page no longer serves it) —
      but it has the exact shape of a portfolio number read as a roads number.
      Evidence and the 2020 table: `docs/FINDINGS_road_class_inventory.md` §5.
  - ✅ **A SIXTH, PRIMARY, AND THE FIRST ONE ON THE RIGHT POPULATION — and it
    reads ~26, not 50 (2026-09-17).** The 2020 *Infrastructure State and
    Condition* Appendix A p31 publishes an expected asset life **per road
    class**: **Local Roads 28 yrs, Collector Roads 20 yrs**, lane-km weighted
    across the exact collector+local network `road_m_per_acre` charges =
    **25.9 yrs** (all Roads 24; both arterial classes 22). ⚠️ **Every other life
    figure available has been a citywide aggregate; this one is not.**
    ⚠️ **It does NOT collapse the choice** — the same report's p19 says roads
    *"can be maintained past their expected asset life"* with appropriate
    maintenance and renewal, which is structurally the Development Impact page's
    *"usually 25, extended to 50 with proper maintenance"*. The two City sources
    agree: ~25 base, 50 is what maintenance buys. ⚠️ **But the same table says
    the maintenance is not keeping pace** — local roads average **38 yrs against
    a 28-yr life**, collectors **35 against 20**. `docs/FINDINGS_road_class_inventory.md` §4. ⚠️ **STILL NOT CHECKED BY US** —
    they are relayed claims of exactly the shape that produced a year-late
    source date in the same batch (`DECISIONS.md` 2026-09-03). A research round
    reported all four confirmed to primary sources on **2026-09-17**, and its
    own caveat says the retrieval dates on the Alberta/Calgary/Winnipeg three
    *"were not independently re-checked"* — so treat them as **relayed twice,
    not verified**. **Grep/fetch before use.** ⚠️ **Even if all four verify they
    do not settle this item** — it is a *denominator choice* between two
    readings on the City page we already cite, and an Alberta-highway or
    Winnipeg-regional figure is a different asset class. They are context for
    the methodology note, not a tiebreaker.
  - ✅ **ANSWERED 2026-09-17, and the answer is a clean NEGATIVE — the City's
    Consolidated Financial Statements do NOT carry a road service life.** Asked
    as Q3(a) of the send-back brief; the reply was then **verified first-hand
    rather than taken** (the FY2023 PDF was fetched and Note 1 read directly —
    edmonton.ca is reachable from the Oracle box again, so the "502 from here"
    in `DATA.md` §13 and in the brief is STALE). Note 1's classes are Land
    improvements / Buildings / Machinery and equipment / Vehicles / **Engineered
    structures**, and roadways fall in the last one at **7 to 100 years**.
    **There is no roads line, and a 7–100 range cannot discriminate 25 from 50.**
    `Roadway system` appears only in Schedule 1 and Note 15 as dollars, with no
    years. **Nothing further to ask of this source.**
    - ✅ **But Schedule 1 answers it by another route, and that IS new** — gross
      cost and annual amortization are on separate lines per class, so an
      implied average life is derivable: **roadway system 36.4–38.0 years**.
      Full derivation, method validation and limits in
      `docs/FINDINGS_roadway_implied_life.md`.
    - ⚠️ **An amortization life is an ACCOUNTING POLICY, not an engineering
      service life** — the sidewalk *"amortized for 20 years"* trap one step
      over (`DECISIONS.md` 2026-08-04). Neither the 7–100 range nor the derived
      37 may be called "the City's road service life"; the statements never use
      that language.
  - **Folded in 2026-12-30: T-18.** The release audit recommends closing this as keep 50: the City page's own 3% and 6% figures fit only the long life (`docs/FINDINGS_roads_release.md` §4).

- [ ] **T-82. THE RATIO AND USES PRISMS STILL PICK THE HOOD BEHIND THEM — same defect
  as the band prisms (fixed 2026-08-17), but the fix needs a call on OPACITY
  first.** Measured at pitch 55 over the U of A: hovering up a `ratio-extrusion`
  ghost prism returns `hood-hover :: RIVER VALLEY VICTORIA` / `WÎHKWÊNTÔWIN` —
  the flat hood layer beneath, not the prism the cursor is on. Uses' optional
  residential prisms are the same shape of problem.
  - **Why it was not fixed with the bands:** both layers ride
    `state.prismOpacity` (ratio's default is the 5% *ghost*; the slider reaches
    0). ⚠️ **A pickable prism at opacity 0 hijacks hovers over what looks like
    empty air** — the Services comment already names this trap ("an opacity-0
    layer would still tessellate, draw, pick, and highlight").
  - **The question is Peter's:** should a ghost prism own the hover at all? On
    `ratio` the ROADS are the subject and the prisms are context, so picking the
    prism may be the wrong answer even when it works. Options: always pickable;
    pickable only above some opacity; leave as is.
  - The band fix needs none of this — those prisms have no opacity control and
    the hood beneath them is deliberately blank.
  - Precedent + measurements: `docs/SPEC_revenue.md` "The banded prism is its own
    hover target", `docs/DECISIONS.md` 2026-08-17.

- [ ] **T-83. The citywide budget panel is EXPERIMENTAL and full-build-only — decide
  whether it stays, and on what terms.** Built 2026-08-16 (`#budget`,
  `scripts/export_budget_ranked.py`, `web/data/budget_ranked.json`,
  `verify-budget-panel.js`, 26 checks). It ranks the FY2026 approved operating
  budget by branch: 43 service branches, then 5 that deliver no service.
  - **Peter's call, three separable questions:** does it stay at all; does it
    leave `/full/`; and does it get a phone form. Today it is **desktop-only by
    decision** — a 400px readout in a ≤390px column, and the slot it borrows
    (`#millrates`) re-parents into `#title` on a phone, so a phone form is a
    design question, not a width tweak.
  - ⚠️ **It is NOT a lens and must not be made one** — citywide totals, no
    neighbourhood dimension, nothing to draw. `DECISIONS.md` 2026-08-16.
  - ⚠️ **Its data does NOT ride the weekly refresh** and must not be wired into
    it: an *approved* budget moves ~annually (`rowsUpdatedAt` 2026-06-05).
    Re-run the script by hand after a Council budget or adjustment. The panel
    prints the SOURCE vintage, so a stale file is visible rather than silent.
  - ⚠️ **`deploy.yml` excludes `web/data/**` from deploy triggers**, so a
    regenerated JSON alone will NOT deploy — it needs a `web/**` code commit to
    carry it, or a manual run.
  - **Companion available and not built:** `m84q-ghmu` ("Approved Operating
    Budget - Revenues", 1,414 rows, same 8 columns) is the "where the money
    comes from" side. `data/DATA.md` §17's *"there is no revenue side here"* is
    true of the expense feed only. ⚠️ Worth weighing against item ▶ below —
    the revenue split (tax-funded vs fee-funded) is close to what
    `SPEC_breakeven.md` §8 item 7 is choosing between.

- [ ] **T-84. `change` does not carry the institutional treatment.** The consequence
  tier shipped 2026-08-15 on Money's prism mode and the Lab; `glass` followed
  2026-08-19 (`inst_frac` + azure cell bands, `DECISIONS.md`), leaving `change`
  as the one Money mode where the same neighbourhood is outlined-and-uncertain
  on one mode of a view and confident on another.
  - ⚠️ **THIS ITEM SAID `glass` WAS "BLOCKED ON DATA" AND IT NEVER WAS** — the
    cell-level share was one `groupby` off a join `revenue_by_zone` was already
    doing and discarding. The claim sat here unchecked from 2026-08-15 to
    2026-08-19 and would have kept deferring the work. **Re-measure a stated
    blocker before believing it**; that is now twice this file has been wrong
    about one.
  - `change` is share-of-base movement over time, a different quantity again —
    it may need its own answer rather than this one. ⚠️ **Do not assume it is
    blocked either.** Check what the change columns are derived from first.
  - ⚠️ **Re-measure before building.** The 6-hood set is `revenue_per_acre` on
    today's refresh; it moves with the roll.
  - ⚠️ **`value_per_acre` is NOT a candidate and never will be** — exemption
    changes whether a levy is collected, not what a parcel is assessed at.
    Don't "finish the job" by adding a `value_frac_inst`.
  - Full reasoning, both thresholds and the colour measurement:
    `docs/SPEC_revenue.md` "The consequence tier"; `docs/DECISIONS.md`
    2026-08-15 (the second entry, which amends the 2026-08-12 band decision).

- [ ] **T-87. ▶ THE DENSITY/INCOME CONFOUND — it applies to a lens that is ALREADY
  LIVE, and we cannot currently measure it.** Opened 2026-08-11 from the
  break-even spec review (`docs/SPEC_breakeven.md` §9).
  - **The problem:** a revenue-per-acre gap between two hoods can be an **income
    gap wearing a density costume**. Edmonton's density gradient plausibly
    tracks its income gradient, and nothing in this pipeline separates them.
  - ⚠️ **It bites the deviation lens in `/full/` NOW**, not just future work —
    that lens is *entirely* a statement about who sits above and below the
    citywide average, which is the exact reading the confound corrupts.
  - **No income or demographic data is ingested**, so today this can only be
    disclaimed, not measured. Current mitigation is the standing one: purely
    descriptive framing, never a causal claim (*"infill pays for itself"* is the
    sentence to keep out).
  - [ ] **Peter's call: ingest an income variable to MEASURE it?** ⚠️ Not free
    of hazard — a map pairing neighbourhood income with fiscal performance
    invites exactly the editorial framing this project refuses. **Measuring the
    confound and publishing the variable are separate decisions**, and the
    second one should not ride in on the first.

- [ ] **T-88. ▶ IS THE TRANSIT COST TERM ALLOCATED BY THE WRONG KIND OF DRIVER?**
  Opened 2026-08-11 (`docs/SPEC_breakeven.md` §2b-i). `cost_transit_ops_per_acre`
  distributes the ETS operating budget by **scheduled stop-events in each hood**
  — but a downtown stop's departures are consumed by people boarding from
  everywhere, so the driver is **network-shared being allocated as if it were
  site-bound**. Matters out of proportion: transit is **90.8% of
  `transport_cost_ops_per_acre`**.
  - ⚠️ **DO NOT "FIX" IT BY DELETING THE TERM.** Two things are already recorded
    against a hasty read: the figure is a **share, not a rate** (annual budget ÷
    mean-weekday count — meaningless as a unit, exact as an allocation), and the
    locked framing is **demand-allocation-of-a-fixed-budget**, defensible when
    published as such (`DECISIONS.md` 2026-08-03).
  - **The narrow question:** is *where service is supplied* an honest proxy for
    *who consumes it* at neighbourhood grain? Supply-side is all the data
    supports — **no stop-level ridership exists**, citywide-monthly only
    (`DECISIONS.md` 2026-07-11) — so the live options are relabel, move to the
    break-even residual while the Services lens keeps it as-is, or leave it and
    state the limit.
  - **Does not block the cost register.** Its own decision.

- [ ] **T-89. ▶ BREAK-EVEN LENS — STILL NO CODE, BUT THE MEASUREMENT IS DONE.
  `docs/SPEC_breakeven.md`; FOUR decisions in its §8 now block all code (#2
  name, #4 residual, #5 revenue scope, #6 transit).** Opened
  2026-08-11 (Peter: pipelines per cost category, improved one at a time,
  composing into a per-hood break-even that stays in the Lab and might one day
  reach specialists). **§4 Tasks 1 and 2 executed 2026-08-13 (PR #208, merged) —
  §4a holds the result.**
  - ✅ **§8 #1 + #7 SETTLED 2026-08-23 (Peter): OPERATING basis, OPERATING-ONLY
    denominator.** Coverage reads **15.5% ($473M / $3,055.2M), not 12.3%** —
    the earlier $3,846M/12.3% figure used the full tax-supported budget and is
    superseded. `DECISIONS.md` 2026-08-23.
  - ⚠️ **THE NUMBER IS COMPUTABLE TODAY AND WOULD BE WRONG IN A KNOWN
    DIRECTION.** Revenue modelled $2,715M against $473M of cost on the
    operating basis — **15.5% of the City's $3,055.2M operating-only budget**
    — so the lens would report **every hood running a 5.7× surplus**,
    by roughly the same factor everywhere, which is exactly what makes it look
    plausible. **Coverage is therefore the product, not a caveat**, and must be
    computed and printed wherever the number is.
  - ✅ **TASK 1 + TASK 2 DONE 2026-08-13 — the register is measured and the head
    is SHORT.** FY2025 tax-supported (pinned to match `ASSESSMENT_YEAR` and to
    stay inside the 2018–2025 naming era): **$3,855.9M, 656 rows, 144 programs —
    and the top 25 programs are 76.5% of it.** Order: **Police $597.2M (15.5%)**,
    Transit `OPS/ETS - Bus and LRT` $449.1M, Tax-supported Debt Charges $221.0M,
    Fire `CS/FRS - Operations and Training` $208.2M, **Alley Renewal $174.4M**.
    Full table in `SPEC_breakeven.md` §4a. ⚠️ **Parks is NOT its own line** — it
    is bundled with roads inside `OPS/PARS - Infrastructure Operations`.
    (FY2025 only. FY2026 has `Parks and Urban Forestry` $82.0M, and the
    $174.4M "Alley Renewal" is the whole Neighbourhood Renewal branch:
    `docs/SPEC_cost_gaps.md` §1.)
  - ⚠️ **▶ POLICE IS THE TOP LINE, HAS NO DRIVER, AND IS BIGGER THAN EVERYTHING
    CURRENTLY MODELLED PUT TOGETHER** ($597.2M vs $473M). **Do not reach it by
    working down the ranked list.** Allocating it by any spatial driver produces
    a per-neighbourhood policing-cost map, and **the driver choice would be doing
    the arguing** — a far more charged artifact than a roads-cost map. Its own
    decision, and an editorial one before it is a data one. ⚠️ **"Find better
    data" was checked 2026-08-23 and does not escape this** — EPS's crime
    dataset is real and joinable, but its publisher anonymizes locations
    specifically because per-area comparison is unreliable, so adopting it
    would import a documented bias rather than resolve the gap.
    `docs/ANALYSIS_BACKLOG.md` §14.
  - ✅ **§8.7 SETTLED 2026-08-23 (Peter): OPERATING-ONLY denominator,
    $3,055.2M — coverage reads 15.5%, not 12.3%.** Decided together with §8.1
    (basis) because the two can contradict each other made separately. The
    full-budget denominator would have been the §3 basis-mixing failure sitting
    **in the coverage ratio rather than the composite** — the worse location,
    because §6 puts coverage on screen wherever the number is. `DECISIONS.md`
    2026-08-23, `SPEC_breakeven.md` §0/§8.
    - ⚠️ **CAPITAL IS NOT A SYNONYM FOR UNALLOCATABLE — disclosure debt, not a
      closed question.** `Alley Renewal` **$174.4M** is per-neighbourhood
      infrastructure renewal on the **lifecycle** basis the roads term already
      uses — plausibly the most spatially-allocatable line in the whole budget,
      and a larger register entry than anything shipped except transit. **The
      genuinely hard part is the ~$400M of debt service**, not "capital". Must
      not silently drop out of the register once lifecycle-basis work exists.
  - ⚠️ **THE SILENT KILLER IS BASIS MIXING.** Lifecycle $50/road-m/yr vs
    operating $9.32 — same metres, 5.4× apart (10.8× before the 2026-09-06
    re-scope). The composite must HARD-ERROR across bases, not warn. ⚠️ **The
    gap SHRINKING is what makes this more dangerous, not less** — two numbers
    5× apart look more like a plausible sum than two 11× apart.
  - ⚠️ **The revenue half is not the solid half either** — $2,715M modelled vs
    $2,318M budgeted (17%), the ~$125.4M institutional question is open with
    unknown direction, and levy is not all the revenue funding that budget.
  - ~~Decide the publication gate before the number exists (§8.3).~~ **SETTLED
    2026-08-11** — no separate gate; the Lab is full-build-only and `beta`, so
    the requirement collapses into §6's *coverage renders wherever the number
    does*. ⚠️ **Do not re-open** (`SPEC_breakeven.md` §8 item 3).
  - ⚠️ **THE FETCH IS NOT LAPTOP-ONLY — that blocker was false and had parked
    this task since 2026-08-04.** `budget.edmonton.ca` returns **HTTP 200 from
    the Oracle box**; only `www.edmonton.ca` is blocked. Corrected in
    `data/DATA.md` §17 and `SPEC_breakeven.md` §4. The three real quirks still
    bite: program names do not survive two re-cuts, every figure is gross
    (`account_type` is `Expenses` only), portal and PDF differ (+1.31% on Parks
    and Roads; 0.26% on the tax-supported total).

- [ ] **T-90. THE LAB IS OPEN AS A CONTAINER — one experiment in it, and the only
  thing left is PETER'S CALL on whether it graduates.** The phone check closed
  2026-08-15 (eyes-on, PR #207). Built 2026-08-11 (`DECISIONS.md` ×2 same date;
  `verify-deviation.js`, **59 checks green** as of 2026-08-12). A full-build-only
  top-level `#views` button holding unfinished lenses, currently just the
  deviation lens ("vs peer average"), which re-centres the revenue map on its
  peer group's average **per developed acre** and extrudes the deficit half
  BELOW the ground plane.
  - ⚠️ **9 institutional hoods draw NO PRISM** (15 until 2026-08-15, when share
    stopped deciding the geometry) — replaced by two white outlines, one per
    scenario (levied / exempt), asserting no value. The outline colour is
    **achromatic by rule, not by taste**: amber shipped first and measured
    **ΔE 9.5 against the deficit orange under NORMAL vision** (hard floor 15),
    so the *unknown* hoods read as *below average*. Blue was rejected too — a
    cool hue leans toward the teal surplus pole. Verify pins `R === G === B`,
    not a hex. ⚠️ **The rule is local to this lens** — Money uses azure
    `#2ec4ff` against its near-white sequential peaks.
  - ⚠️ **`exempt` is NOT always the lower end** (EVERGREEN +$87, RIVER VALLEY
    CAMERON +$842); a first verify check assumed it was and was wrong, the code
    was right. **Since 2026-08-15 no inverted band is ever DRAWN, and that is
    structural**: inversion needs the hood to lose less than the average's
    $1,303/acre, so its span is under $1,303 against $21,470/$48,047 clamps —
    Δt < 0.061, never the 0.25 required. Both facts are asserted separately, so
    the inversion cannot quietly disappear from the data.
  - ⚠️ **Read both decisions before touching it.** The sub-lens it ships
    without (rate-adjusted revenue per acre) was refused *on measurement*, not
    on taste, and the numbers to re-supply if anyone asks again are recorded.
    The second decision is why an experiment must keep its own state.
  - **ADDING AN EXPERIMENT IS ONE LINE** in `LAB_EXPERIMENTS` plus its view
    (a branch in `buildViewLayers` / `primaryRow` / `viewTooltip` /
    `refreshLegend` and a `VIEWS` entry). The picker renders from the registry
    and reveals itself at 2+, so the second one costs no chrome work.
    ⚠️ **Give it its OWN state, never Money's** — that is the whole reason the
    container exists, and the failure it prevents is silent.
  - _1 closed sub-item moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [ ] **Peter's call: does the deviation lens ever leave the Lab? THE CASE
    FOR IT GOT STRONGER 2026-08-12 and the old reason to doubt it is GONE.**
    It was marked `beta` partly because it was rank-identical to the Money map.
    On the developed-acre denominator it is **not**: Spearman 0.900, 242 of 358
    hoods moving >10 rank places. It now carries information Money does not.
    ⚠️ **It also changed what it says** — 21% of hoods below average became
    **63%** — so the question is no longer "is this thin?" but "is this the
    headline?". Still no opinion recorded; `beta` and full-only until Peter
    calls it.

- [ ] **T-92. A TRUE BIKEWAY LIFECYCLE $/m/yr STILL DOES NOT EXIST** — the residue of
  Stage 2, which shipped 2026-08-03 on an **operating** basis instead. All three
  cost terms are maintenance + snow with **no capital replacement**, because the
  figure offered as a lifecycle rate was not one.
  - ⚠️ **Do not re-propose $178/km/yr.** It is an operating-maintenance line.
    Falsified four ways in `DECISIONS.md` 2026-08-03 and recorded in
    `city_unit_costs.json` → `bikeway_ops.rejected_lifecycle_reading`; the
    shortest version is that the same source puts snow clearing on the same
    network at **113× it**.
  - ✅ **THE CAPITAL HALF IS DONE (2026-08-04, on the laptop).** Bike Plan
    Implementation Guide §1.2 **Table 3** → **$452,065/km** blended
    (bands $365k–$790k by urban form), construction-only. Verified rather than
    relayed — every row's implied $/km sits inside its own stated band and the
    $190.8M City-borne subtotal reconciles. Recorded as `bikeway_capital` in
    `city_unit_costs.json`, **deliberately INERT** (nothing reads it; it is $/km
    of asset value, not a rate). **Do not re-hunt this source.**
  - ⚠️ **WHAT IS ACTUALLY BLOCKING: A SERVICE LIFE, AND EDMONTON PUBLISHES
    NONE.** Searched 2026-08-04 across the Development Impact page, both Bike
    Plan PDFs, the 2025 Infrastructure Report, the Infrastructure
    State-and-Condition / Inventory / Tools pages and the 2023 Capital Asset
    Management Audit. The Bike Plan's action **9.6.2(a) is to *"establish"* a
    bikeway asset-management program** — the City says outright it does not have
    one. **This is not a search that was done badly; it is a number that does
    not exist publicly.** Reopening it means a FOIP/direct-contact route, or
    Peter choosing a life by decision the way he chose 50 years for roads.
  - ⚠️ **Two shortcuts around the missing life are already closed off.** (a) The
    sidewalk page's *"amortized for 20 years"* is a **local-improvement levy
    term, not an asset life.** (b) The **~3% set-aside rule does not transfer**
    — at roads' implied 3.33%/yr the allowance is $15,069/km/yr, but measured
    `bikeway_ops` is **$20,278/km/yr, 1.35× the whole allowance** before any
    renewal. Both recorded in `bikeway_capital`.
  - **For scale, if it is ever derived:** across a 20–50 yr life the answer is
    **$29–43/m/yr, i.e. 0.6–0.9× roads' $50** — the result is insensitive to the
    life because the $20.278/m/yr ops floor dominates. Compare the rejected
    reading's **1/281×**. ⚠️ These are illustrative, **not a shipped number**.
  - **Only then** can a lifecycle bikeway term sit beside `svc_cost_per_acre`'s
    lifecycle roads term. Until then the two bases stay separated by the `_ops`
    suffix, and that separation is load-bearing (~10.8× on the same metres).

- [ ] **T-93. ⚠️ `--geojson-out /tmp/x.geojson` DOES NOT MAKE A LOCAL `main.py` RUN
  SAFE.** ⚠️ **The title used to end "— the DATA VINTAGE item below says it does,
  and that advice is wrong." That framing was stale: the item below was corrected
  2026-08-07 and now says the right thing. Struck 2026-09-17 (S168); the
  technical claim underneath is unaffected and was RE-VERIFIED in code the same
  day — `ROADS_WEB_OUT`, `ZONING_WEB_OUT`, `GRID_WEB_OUT`, `DEV_GRID_WEB_OUT` and
  `TEMPORAL_WEB_OUT` are hardcoded `ROOT / "web/data/…"` constants with NO CLI
  flag, so only `--geojson-out` and `--png-out` can be redirected at all.**
  The flag redirects only the main GeoJSON. A full run on 2026-08-03 still wrote
  `roads.geojson`, `zoning.geojson`, `value_grid.json`, `dev_grid.json` and
  `temporal.json` into `web/data/` from 2026-07-06 raw data — the exact rollback
  that item exists to prevent. Caught by `git status` immediately after and
  restored from HEAD; **nothing was committed**.
  - **Fix:** give the auxiliary web exports their own out-dir, or one `--out-dir`
    they all honour. Until then the real mitigation is
    **`git checkout -- web/data/` after any local `main.py`**, and the DATA
    VINTAGE item below should say so instead of what it currently says.
  - **Folded in 2026-12-30: T-96.** A local `main.py` rebuilds the map from whatever is in `data/raw/`; committing that rolls the site back. Commit pipeline code only and let the weekly refresh add columns, or run `scripts/download_data.py` first.

- [ ] **T-94. DEFERRED TO A LAPTOP — the minimum colour transition on state swaps.**
  Peter, 2026-08-29: *"we may do this on the laptop so I can judge it on local
  host"* — it is a **taste call that needs a real screen**, not a headless one,
  and this box has no way to judge it (three font families, none of the CSS
  stack; screenshots are the only output and they cannot show motion).
  - **Rules are already locked — do not re-derive them.** `docs/TRANSITIONS.md`
    (rules, our controls, the engine's limits) and the `DECISIONS.md` 2026-08-29
    row. This item is the *build*, and only the smallest honest slice of it.
  - **Scope, ~15 lines, one function:** `transitions: { getFillColor: 250 }` on
    `metric-extrusion`, the same on `getColor` for `top-edges` (or the roof
    outlines snap colour while the prisms fade), and a guard computing the
    duration:
    - ramp / `#coloradj` changed with metric+denominator unchanged → 250
    - Revenue ⇄ Residential $ ⇄ Non-res $ → 250
    - **everything else → 0**, i.e. exactly today's hard cut
  - ⚠️ **The bare one-liner is WRONG and looks right** — without the guard it
    also fires on Revenue→**Value**, which `TRANSITIONS.md` §2 rules a
    cross-fade, not a tween.
  - ⚠️ **`prefers-reduced-motion` needs JS here** (`matchMedia`), forcing 0. The
    existing `web/styles.css` block covers CSS only; deck.gl transitions are not
    CSS and would ignore it.
  - **NO height, NO cross-fade, NO view swaps** — height cannot animate at all
    (`TRANSITIONS.md` §5) and cross-fading needs both layer stacks alive, which
    collides on `hood-hover`/`hood-labels`. Keeping to colour is what makes this
    ~15 lines instead of a render-path change.
  - **Cost is measured, and smaller than assumed: CI is UNAFFECTED.**
    `verify-smoke.js` is the only script `refresh.yml` runs and it never clicks
    a control. Exposure is 10 local scripts that click a ramp/metric button,
    concentrated in the 6 `shot-*` screenshot ones — they would need a settle
    wait.

- [ ] **T-95. RESIDUAL from the panel/blurb fix (2026-08-02): below ~768px tall,
  Development and Infill have no left column left to give.** The placement fix
  clears the blurb in all ten states at 1440x900 and clears `#botleft` too. At
  1366x768 and 1280x720 the two longest blurbs hit `TEMPORAL_MIN_H` and the
  panel reaches into `#botleft` — Development 2px/50px, Infill **76px/124px**.
  - **No placement rule can fix it, and that is measured, not assumed:** at
    1280x720 Infill's `#title` ends at 499 and `#botleft` starts at 535, so the
    column has **36px** free. The blurb is **479px of a 720px screen**.
  - **The only remaining lever is blurb length** — Development's title box is
    442px and Infill's 479px against a **~179px median** across the other eight
    states. That was an option when this was ruled on and was not the one taken;
    it is now the *only* one that helps here. **Content decision, so it needs
    Peter.**
  - Not obviously worth doing: 1440x900 is clean, and the failure mode is the
    panel overlapping bottom-anchored chrome rather than burying content.

- [ ] **T-102. CARDINALITY GUARD — two small follow-ons (guard shipped 2026-07-28, PR #110).**
  `scripts/check_value_anchors.py` now pins the record-to-parcel *regime* in
  bands and runs in `refresh.yml` after regeneration. Both known bugs were
  re-verified as non-issues (see `AUDIT_LEDGER.md` 2026-07-28); this is
  maintenance, not a defect.
  - _2 closed sub-items moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [ ] **Optional, Peter's call: lower `STALE_DAYS`.** Currently 14 against a
    weekly cron = one missed run tolerated, two consecutive misses warn. A
    drift failure is therefore viewer-silent for 14 days. If that is too long
    for a public audience, the knob is global (`web/index.html`) and should
    move for ALL failure types at once — deliberately NOT a per-guard banner
    (`DECISIONS.md` 2026-07-28).

- [ ] **T-103. GEOGRAPHIC REFERENCE LAYERS — TIERS 2 & 3 (Tier 1 shipped 2026-07-27).**
  Tier 1 (North Saskatchewan River + Anthony Henday ring road) is live and on by
  default; see `DECISIONS.md` 2026-07-27 (×2) and `data/DATA.md` §14. The render
  seam is proven: `buildLayers()` BRACKETS `buildViewLayers()` —
  `referenceUnderLayers()` (river, bottom) before it, `referenceOverLayers()`
  (ring road, top) after — one Display-menu toggle, `verify-reference-layer.js`.
  **Which end a new reference shape belongs at is a real question, not a
  default:** the river went underneath because the hood fabric already traces
  it (set-aside valley = a river-shaped seam), so painting over glitched; the
  ring road has no such seam and is invisible underneath. What's left:
  - _1 closed sub-item moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [ ] **Tier 2 — Edmonton internal reference.** District labels (West
    Edmonton, Mill Woods, Castle Downs, Terwillegar, Southeast) + Downtown and
    Old Strathcona/Whyte Ave; major arterials as thin unlabeled lines
    (Whitemud, Yellowhead, Gateway/Calgary Trail) from the existing road feed,
    same allowlist technique as the Henday. **Label collision is DECIDED
    (2026-07-27, Peter):** feed district labels into the existing
    `visibleLabels()` declutterer with districts winning priority — do NOT add
    a second, independent label layer, or "MILL WOODS" will stack on "MILL
    WOODS TOWN CENTRE". Districts have no dataset; coordinates are hardcoded
    and placement is a design call, not a data-fidelity one.
  - _3 closed sub-items moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [ ] **Zoom-gating does not exist yet** — nothing in `index.html` gates on
    zoom today, so Tier 2/3 introduce the concept. Tier 1 deliberately renders
    at all zooms.
  - **Explicitly out of scope (decided 2026-07-27):** the Edmonton river
    valley/ravine overlay (`gis.edmonton.ca` Common_Layers 115). It is a
    regulatory development-setback polygon, not the river — drawing it near the
    water would read as "the river is this wide."

- [ ] **T-104. MOBILE USABILITY (NEW 2026-07-22 — full plan in
  `docs/MOBILE_USABILITY.md`; read it first).** ⚠️ **STALE PREMISE CORRECTED
  2026-09-16 (S166) — re-measured, not re-read.** The item opened *"phone
  rendering is unstyled for small screens (zero `@media` queries today)"*. That
  has been false for some time: **`web/styles.css` carries 6 `@media` blocks**,
  and `MOBILE_USABILITY.md` §1 now names `@media (max-width: 640px)` at the end
  of that file as the phone seam (with an `@media (hover: none)` block before
  it), while its §2 is a CONFIRMED render pass at 390×844 on a real device.
  **Do not act on the original framing — the seam exists and is in use; what
  remains is per-surface work, not the introduction of mobile styling.** The
  quick-pass order below predates the seam and is kept for its ordering only.
  Original: the top third collides — title/blurb + all six control pods stack on
  top of each other at 390 px (screenshot-verified); wide pods clip off the left
  edge. Map render + bottom legend are fine; tap-to-inspect tooltips work on real
  devices. Separation seam is clean: render is shared (one WebGL canvas), but all
  chrome/layout is isolatable behind an `@media` block with zero desktop risk.
  Quick-pass order:
  (1) add the `@media (max-width:640px)` seam, (2) fix the top-third collision
  (collapse pods + shorten the blurb), (3) stop the left-edge clip, (4) re-render
  via `tools/profiling/shot-mobile.js` + real-device check. ~~NOT greenlit for the
  approach yet (single scroll column vs bottom-sheet/hamburger — decide at step 2).~~
  ✅ **APPROACH DECIDED 2026-08-04: the single scroll column, no bottom sheet and
  no hamburger** — steps 1-4 are all closed, so this quick-pass list is a record,
  not a queue (`docs/TODO_archive.md`).
  - _1 closed sub-item moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [x] ~~**BUILD ONCE: implement the 8 regroup decisions in `web/index.html`.**~~
    **BUILT 2026-07-23 (branch `regroup-build-s65`, NOT yet on master).** One reflow:
    the top stack is now a `#controls` flex column (tier order via `order:`), Glass
    is a 2-way Money "Detail" toggle (internal view unchanged), Dev grid+spike is one
    3-way Detail selector (Neighbourhood / 100 m grid — activity / Stock age), Infill
    is a full-only Dev *mode* (`#devmode`), Industrial is a full-only `#devmetric`,
    palette + Labels moved into a "Display" accessibility popover, `Residential only`
    → `Highlight residential`. `BUILD` flag (`public|full`, `?build=public` override)
    gates the two full-only controls. Full verify-`*`.js suite green in **both**
    builds; verify + shot scripts updated to the new controls.
    - [x] ~~**⚠️ merge gate: two-build deploy plumbing**~~ — **RESOLVED 2026-07-23**
      (same branch): the emit now rewrites `DEFAULT_BUILD → public` for the root
      copy, so merging `regroup-build-s65` to master ships the *public* controls to
      the site root. **Branch is now safe to merge** (review + merge is Peter's call).
    - [ ] **THEN mobile CSS** (below) reflows the *final* grouping (inherits the flex
      column + Detail selectors — the structure-before-mobile payoff). *Partly done:*
      move-1 shipped 2026-07-24 (`@media` seam, collapsing title, bounded control
      column) and the `#views` **size** half of the "under-reads as primary" concern
      is fixed 2026-07-25. **Still open: the `#views` POSITION question** — it's
      still a thin strip at the very top. ⚠️ **It used to ride on the move-2 /
      bottom-sheet fork; that fork was REFUSED 2026-08-04**, so position now needs
      its own proposal if it is ever revisited (`MOBILE_USABILITY.md` §3).
    - [x] ~~**Regenerate `docs/LENS_INVENTORY.md`** from the rebuilt wiring.~~
      **DONE 2026-07-25.** Rewritten from the code (not patched): two-build table,
      4/5 views with Glass as Money's `#moneydetail` mode and Infill as
      Development's `#devmode` lens, the three different "doesn't apply here"
      behaviours (`#toggle` hides / `#lens` hides / `#coloradj` greys), per-view
      data gates, combination counts, and a code-anchor table. Every row of the
      matrix was **probed against the live site** in both builds, not inferred.
    - [x] ~~**`CONTROLS_MATRIX.md` §2–§5 still stale.**~~ **DONE 2026-07-25.**
      §1–§5 rewritten against the probed live behaviour: 4/5 views with the two
      internal modes named, the Options-fold structure (T2+T3 both live inside
      `#optpanel`, folded by default ≤640px), corrected §4 rows, and a §5 split
      into **still-open (numbered 1–7)** vs **resolved-by-the-regroup (original
      letters kept, because `DECISIONS.md` cites "§5.G"/"§5.A/B"/"§5.F")**.
      §7 reframed from "not yet on master" to merged & live.
    - [x] ~~**Two stale code comments in `web/index.html`**~~ — DONE 2026-07-26,
      folded into PR #96 rather than spending a deploy on a comment-only diff.
      All three siblings now agree that `devGridOfferable` excludes **only**
      Industrial. `CONTROLS_MATRIX.md` §6 closed out.
  - _1 closed sub-item moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [ ] **Selective/partial data regen (DEFERRED — `SPEC_deployment.md`
    "Two deploy paths").** Teach the *data* run which datasets a change needs so
    even a refresh skips untouched sources. Signal exists (`rowsUpdatedAt` per
    dataset) but needs raw-file caching across CI runs, and the weekly cron sits
    right on GitHub's 7-day cache eviction. ⚠️ **The stated payoff was measured
    2026-09-21 and does NOT hold: roads and zoning are not static.** Row-level
    `max(:updated_at)` — not the metadata field — puts Road Network at
    2026-09-19 and zoning at 2026-09-14, i.e. the same cadence as permits
    (2026-09-19); the old claim of *"roads static 2+ mo"* is falsified. The
    genuinely static sources are the **GTFS feeds (93–153 d)** and the **school
    locations (139–151 d)**, so a partial-regen design has to be pointed at
    those instead, and they are small. Real fragility, now with a smaller
    payoff — separate project, not started.
  - **Folded in 2026-12-30, for one session on a real phone:** the Services panel and its folded default state, by touch (T-86; layout already measured clean at 390/360/320 px); tap latency with the lit selected prism, using the S210 checks in `docs/MOBILE_USABILITY.md` §2b (T-50; it added ~100 s to `verify-peek`); flicker or gaps in the flat and grid layers (T-129).

- [ ] **T-106. INDUSTRIAL & NON-RESIDENTIAL LENS FAMILY (NEW 2026-07-18 — full plan in
  `docs/SPEC_industrial.md`; read it first).** Two tracks: A = non-res
  decomposition inside the existing hood/grid frame; B = citywide-aggregate
  regional context from Alberta Municipal Affairs sources (OGL-Alberta,
  established fetch pattern — extends `fetch_fir_debt.py`; NOT the parked
  per-parcel regional lens above, which stays parked untouched). Tone rule is
  stricter here — descriptive only, see the spec. Build order A1 → A3 → A2 →
  B2 → B1 → B3:
  - _2 closed sub-items moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [ ] **A2 — Shovel-ready industrial land:** `stt5-pzaa` (annual snapshots
    2016–2023, `servicing` field, centroids); absorption computable from
    snapshot diffs; display undecided. ⚠️ **ITS INPUT IS STALE — 19 months at
    S166, 21 now.** Rows have not moved since **2025-02-19**; controls run the
    same minute proved the portal was fine (`qi6a-xuwt` 2026-01-12, `pwis-wc4c`
    2026-04-29). This is `archived-tables-still-answer` exactly.
    - ✅ **THE retired/annual/defective QUESTION IS CLOSED — 2026-09-20 (S179):
      DEFECTIVE, now `docs/DATA_ISSUES.md` §7** (its first row with neither a
      notebook nor a draft). It declares `Update Frequency: Annually` with no
      deprecation signal of any kind, yet the City published the **2023 and
      2024** editions of the report behind it — the 2024 PDF created
      **2025-12-17**, ten months after the dataset's last touch. The report
      index `k8bn-rfq9` is frozen the same way (newest `year` 2022, touched
      2025-02-13, six days earlier), so it is one workflow lapse, not one table.
    - ⚠️ **BEFORE BUILDING ANY ABSORPTION SERIES: the methodology broke inside
      the missing gap.** Vacant and reserved industrial land were *"previously
      combined (2020-2023)"* and are split from 2024 on (2024 report, footnote
      4). The dataset carries the **old combined** definition — its 2022/2023
      totals are 6,655.6/6,628.5 ha against the reports' 6,715/6,687 ha, a
      stable ~59 ha offset confirming the same series. The 2024 report's vacant
      figure is **1,878 net ha**. **Continuing one with the other manufactures a
      72% collapse that is purely definitional.** Any series built here ends in
      **2023**, on the old definition.
    - ⚠️ **The report does not answer the question this sub-item is named for**
      — footnote 1: *"This report does not include data on shovel-ready lands."*
      `servicing` is the only shovel-ready proxy either source offers.
    - **A successor may be coming:** the 2024 IIAP (p.21, quoted in the report)
      commits to *"establishing a vacant land inventory data set"*. Check for it
      before ingesting this one.
    - ✅ **Blocker retired:** the report PDFs were recorded as "laptop-gated from
      the Oracle box"; all three downloaded here 2026-09-20 and
      `www.edmonton.ca/growthanalysis` returns 200.
  - [ ] **A4 — Assessment-lag methods note:** Nov 29 2024 council memo
    attachment (Table 1, permit→assessment 3–5 yr lag) — edmonton.ca fetch.
    ⚠️ **THE 2026-09-20 FALSIFICATION WAS ITSELF WRONG — re-tested 2026-09-21.**
    `pub-edmonton.escribemeetings.com` does return **200 at its root**, which is
    all that was checked; the **document endpoint** does not.
    `filestream.ashx?DocumentId=244141` returns **Cloudflare 403** from this box
    via **three independent clients** — urllib+certifi, WebFetch (a different
    network path), and headless Chromium with a real browser fingerprint — so it
    is an IP-level block, not a user-agent one. `/Documents/244141` 404s, which
    proves the 403 is a decision rather than a generic wall. **The memo is
    Peter/laptop after all** (doc id `244141`, found via search; the IIAP 2024
    update is `226110`/`226107` and the 2025 update `262705`, all the same
    endpoint). ⚠️ **Test the exact DOCUMENT, not the host** — the 2026-08-13
    lesson was "test the exact host, not the domain", and this is the same error
    one level further down.
  - [ ] **B2 — Regional non-res mill rates:** `2026_Tax_Rates.xlsx` on the FIR
    page (verified live) + yearly workbooks; 6 municipalities; reviewed JSON.
  - [ ] **B1 — Regional non-res assessment share:** FIR/SIR + equalized
    assessment XLSX (2024–26 verified on open.alberta.ca — NOT PDF-only);
    rebuild the published-share-series discrepancy from primary data.
  - [ ] **B3 — Industrial-areas context map:** illustrative. ⚠️ **Its stated
    blocker is gone (checked 2026-09-21):** the municipal boundary layer was
    sourced and shipped on 2026-08-03 (`DECISIONS.md`) — `web/data/reference.geojson`
    carries 15 `t="boundary"` outlines including the four counties **and
    Industrial Heartland itself**, which is the context this item wanted. What
    is left is the map, not the source.

- [ ] **T-109. GROWTH INFRASTRUCTURE FINANCING PANEL ("Debt Lens") — NEW 2026-07-14
  (brief: `docs/fable_brief_debt_lens.md`; scoped to these tickets same day).**
  From Peter's planning conversation; full research backing lives in claude.ai
  project knowledge (`Edmonton_Growth_Infrastructure_Financing__Feasibility...`),
  NOT in this repo — the brief is the authoritative in-repo doc. **Scope decision
  LOCKED (→ DECISIONS.md 2026-07-14): NO debt-per-parcel/neighbourhood map** —
  citywide debt isn't spatially attributable in public data. Two clearly-labelled
  components instead: (1) spatial growth-area financing transparency panel,
  (2) non-spatial citywide debt context. Framing = "financing transparency", NOT
  "debt attribution" — explicit in UI copy (load-bearing methodological claim).
  **Reachability probed 2026-07-14 (Oracle box):** doniveson.ca IIMP PDFs 200,
  open.alberta.ca FIR page 200 — D2/D5 data is Oracle-doable; only D0's bylaw
  map exhibit is edmonton.ca/laptop-gated.
  **⚠ INTERACTION PREREQ (all display tickets D1–D5-chart):** the app has **no
  sidebar** — ⚠️ **THIS PREREQ IS DISCHARGED. Corrected 2026-09-16: it was true
  2026-07-14 and a pinned click→panel surface has since shipped** —
  `applyHoodMode`, `#hoodmode-btn`, a two-gesture touch gate (DECISIONS
  2026-07-31), and panels on the temporal, services and development lenses.
  **D1–D5 are NOT blocked on designing an interaction; they build into the
  existing panel.** The original text, kept because it is what the tickets below
  were written against: there is no click→panel surface at all; interaction today is
  hover-tooltips only (S54 learning). Every "sidebar entry / extend the existing
  sidebar UI" phrasing below is aspirational shorthand from the brief, NOT an
  existing surface. **A new click→panel interaction must be designed and decided
  (Peter's call) before any D-series display work can start.** Read the phrasing
  below as "which content goes in that panel", not "add to a panel that exists".
  Tickets, build order:
  - _2 closed sub-items moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [ ] **D1 — levy performance mini-viz.** Cumulative levy collected vs the
    ~$26M single-facility cost, per catchment (simple bar/ratio — makes the gap
    immediate). Figures in the brief (2022–2024 annual reports; cumulative
    $3.83M end-2024, **zero halls levy-funded**). Use the 2024 **Table 6.1**
    figure ($3,033,592), footnote the exec-summary discrepancy ($3,259,866).
    Headline finding to make visually obvious: **Edmonton levies developers for
    fire halls ONLY** — no trunk roads/water/sanitary/storm levy (vs
    Calgary/St. Albert $170K–$270K/ha) — "1 of 5 essential services levied".
    Small manual dataset → reviewed JSON input (mill-rates pattern).
  - [ ] **D2 — IIMP financing split** (extends the Decoteau/HHR/Riverview
    annotation item above — primary source now located, Oracle-reachable). Add
    the developer-vs-City split to the Decoteau/HHR/Riverview click→panel content:
    developer $3.806B (drainage $2.351B + transportation $1.455B) vs
    City/Province $1.362B, net ~$1.4B 50-yr shortfall — 2016 projections,
    **label as projection, not actual**. **Needs the click→panel interaction
    decided first (see INTERACTION PREREQ above — ⚠️ **DISCHARGED 2026-09-16,
    the panel exists**).**
  - [ ] **D3 — Blatchford contrast case study.** 4th panel entry, same content
    pattern: the infill counter-example to the 3 greenfield areas —
    self-liquidating "debt recoverable" financing (Policy C597A), DESS
    district energy, $23.7M federal SREPs grant, own levy catchment
    ($32,813/ha, already in the D0/D1 table).
  - [ ] **D4 — sanitary trunk callout** (one-line panel text, NOT mapped —
    no clean basin boundaries confirmed): SSTC/EA charges paused May 2024;
    growth trunk sanitary currently funded from the accumulated ratepayer
    reserve, not active growth charges (figures in the brief). ⚠️ **The pause
    has a stated end and the copy must not outlive it (checked 2026-09-21):**
    the City says it runs *"for the duration of the Sanitary Servicing Strategy
    Fund Transformation project… expected to be completed by Quarter 1 2027"* —
    so a panel line reading *"currently"* goes wrong roughly two quarters out.
    Write it with the date in it, or don't ship it before re-checking
    `edmonton.ca/city_government/utilities/sanitary-servicing-strategy-fund-transformation`.
  - [ ] **D5 — Component 2: citywide debt context chart (non-spatial).**
    Separate panel/chart, labelled "citywide, not neighbourhood-specific" —
    never a map layer. Headline 2025: $4.6B outstanding, 69% of the
    tax-supported debt-servicing limit (DMFP ≤18%/≤21% limits in the brief).
    - [x] **Data layer DONE 2026-07-14**: `scripts/fetch_fir_debt.py` →
      committed `data/fir_debt_series.json` — Edmonton + St. Albert +
      Strathcona County, **2003–2025** (a year further than the brief
      expected: the 2025 FIR is out, Edmonton total debt $4,592,150,000 =
      the brief's "$4.6B" headline, directly sourced). All four Schedule AA
      fields (debt + limits + servicing). Manual-reviewed-input pattern;
      anchor cross-checks + neighbour-band sanity; Strathcona-2013 $000s
      source quirk corrected + documented. DATA.md §11. +10 pytest (328).
      NB the FIR limit is the MGA regulation limit — Edmonton 2025 = 59.3%
      of it; the brief's "69%" is the DMFP servicing limit, a different
      denominator (quirk documented in §11).
    - [ ] **Display/chart** — undecided design (where does a non-map panel
      live in the UI?); Peter's call before building.
  - **Out of scope (locked in the brief):** any spatial allocation of the
    $4.6B; S&P rating detail / CCBF/MSI/LGFF; Local Improvement levies
    (genuinely parcel-level but not open data — future phase, needs
    FOIP/per-bylaw scraping).
  - **Folded into D2 2026-12-30: T-108.** Three growth areas only (Decoteau, Horse Hill, Riverview), labelled as a 2016 multi-decade projection. Never blend it into the colour layer or a recurring-cost lens, and never extrapolate to other neighbourhoods. Verified figures and sources: `docs/FINDINGS_iimp_growth_areas.md`. Check first whether the City's 2026 operating-impact-of-capital report restates them.

- [ ] **T-110. DEVELOPMENT & INFILL LENS family (NEW 2026-07-12 — full plan in
  `docs/SPEC_development.md`).**
  ⚠️ **Stock age was WITHDRAWN from this lens 2026-07-27** (Peter: not
  working well as an option) — see `DECISIONS.md`. The UI and render path
  are gone and `verify-age-spikes.js` is deleted, but `median_year_built`
  still ships in `value_grid.json` and
  `FINDINGS_stock_age_spike_scaling.md` still holds the scaling work, so
  a different presentation would not start from zero. Anything below that
  assumes a 3-way Detail selector is stale.
  Permit-based "where is building actually
  happening" lens family, the direct answer to what `FINDINGS_growth_servicing.md`
  could only proxy with median building-stock age. Data verified live 2026-07-12:
  General Building Permits `24uj-dj8v` (243k rows, 2009→now; has `units_added`,
  `work_type` new-vs-reno, `building_type`, `neighbourhood` UPPERCASE-matches-ours,
  lat/long, `construction_value`). Build one minimal cut of each lens to *see it*
  before designing the next. Three locked decisions (Peter, 2026-07-12) →
  DECISIONS.md: (1) activity = choropleth, (2) infill = suitability×activity
  mismatch shown both ways, (3) combined cost side = city service cost (not
  permit construction_value).
  - _1 closed sub-item moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [ ] **Lens B — Suitability × Activity mismatch, PHASE 2 — SHIPPED; only the
    optional refinement below is still open** (verified 2026-09-16: `far` is
    served, `tools/profiling/verify-infill.js` exists, the Infill view is live).
    Signed diverging
    metric `z(suitability) − z(activity)`: two views off one scale — suitable-
    but-quiet (opportunity) AND less-suitable-but-building (Peter's flip).
    - [x] **Suitability proxy LOCKED 2026-07-13 (Peter): built FAR** (`far` = Σ
      floor area ÷ deduped lot area/hood; low FAR = underused). Backend column
      DONE — `load_property_info` loads `gross_area`, `build_hood_lot_acres`
      emits `far`, `join_and_calculate` carries it into geojson + SLIM
      (unsuppressed by LOW_PARCEL_FRAC); +7 tests, 318 green. DECISIONS.md +
      SPEC_development Lens B + DATA.md §2.
    - [x] **Web `Infill` diverging view DONE 2026-07-13:** `z(suitability) −
      z(activity)` = `−(z(far)+z(activity))` computed live (responds to the
      units/permits × 5yr/3yr pickers); one dark-centred diverging plane (teal =
      suitable-but-quiet, orange = building-where-less-suitable), set-aside
      EXCLUDED from the z population (358 hoods kept). DECISIONS + SPEC_development.
    - [x] **Asymmetric residential opportunity gate DONE 2026-07-13:** a prototype
      showed the planned maturity gate (median `year_built`) DOESN'T fix the
      opportunity end — the pollution is structurally-low-FAR *non-residential*
      land (industrial/fringe, all decades), not new suburbs. Fix: non-residential
      hoods barred from the teal opportunity end (grey) but kept on orange/pressure
      + in the z population (keeps DOWNTOWN). Web-only, no new pipeline column
      (`infillOppSuppressed`). `verify-infill.js` 41/41. DECISIONS + SPEC_development.
    - [x] ~~**Lens B per-arm colour scaling (REOPENED 2026-07-14, handed to Fable).**
      S48 audit: the mismatch score is structurally asymmetric (suitability capped
      +0.97, activity unbounded) so the symmetric p95 clamp leaves the teal arm
      unable to saturate (0 teal vs 18 orange saturations) + median hood on the
      +0.5 verdict line. Fix (web-only): clamp each arm at its own p95 + verdict
      cut-points in `t` space. Brief: `docs/FABLE_infill_perarm_scaling.md`~~ —
      done 2026-07-14 (Fable): `clampPos`/`clampNeg` in `infillStats`, per-arm
      `infillT`, verdict cut at `t = ±0.4`; `verify-infill.js` 44/44; live on the
      next `refresh.yml` run.
    - [ ] **Lens B optional refinement (future, low priority):** one-sided
      opportunity/pressure choropleth toggles (the single diverging map already
      shows both). SPEC_development Lens B.
    - [ ] **Lens B fine-grain "Infill detail" (assessed 2026-07-14, not yet
      decided):** the z-mismatch SCORE doesn't survive 100 m grain (~88% of
      inhabited cells have zero 5yr activity — every quiet cell would read
      "opportunity"; set-aside/residential gates are hood-level constructs).
      The honest fine-grain version is the DECOMPOSED ingredients: a per-cell
      FAR texture (per-point `gross_area` + `_point_lot_stats` lot dedupe —
      `build_hood_lot_acres` keyed on cell instead of hood) under the Lens A
      permit spikes (now shipped), verdict stays hood-level. Middle path if a
      finer score is ever wanted: prototype 250–500 m cells first. Needs
      Peter's call before building.
  - [ ] **Lens C — Activity vs City Service Cost, PHASE 3 / future.** Where new
    building goes vs modeled city service columns (road/storm/water/fire per acre)
    or V2 unit-cost $/acre (laptop-gated). Two-ledger idiom of
    FINDINGS_growth_servicing made spatial. `construction_value` NOT used here.
    Depends on Lens A + V2 unit costs.

- [ ] **T-146. Utility lens leftovers (from T-111).** (a) Deferred by Peter 2026-07-07: drop
  transmission Rider T from the gas franchise base? It takes modelled $125.7M to $95.6M against
  a $95.2M actual, but the match is not proven. (b) Commercial scope needs a consumption proxy.
  (c) A display lens, if ever wanted. `docs/FINDINGS_utility_validation.md` §5.1.
- [ ] **T-147. Leftovers from release prep (from T-107).** (a) Six doc-drift fixes in
  `docs/ARCHITECTURE.md` "Reconciliation notes", dated 2026-07-09: re-check each first.
  (b) Peter's content decision S2 in `docs/security-audit.md`.
- [ ] **T-112. Deployment follow-ons (deferred, see `docs/SPEC_deployment.md`):**
  - _1 closed sub-item moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [ ] Auto-**fetch** matching `pwis-wc4c` rates for a newly detected year (the
    guard detects + holds; it doesn't self-heal). Recovery is manual: bump
    `ASSESSMENT_YEAR`, extend `mill_rates.json`, update `generate_status.py` years,
    `--clear-banner`.
  - [ ] Per-year archive filenames (`web/data/YYYY.geojson`, keep-not-overwrite) for
    the future UI year selector. ⚠️ **PREMISE HALF-OVERTAKEN — re-measured
    2026-09-16 (S166). The keep-not-overwrite ARCHIVE already exists and this
    item should not build a second one:** `data/temporal_archive.json` (74 KB,
    committed) is written by `src/load_temporal.write_archive` on every pipeline
    run, and `SPEC_temporal.md` marks it **✅ CLOSED 2026-07-28**, with
    `scripts/check_temporal_archive_year.py` guarding the year each entry is
    filed under. **What is still genuinely open is only the UI year selector** —
    and it would read that file. ⚠️ **It is NOT dead**: the temporal lens is
    per-NEIGHBOURHOOD by design (Peter, 2026-07-28: *"you mouse over and get a
    line graph … for that hood"*), so nothing recolours the whole MAP to a chosen
    year, and no year-selector control exists in `index.html` (checked). Rewrite
    the task as *"a year selector over `temporal_archive.json`"* when it is
    picked up; do not emit per-year geojsons.
  - _2 closed sub-items moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
- [ ] **T-113. Data-integrity audit follow-ons** (first run 2026-07-01, **second run
  2026-07-11** — see `docs/FINDINGS_data_integrity_audit.md`; second run covered
  all post-07-01 modules: roads/storm/water/franchise/fire/transit/lot-acre/grid.
  **No blocking findings; published numbers confirmed trustworthy.**):
  - _3 closed sub-items moved to `docs/TODO_archive.md` § "Closed sub-items lifted out of still-open parents" (2026-09-16) — they shipped; nothing open was moved._
  - [ ] (Optional, fidelity) map `MA DERELICT RESIDENTIAL` to the dedicated
    "Mature Area Derelict Residential" rate class instead of "Non Residential" —
    identical municipal rate today, differs if `rate_type` ever changes (audit T1).

- [ ] **T-114. Visual polish** (pre-existing, untouched):
  - [ ] top-cap edge colour ("not happy yet") — `RAMPS[<ramp>].edge`, **all
    three ramps** (was `TOP_EDGE_COLOR`, one value, until the palette switcher).
  - [ ] deferred zoom-out (`HOME`/`HOME_2D` ~10.2→~9.4) + the per-metric
    `elevationScale` values scaled with it (no global `ELEVATION_SCALE`).
  - [x] **light mode: REOPENED 2026-10-08, all 7 phases shipped (S220).** The plan is in
    `docs/UI.md` → Light mode → Build plan, with the calls in DECISIONS 2026-10-08.
    Phases: [x] 1 plumbing (S217, `verify-theme.js`) · [x] 2 light ramps (S218,
    `test_light_ramps.py`) · [x] 3 re-solve dependent colours (S218) · [x] 4 chrome
    tokens (S219, `test_theme_tokens.py`) · [x] 5 "brighter" copy · [x] 6 Display toggle +
    OS follow (S219, both in `verify-theme.js` reader paths) · [x] 7 `verify-smoke <url>
    light` passes on both builds (S220, A0 asserts the theme really loaded), and
    `deploy.yml` runs it on both builds (Peter yes, S220; not `refresh.yml`).

- [ ] **T-115. (Optional) exploration notebook** — work `FINDINGS_assessment_classes.md`'s
  "to visualize" list (value vs levy share by class; split-class distribution;
  per-neighbourhood exempt share). Notebooks go in `notebooks/exploration/`;
  use `NotebookEdit`. (A "use the Jupyter MCP server tools, not NotebookEdit"
  line was deleted 2026-09-16 — no such rule, and no MCP server is configured.)

- [ ] **T-116. PROPOSED (needs Peter's yes/no): the lens registry — `docs/PROPOSAL_lens_registry.md`.** ⚠️ **Nothing built; do not start it, and do not start it alongside the fix-in-place PR below.** Finishes the registry `VIEWS` already is, moving per-lens decisions out of the dispatchers field by field (title/blurb → legend → layers → tooltip → controls → ensure), six independently shippable PRs each verified by an **identical** render.
  - **The measured problem: 28 symbols branch on lens identity** (`applyView` 50 branches, `refreshLegend` 8, `buildViewLayers` 8, `viewTooltip` 7, `primaryRow` 7, `legendGradient` 6, plus a 22-symbol tail of 1–2 each). ⚠️ **The `the Lab` banner comment's own add-a-lens checklist names FIVE places — it undercounts by 5×**, and that is why lens work feels like it touches everything.
  - ⚠️ **The design constraint that rules out the obvious version:** `applyView` is an ordered pipeline, not a switch — chrome must be final before `buildLayers()` (the label sweep measures live bounding rects; two shipped bugs, SPRUCE GROVE and DEVON), `syncAmenityControls` must follow `await ensureGridData()`, and every await carries a re-entrancy guard. **So the kernel keeps the phase order and lenses contribute pure per-phase functions — NOT `lens.render()`.**
  - **Why it matters beyond tidiness:** it is the **third re-open trigger** on the `DECISIONS.md` 2026-09-05 "stay one file" decision — per-lens ES modules fall out of it for free. It is the only route by which the split becomes correct.
  - ⚠️ **Step 5 (controls) is shared desktop+mobile DOM** — read `docs/CONTROLS_MATRIX.md` first. ⚠️ **No user-visible payoff by design**; if the appetite isn't there, log the NO so this is not re-proposed every time a lens edit touches five files, and fold the 28-branch count into the Lab comment as the corrected checklist.

- [ ] **T-120. Two carry-overs from the S140 architecture audit, neither started.**
  - **Propose (don't start) the manifest change** (findings §6, data contract): serve `WINDOWS`, `CELLS` and the unit-cost values so the page stops carrying copies and `test_window_labels.py` / `verify-staleness-banner.js` stop regexing the source.
  - **The read-only JS checker in `tests.yml`** is allowed (`DECISIONS.md` 2026-09-05) but unscheduled. ⚠️ **S141 sharpened what it is FOR:** with the module flip withdrawn, parsing the extracted `<script>` block as ESM (`node --check`) is now the **only** thing that would catch a duplicate top-level declaration — 377 names, currently all distinct. It is a ~5-line step, needs no `node_modules`, and writes nothing to `_site/`.

## Done

Closed items moved out of `## Open work` live in **`docs/TODO_archive.md`** — one line each below, reasoning there.

- [x] **T-141. Permitted-scale wording (web session).** — DONE 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-138. Two app sentences from the public cold read (web session).** — 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-137. Check the July 2026 Downtown figures** — CLOSED 2026-12-31 · `docs/TODO_archive.md`

- [x] **T-18. Does not block: close "50 or 25 years" as keep 50.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-20. Does not block: size ASSUMPTIONS A9 per neighbourhood** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-22. Does not block: HOLLICK-KENYON's units since 2009 are 10.3% low by geocode** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-23. [recorded 2026-11-13: `DATA_ISSUES.md` §9, `DATA.md` corrected; send is Peter's — draft `docs/DRAFT_bug_report_permit_geocoding.md`] Does not bl** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-129. Rendering issues: take a good long look (Peter, S285, next session's first job)** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-30. Commit the transcript instrument** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-31. Cross-model read** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-32. Write the corrected `fable-session` skill as a new directory under `.claude/skills/`** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-35. PROPOSED (one line, touches a merge-gate guard so not taken unasked): `check_doc_citations.py`'s path escape hatch is DEAD CODE.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-36. ⚠️ Q1(a) BULLET 2 IS STUCK ON SEARCH — it needs a direct question to City staff. The Q1 rewrite stays HELD until it answers.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-41. Retrieval logging — decide the doc question with evidence, not argument.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-44. F1 + F2, one root — the institutional share is of the TOTAL levy, but every band and caveat reads it on the Residential and Non-residential cuts** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-47. Separate audit:** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-50. The lit selected-hood prism (#635/#636) added ~100 s to `verify-peek`** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-59. Two comment overclaims (vintage digest, `verify.js` md5).** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-61. Silent reversals in DECISIONS.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-62. Four DECISIONS rows have no pointer cell.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-63. One backticked `§2.2` citation will go red** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-64. Read the two road-cost council documents** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-68. `TODO.md` is ~89% of the loaded path — audit the 100 open boxes for stale claims; relocate closed sub-items** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-69. The exit-4 inconclusive message in `refresh.yml` names the wrong cause** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-74. CAPTURE — REPEAT LOAD RUNS on both machines, and a CONTROLLED re-run.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-75. PROPOSE-FIRST — `refresh.yml`'s token fallback hid an unset secret for months, and the secret is now load-bearing.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-77. ACTIVE — how many properties are silently absent from the published current roll? One case is proven; the population is a guess.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-80. T8 FOLLOW-UPS — the three unchecked category sets were AUDITED 2026-08-30 and none carries the 2026-08-18 defect.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-81. PETER'S CALL — should Industrial go PUBLIC now that it is grid-capable?** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-85. BUG REPORT to Edmonton Open Data — the `qi6a-xuwt` 2024/25 dropout. Gated on Peter reviewing the notebook by hand; everything else is done.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-86. The Services panel grouping was never checked on a phone.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-91. `verify-peek.js` IS FLAKY UNDER PARALLEL LOAD — reproduce before acting on a red.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-96. ⚠️ DATA VINTAGE: a local `python main.py` REGENERATES THE MAP FROM STALE RAW DATA — do not commit the result** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-97. ▶ `data/DATA.md` §1 "Tax-exempt flag" WAS FALSE — exempt institutional land IS on the taxable roll, ~$5.6B of it. CORRECTED 2026-08-07; only sub** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-98. OPEN-DATA REQUEST (DRAFTED, NOT SENT): ask Edmonton to publish the taxable/exempt liability code on `q7d6-ambg`.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-99. ▶▶ AN EXTERNAL LEVY ANCHOR EXISTS AFTER ALL — Alberta FIR Schedule MR.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-100. ▶ WHO IS MISSING FROM THE CURRENT ROLL RIGHT NOW? — 1,531 parcels / $1.11B with no current-roll match (2026-10-10; was 1,457 / $1.07B on 08-30)** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-101. PETER'S CALL: wire roll-continuity into `refresh.yml` as a SECOND guard?** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-105. PARKED: Regional comparison lens (St. Albert / Strathcona; Phase 2, not November scope).** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-107. PUBLIC RELEASE PREP (NEW 2026-07-09 — scope + rationale in `docs/PLAN_public_release.md`; read it before working these).** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-108. Decoteau / Horse Hill / Riverview capital & debt annotation (NEW 2026-07-08).** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-111. Views & lenses follow-ons — its own three asks are all DONE (verified 2026-09-16), but this stays OPEN because live work is nested under it** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-117. ⚠️ PAIRED with `AUDIT_LEDGER.md` never-audited #3 ("checks that cannot fail") — Peter deferred the audit 2026-09-06 ("later"), and this item is** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-118. ⚠️ VACUOUS-GUARD AUDIT RUN 2 (2026-09-08, S147, Fable 5.1) — `docs/FINDINGS_vacuous_guards_r2.md`. Two HIGH, both reproduced end to end; two it** — CLOSED 2026-12-30 · `docs/TODO_archive.md`
- [x] **T-119. The 42 `verify-*.js` scripts gate NOTHING, and that is how four of them stayed red for three days.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`

- [x] **T-143. Remove the `PostToolUse` hook that runs `tools/codemap.py`** — 2026-12-30 · `docs/TODO_archive.md`

- [x] **T-144. Test whether `python tools/codemap.py NAME` beats grep, and drop the lookups if it doesn't.** — CLOSED 2026-12-30 · `docs/TODO_archive.md`

- [x] **T-139. Two doc lines still said nothing re-runs the evidence notebooks on a schedule** — CLOSED 2026-12-25 · `docs/TODO_archive.md`

- [x] **T-7. Set up the claude.ai Project and press Sync (Peter).** — CLOSED 2026-12-24 · `docs/TODO_archive.md`

- [x] **T-10. "Direction unknown" was stale for the aggregate** — CLOSED 2026-12-23 · `docs/TODO_archive.md`

- [x] **T-21. Does not block: refresh the stale share-of-levy figures in live docs** — CLOSED 2026-12-23 · `docs/TODO_archive.md`

- [x] **T-2. Compare mill-rate VALUES in the monthly digest (Money-path checks F2 = published-numbers T1b M4′, open since 2026-09-15; code PR).** — CLOSED 2026-12-23 · `docs/TODO_archive.md`

- [x] **Owner runs (C3, the human mill-rate check):** — DONE 2026-12-23 · `docs/TODO_archive.md`
- [x] **T-135. The 2026 Farmland rate is published, so stop calling it assumed. ⚠️ Only after Peter has filled the C3 blind-entry sheet** — DONE 2026-12-23 · `docs/TODO_archive.md`

- [x] **T-45. F4 copy — held for a cross-model read** — CLOSED 2026-12-23 · `docs/TODO_archive.md`
- [x] **T-132. Closed 2026-12-23: ASSUMPTIONS B11 sized by tax class.** — CLOSED 2026-12-23 · `docs/TODO_archive.md`

- [x] **T-14. SETTLE BEFORE RELEASE (copy, Peter): three sentences credit the City with the operating rate and its unit.** · `docs/TODO_archive.md`
- [x] **T-15. SETTLE BEFORE RELEASE (copy, Peter): the Development grid blurb's "aren't on the grid yet (the newest permits lag geocoding)".** · `docs/TODO_archive.md`
- [x] **T-134. Falsifiers for the two browser gates, in CI.** — 2026-12-22 · `docs/TODO_archive.md`

- [x] **T-29. 3. Count tests whose expected value was copied from the code's own output — MEASURED, 0 in pytest (S304).** — 2026-12-15 · `docs/TODO_archive.md`

- [x] **T-130. 2D makes the 100 m / 50 m grid cells darker (Peter, 2026-12-13) — FIXED (PR #978; Peter confirmed 100 m + 50 m, 2026-12-14)** — 2026-12-13 · `docs/TODO_archive.md`

- [x] **T-125. Badge, pre-existing, found by the T-24 review (S281):** — 2026-12-11 · `docs/TODO_archive.md`

- [x] **T-126. Two LRT stations snap onto dead road-graph fragments, so `dist_lrt_m` never reaches them** · `docs/TODO_archive.md`

- [x] **T-24. F3 (public): the Beta badge covers the phone legend and sheet.** · `docs/TODO_archive.md`

- [x] **T-124. Move `assessment` and `property_info` to the v3 export; warn on `Deprecation`/`Sunset`** — closed S280: PR #920, refresh 47206254618 green and deployed — 2026-12-03 · `docs/TODO_archive.md`

- [x] **Run `docs/FABLE_AUDIT_money_path_checks.md`.** — CLOSED 2026-11-26 · `docs/TODO_archive.md`

- [x] **`check_doc_citations.py` never scanned `.github/` or `build_site.py`** — CLOSED 2026-11-24 · `docs/TODO_archive.md`
- [x] **Port `hooks_reminder()` into `scripts/handoff_gap.py`** — CLOSED 2026-11-24 · `docs/TODO_archive.md`
- [x] **Audit when a PR needs the whole browser suite** — CLOSED 2026-11-20 · `docs/TODO_archive.md`

- [x] **SHIPPED NUMBERS WRONG — BLOCKS RELEASE (recommended): the band, the caveat percentage and the printed range on the Residential and Non-residential cut** · `docs/TODO_archive.md`

- [x] **State the ~11% levy-vs-FIR gap in the app (About, Total blurb, notebook link)** — CLOSED 2026-11-13 (#808, `7c2f5e2`) · `docs/TODO_archive.md`
- [x] **Drop "collected" from the Ratio headline and set-aside note** — CLOSED 2026-11-13 (#808, `7c2f5e2`) · `docs/TODO_archive.md`
- [x] **Non-residential blurb no longer names institutions as payers** — CLOSED 2026-11-13 (#808, `7c2f5e2`) · `docs/TODO_archive.md`

- [x] **F5: eight verify scripts were red on master — all eight fixed (S253)** — 2026-11-20 · `docs/TODO_archive.md`

- [x] **THINK ABOUT — a record for revenue-delta triages.** — 2026-11-19 · `docs/TODO_archive.md`

- [x] **Ratio amber on set-aside land — decided and applied 2026-11-10 (S243): a one-line explanation replaces the bars there (COPY_DECISIONS F5).** · `docs/TODO_archive.md`
- [x] **Unmatched-permit-name guard — built 2026-11-10 (S243): `scripts/check_permit_names.py` files a `permit-names` issue, never fails the build.** · `docs/TODO_archive.md`
- [x] **CHAPPELLE's units since 2009 were 28 low — fixed 2026-11-10 (S243): the City's respelling `CHAPPELLE, HERITAGE VALLEY AREA` is keyed beside the old one.** · `docs/TODO_archive.md`
- [x] **`verify-theme.js` cannot run through `verify.js` — fixed S240 (it cuts the page off the URL it is handed).** — 2026-11-08 · `docs/TODO_archive.md`
- [x] **#742's mirror-fallback tests in `tests/test_build_reference_layers.py` cannot fail — fixed S240; each new assertion fails under its mutant, the old on** · `docs/TODO_archive.md`

- [x] **`verify.js --serve <root>` — built S227 (#725, merged): serve on a free port, md5-check the root, run, kill by pid.** · `docs/TODO_archive.md`
- [x] **Delete the four stray probes — done S227 (#724, merged).** · `docs/TODO_archive.md`
- [x] **PETER'S CALL — two coupled phone-layout defects in the EXPANDED title card** — CLOSED 2026-10-17 · `docs/TODO_archive.md`

- [x] **Clean full rebuild of `reference.geojson` confirmed byte-identical** — CLOSED 2026-10-13 · `docs/TODO_archive.md`
- [x] **Outside-name style: P4 (counties capitals, towns mixed case and brighter)** — CLOSED 2026-10-13 · `docs/TODO_archive.md`
- [x] **Peter confirmed #735–#737 on his laptop (overlay, names in Source Sans 3)** — CLOSED 2026-10-13 · `docs/TODO_archive.md`
- [x] **Branch cleanup: prune rule, first origin prune, local clone cleaned** — CLOSED 2026-10-12 · `docs/TODO_archive.md`
- [x] **`test_refresh_workflow_gates_every_publish_step_on_both_guards` checks consistency, not coverage** — CLOSED 2026-10-10 · `docs/TODO_archive.md`
- [x] **Tie the evidence notebooks' road rates to the rate the pipeline uses.** · `docs/TODO_archive.md`

- [x] **Check the roads notebook's first scheduled run (2026-10-05)** — CLOSED 2026-10-10 · `docs/TODO_archive.md`

- [x] **cividis collides with the set-aside grey — "off the scale" and "a real value" render the same.** — CLOSED 2026-10-06 · `docs/TODO_archive.md`
- [x] **Tutorial pop-up for the toolbar on a first mobile visit, and maybe a smaller one on desktop.** — DONE 2026-10-08 · `docs/TODO_archive.md`

- [x] **Publish-path ordering — two latent CI races (S215 item 7 F1/F2).** — CLOSED 2026-10-05 · `docs/TODO_archive.md`

- [x] **Make `url-state` a required check (S213 F1).** — DONE 2026-10-03 · `docs/TODO_archive.md`

- [x] **`verify-about`: treat 5xx and timeouts like 429 (S213 F4).** — 2026-10-02 · `docs/TODO_archive.md`

- [x] **Runner reports "0 checks" for `verify-glass-cell`, `verify-grid-loading`, `verify-url-state` (findings §4.3).** — 2026-10-02 · `docs/TODO_archive.md`
- [x] **`verify-blurbs` reads FAIL on every full-build sweep (findings §4.4).** — 2026-10-02 · `docs/TODO_archive.md`
- [x] **Merge #646 (S213 F2)** — 2026-10-02 · `docs/TODO_archive.md`

- [x] **Fixed sleeps: 798 s of `waitForTimeout` on the full build (findings §3).** · `docs/TODO_archive.md`

- [x] **A smaller `url-state` check for ordinary `web/` PRs.** — 2026-10-02 · `docs/TODO_archive.md`

- [x] **Pin the URL vocabulary (URL audit F2) — DONE S209.** — DONE 2026-10-01 · `docs/TODO_archive.md`

- [x] **Make the URL feature a button export, not default exposed — DONE S209** — DONE 2026-09-30 · `docs/TODO_archive.md`

- [x] **Four verify scripts assert nothing — DONE S207, renamed `probe-*`** · `docs/TODO_archive.md`
- [x] **Four `verify-*` scripts have no assertions — DONE S207, renamed `probe-*`** · `docs/TODO_archive.md`

- [x] **Three verify scripts are red on public for harness reasons — DONE S207** · `docs/TODO_archive.md`

- [x] **Runner preload: a browser process per page, SIGKILL on close — DONE S207** · `docs/TODO_archive.md`

- [x] **Audit the pre-merge verify runtime: does it need to take this long?** · `docs/TODO_archive.md`

- [x] **`state.devWindow` defaults to a window the data may lack (URL audit F3) — DONE S205 (PR pending merge).** · `docs/TODO_archive.md`

- [x] **`verify-url-state.js` must not share `offered()` with the page (URL audit F1) — DONE S205 (PR pending merge).** — 2026-09-29 · `docs/TODO_archive.md`

- [x] **F2 copy (provisional):** · `docs/TODO_archive.md`
- [x] **F1 — DONE S197 (PR pending merge):** — 2026-09-28 · `docs/TODO_archive.md`
- [x] **F2 — DONE S197 (mutant reds by name, 8,159 unclassified):** · `docs/TODO_archive.md`
- [x] **A verified notebook for the roads lens (Services).** — 2026-09-28 · `docs/TODO_archive.md`

- [x] **Possibly an `AGENTS.md` for the repo** — CLOSED 2026-09-25, no file: agents find `CLAUDE.md` by looking around; no outside contributors · `docs/TODO_archive.md`
- [x] **SERVICES' HOVER STILL TEASES A CHART ITS PANEL DOES NOT OPEN** — CLOSED 2026-09-24 · `docs/TODO_archive.md`

- [x] **Dataset-requests notebook audit fixes — APPLIED 2026-09-23 (S190).** — 2026-09-23 · `docs/TODO_archive.md`
- [x] **Manifest staleness guard — BUILT 2026-09-17 (Peter's yes).** — BUILT 2026-09-17 · `docs/TODO_archive.md`
- [x] **Evidence recheck F1** · `docs/TODO_archive.md`
- [x] **Evidence recheck F2** · `docs/TODO_archive.md`
- [x] **Evidence recheck F3** · `docs/TODO_archive.md`
- [x] **Evidence recheck F4** · `docs/TODO_archive.md`
- [x] **Evidence recheck F5** · `docs/TODO_archive.md`
- [x] **Evidence recheck F6** · `docs/TODO_archive.md`
- [x] **Evidence recheck F7** · `docs/TODO_archive.md`
- [x] **Evidence recheck F8** · `docs/TODO_archive.md`
- [x] **Evidence recheck F9** · `docs/TODO_archive.md`
- [x] **Evidence recheck F10** — 2026-08-29 AMENDED · `docs/TODO_archive.md`
- [x] **`verify-smoke.js:310` → `viewTooltip(...).html`.** — 2026-08-02 · `docs/TODO_archive.md`
- [x] **`fmtBike` through `under2dp` + bike in §C10 — BEFORE the 2026-09-28 refresh.** — 2026-09-28 · `docs/TODO_archive.md`
- [x] **Ratio view: local `money` → `money0`; floor message `(0.0)` through the component formatters** · `docs/TODO_archive.md`
- [x] **Surface-level zero-token check in smoke** · `docs/TODO_archive.md`
- [x] **DECIDED + applied 2026-09-23 (S190): `>99%`, COPY_DECISIONS S10.** — DECIDED 2026-09-23 · `docs/TODO_archive.md`
- [x] **GUARD-BURST AUDIT FOLLOW-ONS — ALL 3 DONE** — DONE 2026-09-16 · `docs/TODO_archive.md`
- [x] **DECIDE — `origin/docs/viz-stack` … 272 lines that never got a PR.** — 2026-08-31 · `docs/TODO_archive.md`

- [x] **Sliver-floor audit follow-on: boundary-allocation rule — BUILT 2026-09-22 (S188).** Road/bike on a shared hood boundary (within 2 m) is split equally, `load_roads.split_boundary_pieces`; 94.2 km, length conserved, 24 published hoods move > 5%. Lands on the next weekly refresh. — BUILT 2026-09-22 · `docs/TODO_archive.md`

- [x] **Mobile coverage ceiling — RE-PROBED 2026-09-17 (S168).** Public ceiling is **53.5%** (Money unfolded + peek), not the 52.3% on record — and not for the predicted reason: public Services is roads-only at 38.8%, so the full-build 53.1% state stayed unreachable. ⚠️ The old figure was an understatement when written, and `Development UNFOLDED 52.7%` is internally impossible. — MEASURED 2026-09-17 · `docs/TODO_archive.md`

- [x] **Cold-load cost on the wire — MEASURED 2026-09-17 (S168), and the answer changes nothing about payload.** A cold visit is **2.05 MiB gzipped**, critical path **948 KB**; libraries **62.5%** of it, so per `VIZ_STACK.md` §5 axis 4 there is no cheap lever. ⚠️ The item's own premise was stale (wire numbers existed in `PERFORMANCE.md` since 2026-08-10) and three side-findings came out of it. — MEASURED 2026-09-17 · `docs/TODO_archive.md`

- [x] **Manifest staleness guard — BUILT 2026-09-17 (S167).** Two digest checks: `check_budget_context` + `check_mill_rate_values`. — BUILT 2026-09-17 · `docs/TODO_archive.md`

- [x] **Residential-only lens — SUPERSEDED, and the built version was REMOVED.** — SHIPPED 2026-07-26 · `docs/TODO_archive.md`
- [x] **Colour scale for revenue/value — SUPERSEDED 2026-09-16.** — 2026-09-16 · `docs/TODO_archive.md`

- [x] **`$50k` revenue clamp — DECIDED AND GUARDED 2026-09-16 (S162).** — DECIDED 2026-09-16 · `docs/TODO_archive.md`
- [x] **Services lens — road supply — SHIPPED (verified 2026-09-16: `road_m_per_acre` is served on all 406 hoods, the roads ground layer and Services view are** — SHIPPED 2026-09-16 · `docs/TODO_archive.md`

- [x] **Nothing verifies the Services panel** — CLOSED 2026-09-15 · `docs/TODO_archive.md`
- [x] **Published numbers with no loud check — audit EXECUTED 2026-09-15 (S160, Fable 5.1).** — EXECUTED 2026-09-15 · `docs/TODO_archive.md`
- [x] **L1 + L3 of the three unguarded PUBLIC literals — CLOSED 2026-09-16 (S160), PR #406.** — CLOSED 2026-09-16 · `docs/TODO_archive.md`
- [x] **Retrieval logging — EXECUTED 2026-09-16 (S160).** — EXECUTED 2026-09-16 · `docs/TODO_archive.md`
- [x] **Doc-apparatus audit — EXECUTED 2026-09-16: Session A (S161) `_PREMISES.md`, Session B (S162) `_DISPOSITIONS.md`; recs 1/2/6 wait on the log (~2026-09-** — EXECUTED 2026-09-16 · `docs/TODO_archive.md`

- **F1 — the Services panel follows the colour-driving service. BUILT 2026-09-15 (S159, PR #399, merged).** Closed the defect where one panel served all ten layers. Follows `state.svcDriver`, not the checkbox set (Peter's call — "the picker" was ambiguous for a multi-select control); shows the driver's value + rank, then that service family's cost bars; storm/fire/water state their scope instead of showing an empty group. Two defects it exposed: the operating-basis note said "snow clearing" under a bus network, and `verify-services-public.js` asserted a clause naming rows no longer on screen. `DECISIONS.md` 2026-09-15, `COPY_DECISIONS.md` F1.
- **`verify-services-panel.js` — the T1 verification gap. CLOSED 2026-09-15 (S159, PR #398 merged RED, then #399 green).** Written before the fix so it could be falsified against the broken build: 7 checks red on arrival, all green after F1. 10 distinct panel renderings across 10 layers, 3 across 3 public.
- **T2 `#devwindow` → panel — CLOSED 2026-09-15 (S159): wiring SOUND by decision, not a defect.** `DECISIONS.md` 2026-09-14 makes the Development history panel the *whole* per-year series with the windows as aggregates over it; `devHistoryFor` reads no window. The one copy line that ignores the picker (`… in the last 5 years`) is `COPY_DECISIONS.md` **F4**. `docs/FINDINGS_controls_state_space.md` T2.

- **Development gets a per-year new-supply history — SHIPPED 2026-09-14 (S156, PR #389, merged).** `export_dev_history` → `web/data/dev_history.json` (363 hoods × 17 years, 49 kB, **public**); tooltip sparkline + pinned panel, following the units/permits/industrial picker. ⚠️ **Columns, zero-based — NOT the temporal line and NOT `temporalGeom`** (annual flow of counts vs continuous stock; 61% of hood-years are zero, and temporalGeom's non-zero baseline is a lie for counts). That choice **retired the minimum-non-zero-year gate the feature was specced with**. Rationale `docs/DECISIONS.md` 2026-09-14; design `docs/SPEC_development.md` "Lens A history".

- [x] **`tools/todo_archive.py` swallowed trailing non-item text — FIXED 2026-09-10 (S154).** — 2026-09-10 · `docs/TODO_archive.md`

- **The pointer-style index files drifted off their own contracts** — CLOSED 2026-09-09 (S152). Peter chose **bless, not trim**: `DECISIONS.md`'s header now describes a decision *log* and the mandatory invariant is the **pointer**, not the length — **all 273 rows carry a doc pointer** (was 23 short), checked by `check_doc_citations.py`. Trim rejected on measurement (the target doc is richer than the row, so a trim buys tokens not recoverability); `AUDIT_LEDGER.md`'s mirrored clause retired too. ⚠️ **§3's 1,295-facts/16-unique numbers predate the splitter fix — re-derive before any future trim.**
- **`_classify` fail-open-to-`local`: decided and changed** — DONE 2026-09-09 (S151). An unmappable `functional_class_code` now goes to its own `unknown` group: carried in `road_m_unknown`, out of `road_m_total`, off the web layer, reported at every stage. ⚠️ **`local` was never a neutral holding pen — it is the CHARGED side of the metric.** The manual `CLASS_GROUP` entry is unchanged (every option ended in one); the pipeline just stops guessing during the wait. Under-billing is the accepted cost. Served schema unmoved (67 columns); real feed verified unchanged at 3,654.1 km. ⚠️ The display half would have gone SILENT — a NaN `t` is excluded by both selections in `export_roads_web` without a word. `docs/DECISIONS.md` 2026-09-09.
- **Monthly-digest check for `functional_class_code` vocabulary drift** — DONE 2026-09-09 (S151). `vintage_report.check_road_classes`, both directions, on the Road + City population `_classify` actually sees; a null class is reported separately from a new code because the fix differs; empty vocabulary → UNKNOWN, checked BEFORE the null count. Live: OK, 15 of 15. ⚠️ **The measured count was wrong in three places** — "closed at 15" counted the `null` group; it is 15 real codes now, 14 at the 2026-07-01 survey. 10 mutations red by name. `docs/DECISIONS.md` 2026-09-09, `docs/RUNBOOK.md` §0, `data/DATA.md` §6.

- **Road-cost follow-up brief SENT** — 2026-09-10 (S154). `/home/opc/research/edmonton-tax-viz/road_cost/road_cost_sendback_brief.md` (outside the repo) went out; send date not recorded. **Reply pending — the Q1 rewrite stays held until Q1(a) (centreline vs lane-km) answers.** · `docs/TODO_archive.md`
- [x] **DECIDED 2026-09-08 — STATE THE UNIT, DO NOT CONVERT: `roadway_ops` stays $9.32/m/yr and the basis publishes as a FLOOR** — DECIDED 2026-09-08 · `docs/TODO_archive.md`

- [x] **DONE 2026-09-08 — the road-figure CONSOLIDATION brief RAN (S149, Fable 5.1): `docs/FINDINGS_road_figures_consolidation.md`; L0 SOUND · L1 CONDITIONAL ** — DONE 2026-09-08 · `docs/TODO_archive.md`

- [x] **DONE 2026-09-05 — Peter chose RETIRE, and it shipped the same day.** — DONE 2026-09-05 · `docs/TODO_archive.md`
- [x] **DONE 2026-09-06 — the wrong-base sentence is DELETED, not corrected** — DONE 2026-09-06 · `docs/TODO_archive.md`
- [x] **DONE 2026-09-07 — recorded as deliberate; the panel is UNCHANGED.** — DONE 2026-09-07 · `docs/TODO_archive.md`
- [x] **DONE 2026-09-06 — the $1,285 split treatment is closed by RE-SCOPING** — DONE 2026-09-06 · `docs/TODO_archive.md`
- [x] **DONE 2026-09-06 — RE-SCOPED. `roadway_ops` $4.635 → $9.32/m/yr, maintenance half $1,285 → $5,970/km (Peter's call).** — DONE 2026-09-06 · `docs/TODO_archive.md`
- [x] **DONE 2026-09-07 — `check_cost_copy.py` now searches READER-VISIBLE PROSE, not the raw file** — DONE 2026-09-07 · `docs/TODO_archive.md`

- [x] **Four `verify-*.js` scripts were RED on master since 2026-09-02.** — 2026-09-02 · `docs/TODO_archive.md`

- [x] **Front-end fix-in-place PR — the two defects the S140 architecture audit measured, fixed without a split.** — DONE 2026-09-05 · `docs/TODO_archive.md`

- [x] **CLOSED 2026-09-05 — STAGE 2 of the `web/index.html` split: WON'T DO. The file stays one file (Peter, S140, on the architecture brief's verdict); re-op** — CLOSED 2026-09-05 · `docs/TODO_archive.md`

- [x] **CLOSED 2026-09-03 — "why is value leaving the lot-acre denominator?" It ISN'T, and the trend that opened this item was ONE STEP WITH AN INVENTED MIDPOINT.** The premise was `ineligible_points` 56→58→60 and `ineligible_value_frac` 0.00517→0.00575→0.00633 "monotonically upward on every independent data change, no reversal". ⚠️ **The middle observation was never observed** — it matched no CI run, and all five of its anchors were exact midpoints of the rows either side; it sat as a pinned row in `OBSERVED_IN_CI` until now. The 08-01→08-05 window holds **six** runs and only **two** distinct data states, the step falling between the 05:17 and 11:19 runs of 08-03. ⚠️ **And it reverted on 08-10** and has been flat for 8 independent pulls since (~0.3%); `ineligible_value_frac` sits at **49.4% of its band**, not the 83% two handoffs headlined. ⚠️ **The 83%/85 readings came from a stale local `data/raw/`** (a 2026-07-06 property-info file beside a 2026-08-09 roll) — CI read 58 the same day — and that phantom had already widened a band 84→127.5 in the guard's own *dangerous* direction. Re-pinned to 29–87 on the real reading; `check_value_anchors.py` now prints each raw file's vintage, warns on stale/mismatched pulls, and **refuses `--write-baseline`** on them; a new test pins every band's *centre* to a reading CI actually logged (falsified against the phantom band first). — 2026-09-03 · `docs/TODO_archive.md`

- [x] **CLOSED 2026-09-02 — the Services lens returns to the PUBLIC build, roads only (supply + road cost on both bases); `cost_roads_life_per_acre` published; a copy guard now ties quoted rates to the unit-cost JSON.** (First exercise of the staged-return rule. Ratio and Uses still out, still return one per release.) — CLOSED 2026-09-02 · `docs/SPEC_services.md`

- [x] **CLOSED 2026-09-01 — the 50 m Glass grid is now a THIRD Detail button with 100 m as the default; the scope correction is resolved.** (Both files ship lazily; Infill pins the default; the needle guard anchors on the fine file. Verify falsification exposed a vacuous default check.) — CLOSED 2026-09-01 · `docs/TODO_archive.md`

- [x] **CLOSED 2026-08-30 — the 15 hardcoded activity-window labels now read from one constant, and drift fails the build.** (Audit F4; the `status.json` route was rejected on measurement.) — CLOSED 2026-08-30 · `docs/TODO_archive.md`

- [x] **CLOSED 2026-08-29 — the three verify failures are resolved, and one of them was NEVER a master failure.** — CLOSED 2026-08-29 · `docs/TODO_archive.md`

- [x] **✅ DONE 2026-08-28 — the archive can no longer freeze the wrong year.** — DONE 2026-08-28 · `docs/TODO_archive.md`
- [x] **✅ DONE 2026-08-28 — the merge gate exists.** — DONE 2026-08-28 · `docs/TODO_archive.md`
- [x] **✅ DONE 2026-08-27 — the temporal archive's mislabelled 2025 entry is deleted, and 2025 is accepted as unrecoverable.** — DONE 2026-08-27 · `docs/TODO_archive.md`

- **Wire `check_temporal_archive_year.py` into the monthly vintage digest** — DONE 2026-08-27 (PR #258). No workflow change needed: the digest already runs `vintage_report.py`, so it is a check function + a `CHECKS` entry. Also fixed a FALSE ALARM found while testing — `check_assessment_roll` bypassed the stale-metadata downgrade and would have said "roll has moved to 2025" every month from 2026-09-01. `docs/RUNBOOK.md` §0, `docs/TODO_archive.md`.

- [x] **▶▶ FIXED 2026-08-25 — THE MEASURED ROLL-YEAR GUARD EXISTED BUT RAN NOWHERE — `check_roll_year_against_fir.py` was not wired into any workflow; exit 3 now HOLDS** — 2026-08-25 · `docs/TODO_archive.md`
- [x] **▶▶▶ FIXED 2026-08-25 — THE LIVE ROLL IS THE 2026 ROLL AND WE BILLED IT AT 2025 MILL RATES — the year-alignment guard cannot see it, because it reads a** — 2026-08-25 · `docs/TODO_archive.md`
- [x] **▶▶ FIXED 2026-08-25 — THE MAP'S LEVIED/EXEMPT UNCERTAINTY BAND WAS TOO NARROW — `PS` ("Parks and Services") is categorised `never`, not `inst`, so $88** — 2026-08-25 · `docs/TODO_archive.md`

- [x] **`gross_area` MISSING and `gross_area` ZERO were the same number — `far` now emits `null`, not 0, where no floor area is recorded.** — DONE 2026-08-22 · `docs/TODO_archive.md`
- [x] **The Services lens has no hood panel — BUILT 2026-08-10. Revenue vs each service cost, grouped by basis, NO total (two no-sum rules).** — DONE 2026-08-10 · `docs/TODO_archive.md`
- [x] **Sweep the doc-to-doc citations — DONE 2026-08-09 (S104). ONE REAL DEFECT, and it was a locked decision built on a display artifact.** — DONE 2026-08-09 · `docs/TODO_archive.md`

- [x] **Doc-citation sweep of `src/`, `scripts/`, `tools/` — DONE 2026-08-09, no wrong number reached shipped data.** 216 sites / 51 files, ~20 with a falsifiable number, every one re-derived from `data/raw/`. Three comment-level defects: a **line-number citation that drifted** (`audit_exempt_institutional.py`'s "DATA.md line ~308" — right on 2026-07-09, now ~240 lines off), a **unit mislabel** (`load_temporal.py`'s "19 rows" is 19 *accounts*, 16 rows), and ⚠️ **S102's own follow-up note retracted** — it said `SPEC_temporal.md` §2 "was never updated", but `git log -S` shows the §2 banner and the comment flagging it landed in the SAME commit (`7e065ef`). — 2026-08-09 · `docs/TODO_archive.md`

- [x] **`WEST MEADOWLARK PARK`'s revenue MORE THAN DOUBLED in one auto-refresh — EXPLAINED 2026-08-07: a RENUMBERING GAP CLOSING, so the +130% was the CORRECTION, not the defect.** Misericordia was continuously assessed 2012–2025 and merely absent from the published current roll during a renumber; the map had been UNDERSTATING the hood by ~$250M assessed / ~$6M/yr. ⚠️ **Two earlier answers are WRONG and are recorded in commits** — *"one new $247.8M parcel arrived"* (true but shallow) and *"is a hospital supposed to be taxable?"* (the wrong question; it always was). Read the archive entry before citing either. — 2026-08-07 · `docs/TODO_archive.md`

- [x] **Tighten the cardinality-guard bands — DONE 2026-08-05, and the item's premise was half wrong, so only FOUR of the six moved.** The variance data turned out to exist in a place nobody had looked: **the guard logs every anchor value in CI**, harvested from the refresh runs' job logs. ⚠️ **Five runs but only THREE independent data changes** — the 2026-08-02 and 08-05 runs committed `status.json` only, so their readings re-measure unchanged input. **Four anchors were effectively frozen** (`dup_parcel_points` constant at 33, `lot_needle_ratio` 0.00%, `dedupe_effect_pct` 0.01%, `dup_parcel_value_frac` 0.11%) and were tightened **2×**, to ±25%. ⚠️ **The other two are not noisy, they are TRENDING** — `ineligible_points` 56→58→60 and `ineligible_value_frac` 0.00517→0.00575→0.00633, monotonic, in the guard's own **dangerous** direction — and were **left wide on purpose**: tightening them would red the weekly publish on the next real data change and read as a false alarm. ⚠️ **The item's prescribed mechanism could not express this** — `--write-baseline --tolerance` applies ONE global tolerance to every anchor, so the bands are now hand-set per anchor and that flag would flatten them; the baseline says so in `_bands_are_per_anchor`. **Not tightened further than ±25% because no observation across a January year-roll exists yet**, which is the event the guard was built for. Three new tests pin all of it, and the tightening test was **falsified against the old baseline first**. The drift became its own open item. — 2026-08-05 · `docs/TODO_archive.md`

- [x] **Publish the roads-maintenance correction — DONE 2026-08-05, verified against PRODUCTION.** `refresh.yml` dispatched by hand per RUNBOOK §3d (run `30966755798`, success). The live pod now prints roads at **$103M · 2.7%** with **no asterisk**, was $50.985M · 1.33% with one; `transit:roads` reads **4.6×**. `verify-about.js` against the public root: **ALL CHECKS PASSED** — all four shares recomputed independently from the published dollars, pod still fits at 900/800/768/720px. ⚠️ **The refresh committed `status.json` ONLY** (`8ca6e8f`), i.e. no source data changed on this run — which is what made it a clean publish of the manifest edit and nothing else. — 2026-08-05 · `docs/TODO_archive.md`

- [x] **Source the derived $14.135M roads-maintenance figure — CLOSED 2026-08-04, and the derived figure was ~5× TOO LOW, live on a public page.** Replaced with **$65,671,000**, the Open Budget portal's `Roadway Maintenance` program (FY2017). ⚠️ **The item said "the one soft number in that table"; it was a wrong one.** The derived value was `$1,285/km × ~11,000 km` — a narrow unit rate multiplied across the whole network; the published program implies **~$5,900/km**. Roads moves **1.33% → 2.67%** of the operating budget and transit:roads **9.2× → 4.6×**. ⚠️ **The error was in OUR derivation, not the Taproot source** — that source's *totals* reconcile: roads snow $36.85M + path snow $30.15M = **99.2%** of the portal's published `Snow and Ice Control` program, and **that contrast is what exposed the maintenance line**. **2017 is the only year Edmonton ever published a roads-only maintenance program** (re-cut in 2018 into a line that also covers sidewalks and pathways — using it would double-count this table's own rows — and again in 2026), so Peter chose clean scope over matching vintage. New **`DATA.md` §17** documents the portal, including its **two rename eras** and a **+1.31% portal-vs-PDF** gap. ⚠️ **Not yet on the live site** — budget figures ship only when `refresh.yml` reruns `generate_status.py`; see the open publish item. — 2026-08-04 · `docs/TODO_archive.md`

- [x] **Mobile chrome — the bottom-sheet question — CLOSED 2026-08-04, NO code change: the control column stays a stack.** The quick pass's last open piece was a *decision*, not a build item (steps 1-2 shipped `0089eba`; step 3 closed 2026-07-31 as not reproducible). ⚠️ **Re-measured before deciding, and the basis had moved.** The union method reproduced the default to the decimal (**27.9%**), but **Money unfolded is 47.9%, not the recorded 54.3%** — `#moneymode` left the Options panel on **2026-08-02, one day after that measurement**. ⚠️ **The ">half the screen" claim was attached to the wrong state**: the only >50% states are **Services 53.1%** and **Development 52.7%**, neither ever measured — the 08-01 pass took one view and generalised. ⚠️ **The public build cannot reach the worst state**: Services and Ratio are full-only since 2026-07-28, so **public `#views` is TWO buttons (Money · Development)**, correcting a doc line that claimed four. Worst public state is **52.3%** (Development unfolded + peek), rendered clean. Peter's call: the >50% states are transient and user-initiated, a bottom sheet is a **shared desktop+mobile DOM** refactor, and the default a phone user meets is 27.9% vs desktop 20.3%. ⚠️ **`#views` position loses its vehicle** — it was parked pending this fork. **Tenth time a stated basis did not survive re-measurement; the first where that CLOSED the item.** — 2026-08-04 · `docs/TODO_archive.md`

- [x] **The four Stage 2 cost columns shipped and `expected_columns.json` is re-pinned 62 → 66 — DONE 2026-08-04, on a manually dispatched refresh.** The weekly cron was 6 days out, so `refresh.yml` was dispatched by hand (run `30909649645`, success, commit `024ecc6`). All four `cost_*_ops_per_acre` columns are present on all **406** features and the composite sums exactly (`88.92 + 13820.65 + 129.59 = 14039.16`). ⚠️ **The pre-repin guard behaved exactly as the item predicted** — warned on all four as NEW, exit 0 — and that is also the path it took **in CI**. ⚠️ **The served-column guard has now RUN IN CI for the first time** (step *"Check served columns (guard after regenerating)"*, success), closing an item carried S89 → S91. Re-pin diff is a pure 4-line addition; the re-run is clean at 66. `status.json` carries `budget_context`, so both S90 features' data is live. Verified against **production**: `verify-transport-cost.js` **6 → 41 passed / 0 failed** against `/full/` (including the load-bearing two-bases check, roads ops **$89** vs svc **$7,527**), `verify-about.js` **ALL CHECKS PASSED** against the public root (all four shares recomputed independently from dollars, pod fits at 720px). — 2026-08-04 · `docs/TODO_archive.md`

- [x] **`verify-peek.js` was 71% of the suite's wall time — FIXED 2026-08-04, 437s → 94s, 27/27 still green.** ⚠️ **The item named the wrong loop.** `findTappableHoods` (which it blamed) is 46s of 408s — it exits at `n` hoods and never nears its worst case. The cost was the **empty-map-pixel scan: 346s, 85%**, blind-sweeping ~2,470 picks. ⚠️ **A pick costs ~137ms and neither `radius` nor `deviceScaleFactor` changes it** — deck re-renders the whole picking buffer on the CPU per call, so the only lever is *fewer picks*; the first burst also carries a one-off ~20s shader warm-up, which is what `targets`' residual 46s is (left alone, it is at the floor). ⚠️ **Its "coarsen the grid" lever is a measured trap**: step 25 still costs 30s and **step 40 finds nothing** and fails the check — only 17 of 4,400 grid points are clear. Fixed with its *other* lever: `metric-extrusion` is the only pickable layer, so the pixel is derived from projected geometry (9,236 vertices, 14ms) and confirmed with **one** pick instead of 2,474, landing on the same pixel. — 2026-08-04 · `docs/TODO_archive.md`

- [x] **The verify runner's own default was manufacturing quirk (mmm) — FIXED 2026-08-03.** `verify.js` hardcoded `--jobs 3`, but a **single** verify script draws **~275% CPU** on this 4-core box (headless Chromium on SwiftShader — software rasterisation and software deck.gl picking), so 3-up demanded ~8 cores from 4: `cpu_sum` 385–400%, load 8.2. Measured on three scripts: jobs=3 ~509s **2 failed**, jobs=2 ~505s **1 failed**, jobs=1 615s **all green** — parallelism was buying ~17% wall time for a suite whose red results had to be re-run alone to mean anything (three scripts went red on PR #148, which touched none of them). Default now `floor(cores / 3)` → 1 here, 2 on an 8-core; `--jobs N` still forces. ⚠️ `verify-temporal`'s hand-set 4000ms click timeout deliberately left alone — it passes at the new default, and raising it would treat the symptom of a fixed cause. Not a CI change (`refresh.yml` runs `verify-smoke.js` directly). — 2026-08-03 · `docs/DECISIONS.md`

- [x] **A dropped SERVICES column was invisible to every guard — FIXED 2026-08-03.** Two halves, because the item's own prescribed fix could not catch the failure it named: `verify-smoke.js` gains `B7` (all-or-nothing presence, columns derived from the **union** of `SERVICES[].plane.col` and `RATIO_DENOMS[].col` — Roads is a ground layer, so `road_m_per_acre` lives only in the latter) and `B8` (a services row is offered exactly when its column is present). ⚠️ **B7 provably CANNOT catch a full drop** — falsification F2 shows it passing green — because nothing derived from the served file alone can tell "dropped" from "not shipped yet". That needs memory, so `scripts/check_served_columns.py` + `data/expected_columns.json` (62 columns) hold a committed baseline and fail the refresh on a removal; a new column only warns. — 2026-08-03 · `docs/TODO_archive.md`, `docs/DECISIONS.md`

- [x] **A data refresh published with no check on the RENDER — FIXED 2026-08-02.** `verify-smoke.js` gates `refresh.yml` before `upload-pages-artifact`, so a red check leaves the live site on the previous good render. Invariant-only by design (a pinned value would cry wolf weekly — #139). ⚠️ The item's premise was wrong: `refresh.yml` **deploys itself**, so the gap was an *unchecked* deploy, not a missing one. Falsification found the check's own hole (a dropped column is *omitted*, not printed as NaN → `B6`); the inverse test caught it crying wolf on absent mill rates. — 2026-08-02 · `docs/TODO_archive.md`, `docs/DECISIONS.md`

- [x] **`styles.css` had no cache-busting, so a CSS-only deploy could render stale — FIXED 2026-08-02.** `scripts/build_site.py` stamps `styles.css?v=<8 hex of the file's content hash>` into both builds; content hash not commit sha, so an unrelated deploy keeps the cached copy. Drift fails the build loudly. ⚠️ Scope is stale-CSS-under-fresh-HTML only — a stale `index.html` carries the old query with it, so RUNBOOK §3c keeps its private-window step. — 2026-08-02 · `docs/TODO_archive.md`, `docs/DECISIONS.md`

- [x] **The pinned panel painted over the title blurb in five states — FIXED 2026-08-02.** `#temporal`'s `top: 210px` constant replaced by `syncTemporalPos`, which measures `#title` and `#botleft`; where clearing the blurb leaves no room the **panel** scrolls, not the blurb (`#title` is `.panel`, so pointer-events:none — a capped blurb could not be scrolled to). Two defects found by measuring the fix: content-box `max-height` overshot `#botleft` by 11px, and an absolute close button scrolled away. `verify-temporal.js` 43 → 67 checks, sweeping six states. — 2026-08-02 · `docs/TODO_archive.md`, `docs/DECISIONS.md`

- [x] **`verify-temporal.js` red since the 2026-08-01 refresh — DIAGNOSED AND FIXED 2026-08-02.** The data moved, the splice did not: 839 changed cells, **every one in 2025**, 2012–2023 bit-identical across all 406 hoods. The defect was in the script, which pinned the live year the pipeline guard deliberately refuses to band. Live-year assertions now derived from the loaded series; historical anchors stay pinned. 42 → 43 checks, green. — 2026-08-02 · `docs/TODO_archive.md`, `docs/DECISIONS.md`

- [x] **UI BUG: the Display popover and the Data & Methods pod overlap. FIXED 2026-08-02** — 2026-08-02 · `docs/TODO_archive.md`

- [x] **▶ REVENUE-LENS READOUT — phase 2 of 2: the UI. DONE 2026-08-01 (both halves).** — DONE 2026-08-01 · `docs/TODO_archive.md`

- [x] **UI BUG: the hover tooltip `div.tip` rendered on TOUCH, 127px off the right edge. CONFIRMED ON DEVICE and FIXED 2026-07-31.** — 2026-07-31 · `docs/TODO_archive.md`
- [x] **REVENUE-LENS READOUT phase 1 (pipeline) — BUILT 2026-08-01.** `src/revenue_by_zone.py` + 11 tests; ships `total_revenue`, `revenue_share_city` and 10 `rev_frac_*` columns. Zoning source reversed on measurement: the polygons, not `dkk9-cj3x`'s per-property field (null for 42% of Downtown's revenue). Phase 2 (the UI) closed later the same day. — 2026-08-01 · `docs/DECISIONS.md`, `data/DATA.md`
- [x] **`#hoodmode-btn` CONFIRMS instead of toggling off when the panel was opened by a peek card — RULED and BUILT 2026-08-01.** Peter: *"change button name and first press to mean yes, keep it open."* Three label states now (`popup` / `panel` / `panel ✓`); the tick marks the only one that earns one-tap pinning. — 2026-08-01 · `docs/DECISIONS.md`
- [x] **Should the change lens's card carry its `% of city base` endpoints? RULED 2026-08-01: LEAVE IT.** Peter's call; the panel is one tap away and special-casing would put wrapper content in the card for one view only. — 2026-08-01 · `docs/SPEC_temporal.md` §2
- [x] **REGRESSION from that fix: suppressing `.tip` left every lens with a ONE-LINE readout on touch. Reported by Peter and FIXED 2026-08-01** — the peek card now borrows `viewTooltip(info, false)`, so it carries the lens's full rows; Money's readout also split so revenue facts no longer print under the Value map. — 2026-08-01 · `docs/DECISIONS.md`, `docs/MOBILE_USABILITY.md` §2b

- [x] **PROMOTED the temporal + change lenses to the PUBLIC build — DONE 2026-07-31 (PR #121, merged `828bb5a`, deploy green, LIVE).** — DONE 2026-07-31 · `docs/TODO_archive.md`
- [x] **ALL THREE PRE-EXISTING VERIFY FAILURES ARE FIXED (2026-07-31). THE SUITE IS GREEN: 26 scripts, 0 failures.** — 2026-07-31 · `docs/TODO_archive.md`
- [x] **TOUCH: the history panel now takes TWO gestures (tap → peek card → tap the card), and the panel's × is doubled to 44px — DONE 2026-07-31.** Peter: *"the panel on mobile [should be] harder to activate"* + *"the x on the panel needs to be twice as big"*. Gated on `(hover: none)`, all touch paths idempotent (a tap can fire the handler twice). ⚠️ **Two claims here were REVISED the same day:** the gate is armed on EVERY tap (only `#hoodmode-btn` disarms it — committing the card was itself what set panel mode), and *"on touch the tooltip node never exists"* was true of deck's built-in `.deck-tooltip` but NOT of the app's own `.tip`, which did render on a finger. `verify-peek.js`, 25 checks — **the first script in the suite that drives a real pointer at the map.** — `docs/DECISIONS.md` 2026-07-31, `docs/SPEC_temporal.md` §2

- [x] **ASSESSMENT-OVER-TIME GRAPH PER NEIGHBOURHOOD** — COMPLETE 2026-07-29 · `docs/TODO_archive.md`
- [x] **TEMPORAL, ROUND 2 — "HOW MUCH HAS EACH HOOD CHANGED?" AS A MAP METRIC, WITH SELECTABLE WINDOWS (Peter, 2026-07-30).** — BUILT 2026-07-30 · `docs/TODO_archive.md`
- [x] **UI: the pinned panel and the hover popup must not both be up — add an explicit MODE toggle** — DONE 2026-07-30 · `docs/TODO_archive.md`
- [x] **NEEDS A PHONE, NOT A BOX: confirm the double-tap-zoom fix (PR #107).** — 2026-07-27 · `docs/TODO_archive.md`
- [x] **LABEL SWEEP IS BLIND TO DOM CHROME.** — DONE 2026-07-27 · `docs/TODO_archive.md`
- [x] **PUBLIC BUILD SHAPE** — LOCKED 2026-07-28 · `docs/TODO_archive.md`
- [x] **RIVER GEOMETRY IS UNTRIMMED AND UNCHECKED (audited 2026-07-27).** — CLOSED 2026-07-27 · `docs/TODO_archive.md`
- [x] **FLAKY TEST: `verify-uses-prisms.js` "money: control hidden again, state kept" (found 2026-07-27).** — CLOSED 2026-07-28 · `docs/TODO_archive.md`
- [x] **SMALL OPEN UI DECISIONS (2026-07-25).** — CLOSED 2026-07-26 · `docs/TODO_archive.md`
- [x] **Residential revenue metric ("Residential $", Peter 2026-07-16)** — SHIPPED 2026-07-16 · `docs/TODO_archive.md`
- [x] **Dev+Infill ROUND-2 delta audit** — EXECUTED 2026-07-16 · `docs/TODO_archive.md`
- [x] **PRIORITY — Lot-acre denominator TOGGLE on the neighbourhood (first) lens (NEW 2026-07-08, out of the cardinality audit below).** — BUILT 2026-07-08 · `docs/TODO_archive.md`
- [x] **PRE-LAUNCH AUDIT — record-to-parcel cardinality bug (WEM numerator + condo denominator) & lot-acre vs ground-acre methodology (NEW 2026-07-08).** — CLOSED 2026-07-09 · `docs/TODO_archive.md`
- [x] **Neighbourhood labels — finish + ship** — SHIPPED 2026-07-04 · `docs/TODO_archive.md`
- [x] **Ghost prisms over a neutral hood plane (Peter, 2026-07-03; design clarified 2026-07-04).** — SHIPPED 2026-07-05 · `docs/TODO_archive.md`
- [x] **PRIORITY — Lot-size denominator variant for the grid spikes** — SHIPPED 2026-07-05 · `docs/TODO_archive.md`
- [x] **SCOPE: composition numbers now; full zoning POLYGON layer in the viewer is a SEPARATE later product decision** — 2026-07-03 · `docs/TODO_archive.md`
- [x] **UI control hierarchy: separate "Color Adjustment" from lens controls.** — BUILT 2026-07-07 · `docs/TODO_archive.md`
- [x] **Deployment — LIVE (2026-07-01/02)** — 2026-07-01 · `docs/TODO_archive.md`

- [x] Revenue phase backend — per-property municipal levy + `revenue_per_acre`
  (committed `5912576`).
- [x] Web value↔revenue toggle, revenue default (committed `a0cf2a0`).
- [x] Push `feature/phase2-web` to origin.
- [x] **Low-coverage tail separated via the Zoning Bylaw layer (`fixa-tstc`)** —
  end-to-end land-use set-aside feature (2026-07-01). `src/load_zoning.py` (95 base
  codes → never/notyet/inst/dev, overlay → `set_aside_frac`/`is_set_aside`/
  `set_aside_reason`), wired through `join_and_calculate` + `main.py`; 48 hoods set
  aside at ≥0.90. Colour transform **DECIDED: sqrt** (FINDINGS §6.1 — log over-corrects
  to −4.19; the mixed 0.55–0.90 band stays on-scale by design). Frontend: sqrt colour
  + neutral-grey set-aside hoods. Methodology caveat recorded in FINDINGS §5 (zoning
  `UI`/`UF`/`AJ`/`PU` partially flags exempt-roll understatement). Refs:
  `docs/FINDINGS_revenue_scale.md` §§5–6.1, `scripts/investigate_skew.py`,
  `docs/SPEC_revenue.md` "Update 2026-06-29".
- [x] **Public blurb cleanup — every public view's title blurb** — CLOSED 2026-09-24 · `docs/TODO_archive.md`
- [x] **`verify-services-panel.js` / `verify-ratio-denom.js` red on the public build** — CLOSED 2026-09-24 · `docs/TODO_archive.md`
