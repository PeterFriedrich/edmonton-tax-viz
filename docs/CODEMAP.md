# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,738-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (381 indexed)

Grouped by the file's own `// --- section ---` banners, in file order.

### tunables

| symbol | lines | what it does |
|---|---|---|
| `THEMED` | 776–778 | Colours that depend on the backdrop, one value per theme (docs/UI.md → |
| `themed` | 779–783 | Throws on a missing or mis-sized light value: deck draws `undefined` |
| `tc` | 784–789 |  |
| `CENTER` | 790–794 |  |
| `HOME` | 795–795 | The default framing — single source for the map constructor and the two |
| `HOME_2D` | 796–809 |  |
| `WINDOWS` | 810–835 | Every user-facing year range on the page derives from this block — lens |
| `CELLS` | 836–845 | Grid cell edges, in metres — the same pinning problem as WINDOWS, so the |
| `glassCellLabel` | 846–850 | Prose that describes the grid ON SCREEN, as opposed to naming a button. |
| `TOKENS` | 851–926 | Static tooltips carry {{key}} placeholders so the markup stays readable |
| `money0` | 927–929 | Per-metric display config. The clamp (colour saturation) sits at the same |
| `fmtMoney` | 930–931 |  |
| `METRICS` | 932–1053 |  |

### services lens views (SPEC_services.md display architecture)

| symbol | lines | what it does |
|---|---|---|
| `RATIO_DENOMS` | 1054–1087 | Ratio view: revenue_per_acre / <service per acre> — the acres cancel, |
| `ratioDenom` | 1088–1088 |  |
| `ratioOf` | 1089–1089 |  |
| `ratioKept` | 1090–1111 |  |

### uses view (use-mix, 2026-07-03)

| symbol | lines | what it does |
|---|---|---|
| `USE_CATEGORIES` | 1112–1124 | uses view (use-mix, 2026-07-03) |
| `USE_BY_KEY` | 1125–1152 |  |
| `dominantUse` | 1153–1194 | Largest composition share wins (ties: first in USE_CATEGORIES order). |

### services view (SPEC_services.md UI generalization, 2026-07-05)

| symbol | lines | what it does |
|---|---|---|
| `SERVICES` | 1195–1345 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `VIEWS` | 1346–1449 | Per-view chrome. money's title/blurb stay metric-driven (METRICS). |

### the Lab: a container for unfinished lenses

| symbol | lines | what it does |
|---|---|---|
| `LAB_EXPERIMENTS` | 1450–1454 | the Lab: a container for unfinished lenses |
| `inLab` | 1455–1456 |  |
| `DEVIATION_TITLES` | 1457–1461 |  |
| `deviationTitle` | 1462–1467 |  |
| `deviationKind` | 1468–1468 | "Peers", not "the Citywide Average", on the two split cuts: they are |
| `deviationPeers` | 1469–1476 |  |
| `changeBlurb` | 1477–1494 | Change-lens blurb (COPY_DECISIONS BC1, B8 shape). It follows the window |
| `glassLead` | 1495–1507 | Grid blurb (COPY_DECISIONS BG1, B8 shape). Names the metric (B6) and the |
| `glassInstBlurb` | 1508–1524 | The azure cells need a sentence for the same reason the Lab's outlined |
| `ratioInstBlurb` | 1525–1533 | Ratio's azure needs the same sentence as Glass's, for the same reason |
| `ratioBlurb` | 1534–1542 | Ratio blurb (COPY_DECISIONS BR1, B8 shape): the denominator's P1, a |
| `amenityWhichPhrase` | 1543–1546 | Phrase it as what KEEPS the highlight. The negative form does not |
| `glassBlurb` | 1547–1553 |  |
| `infillAmenityBlurb` | 1554–1569 | Infill's amenity overlay carries no colour of its own to defend — the |
| `heightBlurb` | 1570–1585 | Uses blurb: the base zoning caveat, plus the height sentence while the |
| `floorAreaBlurb` | 1586–1597 | Permitted floor area blurb, B8 shape (COPY_DECISIONS BF1). Same P3 as |
| `roomBlurb` | 1598–1607 | Room to build blurb (COPY_DECISIONS BRB1, plan locked S278). Same P3 as |
| `usesBlurb` | 1608–1619 |  |
| `devTitle` | 1620–1625 | Development blurb, in the COPY_DECISIONS B8 shape (BD1): what the lens |
| `devBlurb` | 1626–1687 |  |
| `setBlurb` | 1688–1702 | Blurb markup (COPY_DECISIONS B8): a blank line starts a new paragraph and |
| `currentBlurb` | 1703–1719 | The active view's blurb. Read by applyView and by the camera's 2D/3D flip |
| `withColourClause` | 1720–1737 | The money/glass blurbs describe the colour transform in prose ("colour is |
| `GRID_URLS` | 1738–1744 | Glass view's spike layer: pipeline-binned 100 m cells (export_value_grid |
| `gridDetailButton` | 1745–1758 | The Detail button that selects a resolution, for the busy state in |
| `gridBytes` | 1759–1759 | Transfer size of a lazy grid, read from the network rather than written |
| `gridSize` | 1760–1774 |  |
| `fmtMB` | 1775–1785 |  |
| `showGridBusy` | 1786–1808 | The in-button sweep says WHICH control is busy; this says THAT the app is |
| `hideGridBusy` | 1809–1825 |  |
| `loadGridData` | 1826–1903 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `ensureGridData` | 1904–1957 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `warmGrid` | 1958–1982 | Speculative warm of a resolution the reader has not committed to. Silent |
| `state` | 1983–2028 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 2029–2029 |  |
| `gridFetches` | 2030–2058 |  |
| `RAMPS` | 2059–2111 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2112–2146 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2147–2160 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2161–2173 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2174–2174 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2175–2181 |  |
| `AMENITY_BANDS` | 2182–2187 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2188–2188 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2189–2193 |  |
| `lrtFuture` | 2194–2195 | The LRT bands read the open-stations column unless this view's |
| `amenityCol` | 2196–2199 |  |
| `amenityOfferable` | 2200–2202 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2203–2205 |  |
| `amenityActive` | 2206–2209 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2210–2217 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2218–2223 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2224–2242 |  |
| `gridScale` | 2243–2263 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2264–2270 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2271–2282 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2283–2285 |  |
| `quantile` | 2286–2300 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2301–2335 |  |
| `moneyBlurb` | 2336–2347 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2348–2360 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2361–2435 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2436–2436 |  |
| `gridName` | 2437–2450 |  |
| `paintBackdrop` | 2451–2488 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2489–2489 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2490–2514 |  |
| `failLoading` | 2515–2528 |  |
| `hideLoading` | 2529–2584 |  |
| `topRings` | 2585–2601 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2602–2628 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2629–2629 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2630–2642 |  |
| `svcT` | 2643–2651 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2652–2665 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2666–2666 |  |
| `fmtFire` | 2667–2668 |  |
| `fmtTransit` | 2669–2670 |  |
| `fmtBike` | 2671–2683 |  |
| `fmtRoadM` | 2684–2697 |  |
| `fmtResShare` | 2698–2700 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2701–2706 |  |
| `fmtRoadsCost` | 2707–2711 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2712–2713 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2714–2715 |  |
| `fmtBikeCost` | 2716–2727 |  |
| `servicePlaneLayer` | 2728–2761 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2762–2771 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2772–2777 |  |
| `DEV_IND_TOTAL` | 2778–2780 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2781–2786 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2787–2791 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2792–2797 |  |
| `devGridOfferable` | 2798–2799 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2800–2800 |  |
| `devCol` | 2801–2801 |  |
| `_devScale` | 2802–2802 |  |
| `devScale` | 2803–2809 |  |
| `devT` | 2810–2813 |  |
| `developmentPlaneLayer` | 2814–2831 |  |
| `fmtDev` | 2832–2855 |  |

### the 100 m grids' lattice (T-129)

| symbol | lines | what it does |
|---|---|---|
| `gridLattice` | 2856–2876 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2877–2882 |  |
| `DEV_GRID_IND_N` | 2883–2883 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2884–2886 |  |
| `devGridScale` | 2887–2913 |  |
| `devGridLayer` | 2914–2962 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2963–2964 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2965–2972 |  |
| `_infillStats` | 2973–2973 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2974–2991 |  |
| `_infillRaw` | 2992–2994 |  |
| `infillScore` | 2995–3010 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 3011–3012 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 3013–3033 |  |
| `infillColorAt` | 3034–3038 |  |
| `infillPlaneLayer` | 3039–3061 |  |
| `fmtFar` | 3062–3072 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 3073–3094 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 3095–3096 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 3097–3097 |  |
| `heightClass` | 3098–3101 |  |
| `HEIGHT_CLASS_LABELS` | 3102–3112 |  |
| `heightKnown` | 3113–3116 |  |
| `heightColor` | 3117–3126 |  |
| `FAR_STEPS` | 3127–3127 | Permitted floor area (T-123 P3): the same six-class machinery on FAR. |
| `farClass` | 3128–3131 |  |
| `FAR_CLASS_LABELS` | 3132–3132 |  |
| `farKnown` | 3133–3136 |  |
| `farColor` | 3137–3140 |  |
| `fmtFloorArea` | 3141–3144 | Floor area as the reader reads it: a multiple of the lot, FAR in brackets. |
| `ROOM_STEPS` | 3145–3145 | Room to build (T-123 P4, DECISIONS 2026-12-03): built_far_known as a |
| `roomPct` | 3146–3146 |  |
| `roomClass` | 3147–3150 |  |
| `ROOM_CLASS_LABELS` | 3151–3154 |  |
| `roomKnown` | 3155–3156 | Grey on floor area's rule, and on a null built_far_known: no known point |
| `roomColor` | 3157–3159 |  |
| `scaleLens` | 3160–3162 | Which column the one `height` view colours. A lens whose columns the file |
| `floorAreaLens` | 3163–3163 |  |
| `roomLens` | 3164–3164 |  |
| `SCALE_TITLES` | 3165–3172 |  |
| `heightCells` | 3173–3178 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3179–3240 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3241–3248 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3249–3263 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3264–3284 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3285–3285 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3286–3300 |  |
| `chgT` | 3301–3310 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3311–3341 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3342–3430 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3431–3438 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3439–3439 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3440–3447 |  |
| `deviationRate` | 3448–3500 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3501–3505 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3506–3508 |  |
| `exemptCutWord` | 3509–3540 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3541–3547 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3548–3559 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3560–3563 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3564–3568 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3569–3579 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3580–3595 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3596–3627 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3628–3705 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3706–3710 |  |
| `bandHover` | 3711–3719 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3720–3823 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3824–3828 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3829–3830 |  |
| `glassInstCells` | 3831–3838 |  |
| `glassInstCount` | 3839–3840 |  |
| `glassInstBandLayers` | 3841–3881 |  |
| `ratioInstBandLayers` | 3882–3909 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3910–3922 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3923–3924 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3925–3926 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3927–3927 |  |
| `deviationStats` | 3928–3972 |  |
| `deviationOf` | 3973–3974 |  |
| `deviationT` | 3975–3985 |  |
| `fmtDeviation` | 3986–4007 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 4008–4051 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 4052–4138 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 4139–4163 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4164–4184 |  |
| `ensureFireStations` | 4185–4201 |  |
| `transitStationsLayer` | 4202–4219 |  |
| `ensureTransitStations` | 4220–4236 |  |
| `lrtLinesLayer` | 4237–4253 |  |
| `ensureLrtLines` | 4254–4283 |  |
| `LRT_LINE_NAMES` | 4284–4284 | The City's own line colours (edmonton.ca/ets/lrt-station-locations, |
| `LRT_LINE_COLORS` | 4285–4290 |  |
| `LRT_FUTURE_COLORS` | 4291–4295 | 55% of the way to white: "a whole other colour, kept quite light" (Peter, S287). |
| `LRT_TRACK_COLORS` | 4296–4301 |  |
| `lrtStationColor` | 4302–4303 | The ring colour for a station row [lon, lat, name, lines]. |
| `lrtRingsDrawn` | 4304–4305 |  |
| `lrtRingsOn` | 4306–4306 |  |
| `lrtStationRingLayers` | 4307–4343 |  |
| `lrtTrackLayer` | 4344–4365 |  |
| `lrtLegendRow` | 4366–4382 | The legend row naming the ring colours, while the rings show. |
| `lrtCellPx` | 4383–4385 |  |
| `lrtStationCells` | 4386–4408 |  |
| `lrtCellOutline` | 4409–4426 |  |
| `ensureLrtStations` | 4427–4442 |  |
| `bikeLinesLayer` | 4443–4459 |  |
| `ensureBikeLines` | 4460–4546 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4547–4574 |  |
| `referenceUnderLayers` | 4575–4609 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4610–4626 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4627–4646 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4647–4661 |  |
| `servicesBlurb` | 4662–4673 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4674–4710 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4711–4721 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4722–4773 |  |
| `REF_TIERS` | 4774–4795 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4796–4807 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4808–4832 |  |
| `labelPool` | 4833–4840 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4841–4894 |  |
| `CHROME_IDS` | 4895–4899 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4900–4918 |  |
| `visibleLabels` | 4919–4988 |  |
| `labelLayer` | 4989–5044 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 5045–5085 |  |
| `_ratioScales` | 5086–5086 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 5087–5102 |  |
| `ratioT` | 5103–5125 |  |
| `zMatrix` | 5126–5130 |  |
| `buildLayers` | 5131–5155 |  |
| `flattenDuringEase` | 5156–5180 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 5181–5518 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5519–5548 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5549–5558 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5559–5561 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5562–5593 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5594–5600 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5601–5608 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5609–5613 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5614–5624 |  |
| `revenueLens` | 5625–5626 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5627–5659 |  |
| `SVC_COST_BASES` | 5660–5677 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5678–5686 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5687–5696 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5697–5699 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5700–5706 |  |
| `svcRank` | 5707–5711 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5712–5718 |  |
| `svcDriverReading` | 5719–5739 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5740–5740 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5741–5744 |  |
| `servicePanelFor` | 5745–5749 |  |
| `ratioPanelFor` | 5750–5775 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5776–5780 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5781–5798 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5799–5830 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5831–5836 |  |
| `sparklineSvg` | 5837–5852 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5853–5912 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5913–5918 | Development history: new supply per year |
| `devHistKey` | 5919–5928 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5929–5933 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5934–5934 |  |
| `devHistVerb` | 5935–5940 |  |
| `devHistoryFor` | 5941–5979 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5980–5999 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 6000–6019 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 6020–6055 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 6056–6058 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 6059–6122 |  |
| `syncTemporalPos` | 6123–6177 |  |
| `syncControlsTop` | 6178–6195 |  |
| `openTemporal` | 6196–6233 |  |
| `renderRevenueMix` | 6234–6308 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6309–6393 |  |
| `renderServiceCost` | 6394–6451 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6452–6455 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6456–6506 |  |
| `syncPinnedPanel` | 6507–6540 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6541–6556 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6557–6574 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6575–6622 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6623–6628 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6629–6676 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6677–6693 |  |
| `temporalClick` | 6694–6748 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6749–6756 | neighbourhood search |
| `searchMatches` | 6757–6771 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6772–6800 |  |
| `openSearch` | 6801–6813 |  |
| `closeSearch` | 6814–6832 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6833–6845 |  |
| `closeGuide` | 6846–6853 |  |
| `maybeAutoGuide` | 6854–6870 |  |
| `flyToHood` | 6871–6890 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6891–6909 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6910–6978 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6979–7361 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7362–7388 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7389–7415 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7416–7440 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7441–7532 |  |
| `REV_CUTS` | 7533–7533 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7534–7552 |  |
| `syncMetricButtons` | 7553–7576 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7577–7583 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7584–7597 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7598–7630 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7631–7635 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7636–7685 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7686–7728 |  |
| `toggleBudgetPanel` | 7729–7754 |  |
| `syncMillRates` | 7755–7788 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7789–7809 |  |
| `applyColorAdjust` | 7810–7830 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7831–7843 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7844–7858 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7859–7876 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7877–7893 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7894–7915 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7916–7932 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7933–8190 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 8191–8207 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 8208–8230 |  |
| `syncThemeChrome` | 8231–8241 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 8242–8257 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8258–8266 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8267–8277 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8278–8291 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8292–8312 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8313–8337 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8338–8346 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8347–8413 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8414–8419 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8420–8441 |  |
| `applyMoneyDetail` | 8442–8466 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8467–8478 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8479–8486 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8487–8505 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8506–8519 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8520–8535 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8536–8552 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8553–8566 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8567–8577 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8578–8823 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8824–8833 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8834–8847 |  |
| `applySvcDriver` | 8848–8880 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8881–8883 |  |
| `urlHash` | 8884–8934 |  |
| `shareLink` | 8935–8943 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8944–8955 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8956–8962 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8963–9055 |  |
| `restoreFromHash` | 9056–9074 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 9075–9738 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1253 edges)

⚠️ **A regex reference count, not a call graph** — a name in a comment or string counts, and a nested symbol is attributed to its enclosing range. Use it for *what is central* and *would this seam hold*, never as ground truth for a final module boundary.

**Most depended-on** — moving one of these touches everything below it.

| symbol | referenced by | section |
|---|---|---|
| `state` | 136 | the Lab: a container for unfinished lenses |
| `buildLayers` | 45 | geographic reference layers (all views) |
| `tc` | 35 | tunables |
| `themed` | 22 | tunables |
| `refreshLegend` | 19 | control appliers + the view/legend dispatchers |
| `applyView` | 18 | control appliers + the view/legend dispatchers |
| `METRICS` | 17 | tunables |
| `setBlurb` | 17 | the Lab: a container for unfinished lenses |
| `SERVICES` | 16 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `CELLS` | 13 | tunables |
| `lrtFuture` | 11 | the Lab: a container for unfinished lenses |
| `quantile` | 10 | the Lab: a container for unfinished lenses |
| `esc` | 10 | money view (default): the classic metric prisms |
| `ratioDenom` | 9 | services lens views (SPEC_services.md display architecture) |
| `ratioScale` | 9 | geographic reference layers (all views) |

**Section self-containment** — share of each section's outgoing edges that stay inside it. Low means a module cut on this banner would mostly import its neighbours.

| section | edges | self-contained |
|---|---|---|
| the Lab: a container for unfinished lenses | 149 | 64% |
| permitted height (T-123 step 3; DECISIONS 2026-12-01) | 21 | 57% |
| tunables | 16 | 56% |
| Infill lens (SPEC_development.md Lens B) | 27 | 52% |
| uses view (use-mix, 2026-07-03) | 4 | 50% |
| change lens: how each hood's share of the assessment base moved | 16 | 44% |
| base map (no basemap tiles for v1 — just a dark backdrop) | 5 | 40% |
| Development 100 m detail grid (layers-panel toggle, 2026-07-15) | 10 | 40% |
| neighbourhood search | 11 | 36% |
| geographic reference layers (all views) | 101 | 35% |
| loading overlay | 56 | 34% |
| deviation lens: revenue per developed acre against peer average | 6 | 33% |
| Development history: new supply per year | 114 | 31% |
| Money's revenue panel: where a hood's levy comes from | 36 | 31% |
| the same doubt, at 100 m | 100 | 30% |
| two tiers, answering two different questions | 30 | 27% |
| control appliers + the view/legend dispatchers | 261 | 20% |
| services lens views (SPEC_services.md display architecture) | 5 | 20% |
| shareable URL: the hash names the view on screen | 33 | 15% |
| how-to-read guide | 135 | 10% |
| the citywide budget panel (EXPERIMENTAL, full build only) | 13 | 8% |
| services view (SPEC_services.md UI generalization, 2026-07-05) | 20 | 0% |
| the 100 m grids' lattice (T-129) | 1 | 0% |
| the institutional uncertainty band | 3 | 0% |
| temporal lens (SPEC_temporal.md phase 3) | 4 | 0% |
| boot | 76 | 0% |

## Element ids (155) — the control surface

| id | line |
|---|---|
| `#map` | 39 |
| `#loading` | 43 |
| `#loading-box` | 44 |
| `#loading-title` | 55 |
| `#loading-blurb` | 56 |
| `#loading-spinner` | 57 |
| `#loading-text` | 58 |
| `#loading-retry` | 59 |
| `#banner` | 63 |
| `#gridbusy` | 74 |
| `#gridbusy-spinner` | 75 |
| `#gridbusy-text` | 77 |
| `#gridbusy-size` | 78 |
| `#title` | 82 |
| `#title-h` | 83 |
| `#title-p` | 87 |
| `#search` | 98 |
| `#search-btn` | 99 |
| `#search-box` | 102 |
| `#search-input` | 103 |
| `#search-close` | 107 |
| `#search-list` | 109 |
| `#guide-btn` | 117 |
| `#guide` | 119 |
| `#guide-close` | 120 |
| `#guide-ask` | 121 |
| `#guide-show` | 122 |
| `#guide-body` | 125 |
| `#temporal` | 144 |
| `#temporal-close` | 145 |
| `#temporal-name` | 146 |
| `#temporal-body` | 153 |
| `#temporal-chart` | 154 |
| `#temporal-read` | 155 |
| `#temporal-note` | 156 |
| `#temporal-hint` | 160 |
| `#millrates` | 176 |
| `#mill-head` | 177 |
| `#mill-rows` | 178 |
| `#mill-note` | 179 |
| `#budget` | 193 |
| `#budget-close` | 200 |
| `#budget-head` | 201 |
| `#budget-body` | 206 |
| `#budget-rows` | 207 |
| `#budget-other-hd` | 208 |
| `#budget-other` | 209 |
| `#budget-note` | 210 |
| `#peek` | 225 |
| `#peek-name` | 226 |
| `#peek-read` | 227 |
| `#peek-go` | 228 |
| `#controls` | 231 |
| `#toggle` | 244 |
| `#metric-row` | 245 |
| `#revcut` | 249 |
| `#moneymode` | 254 |
| `#views` | 260 |
| `#optpanel` | 274 |
| `#opt-fold` | 275 |
| `#opt-caret` | 275 |
| `#opt-body` | 276 |
| `#layers` | 277 |
| `#chgwindow-hd` | 278 |
| `#chgwindow` | 279 |
| `#labpick-hd` | 288 |
| `#labpick` | 289 |
| `#labcut-hd` | 290 |
| `#labcut` | 291 |
| `#moneydetail-hd` | 296 |
| `#moneydetail` | 297 |
| `#devmode-hd` | 302 |
| `#devmode` | 303 |
| `#amenity-hd` | 333 |
| `#amenity` | 334 |
| `#amenity-lrt-row` | 335 |
| `#amenity-lrt-on` | 336 |
| `#amenity-lrt800-row` | 338 |
| `#amenity-lrt800-on` | 339 |
| `#amenity-future-row` | 341 |
| `#amenity-future-on` | 342 |
| `#amenity-rings-row` | 344 |
| `#amenity-rings-on` | 345 |
| `#amenity-school-row` | 347 |
| `#amenity-school-on` | 348 |
| `#uses-prisms-hd` | 351 |
| `#uses-prisms` | 352 |
| `#uses-prisms-on` | 354 |
| `#devmetric-hd` | 357 |
| `#devmetric` | 358 |
| `#devwindow-hd` | 363 |
| `#devwindow` | 364 |
| `#devdetail-hd` | 369 |
| `#devdetail` | 370 |
| `#prism-hd` | 374 |
| `#prism-row` | 375 |
| `#prism-opacity` | 377 |
| `#prism-opacity-val` | 378 |
| `#services-hd` | 380 |
| `#services` | 381 |
| `#denom-hd` | 480 |
| `#denom` | 481 |
| `#ratio-denom-hd` | 485 |
| `#ratio-denom` | 486 |
| `#hoodmode` | 496 |
| `#hoodmode-btn` | 497 |
| `#coloradj` | 509 |
| `#coloradj-btn` | 510 |
| `#budget-pod` | 517 |
| `#budget-btn` | 518 |
| `#share` | 525 |
| `#share-btn` | 526 |
| `#a11y` | 529 |
| `#a11y-btn` | 530 |
| `#a11y-menu` | 531 |
| `#theme` | 533 |
| `#palette` | 538 |
| `#labels-on` | 545 |
| `#reference-on` | 553 |
| `#about` | 558 |
| `#about-btn` | 559 |
| `#about-menu` | 560 |
| `#about-src-roads` | 572 |
| `#about-src-services` | 573 |
| `#about-vintage` | 606 |
| `#about-build` | 610 |
| `#about-lot-acres` | 625 |
| `#about-modelled-roads` | 636 |
| `#about-modelled` | 658 |
| `#about-budget` | 668 |
| `#about-budget-lead` | 670 |
| `#about-budget-rows` | 671 |
| `#about-budget-note` | 672 |
| `#about-split` | 677 |
| `#about-split-lead` | 679 |
| `#about-split-class` | 680 |
| `#about-split-zone` | 682 |
| `#about-split-note` | 683 |
| `#about-updated` | 695 |
| `#botleft` | 699 |
| `#compass` | 700 |
| `#rot-ccw` | 701 |
| `#tonorth` | 708 |
| `#needle` | 710 |
| `#rot-cw` | 715 |
| `#viewbtns` | 723 |
| `#recenter` | 725 |
| `#center2d` | 726 |
| `#legend` | 728 |
| `#legend-label` | 729 |
| `#legend-min` | 731 |
| `#legend-max` | 731 |
| `#legend-cats` | 733 |
| `#revmix` | 6253 |
| `#svccost` | 6359 |
