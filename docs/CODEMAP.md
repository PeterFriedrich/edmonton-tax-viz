# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,667-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (373 indexed)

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
| `ensureLrtLines` | 4254–4274 |  |
| `lrtRingsOn` | 4275–4275 |  |
| `lrtStationRingLayers` | 4276–4318 |  |
| `lrtCellPx` | 4319–4321 |  |
| `lrtStationCells` | 4322–4344 |  |
| `lrtCellOutline` | 4345–4361 |  |
| `ensureLrtStations` | 4362–4377 |  |
| `bikeLinesLayer` | 4378–4394 |  |
| `ensureBikeLines` | 4395–4481 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4482–4509 |  |
| `referenceUnderLayers` | 4510–4544 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4545–4561 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4562–4581 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4582–4596 |  |
| `servicesBlurb` | 4597–4608 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4609–4645 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4646–4656 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4657–4708 |  |
| `REF_TIERS` | 4709–4730 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4731–4742 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4743–4767 |  |
| `labelPool` | 4768–4775 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4776–4829 |  |
| `CHROME_IDS` | 4830–4834 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4835–4853 |  |
| `visibleLabels` | 4854–4923 |  |
| `labelLayer` | 4924–4979 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4980–5020 |  |
| `_ratioScales` | 5021–5021 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 5022–5037 |  |
| `ratioT` | 5038–5060 |  |
| `zMatrix` | 5061–5065 |  |
| `buildLayers` | 5066–5090 |  |
| `flattenDuringEase` | 5091–5115 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 5116–5453 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5454–5483 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5484–5493 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5494–5496 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5497–5528 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5529–5535 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5536–5543 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5544–5548 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5549–5559 |  |
| `revenueLens` | 5560–5561 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5562–5594 |  |
| `SVC_COST_BASES` | 5595–5612 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5613–5621 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5622–5631 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5632–5634 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5635–5641 |  |
| `svcRank` | 5642–5646 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5647–5653 |  |
| `svcDriverReading` | 5654–5674 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5675–5675 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5676–5679 |  |
| `servicePanelFor` | 5680–5684 |  |
| `ratioPanelFor` | 5685–5710 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5711–5715 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5716–5733 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5734–5765 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5766–5771 |  |
| `sparklineSvg` | 5772–5787 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5788–5847 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5848–5853 | Development history: new supply per year |
| `devHistKey` | 5854–5863 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5864–5868 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5869–5869 |  |
| `devHistVerb` | 5870–5875 |  |
| `devHistoryFor` | 5876–5914 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5915–5934 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5935–5954 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5955–5990 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 5991–5993 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 5994–6057 |  |
| `syncTemporalPos` | 6058–6112 |  |
| `syncControlsTop` | 6113–6130 |  |
| `openTemporal` | 6131–6168 |  |
| `renderRevenueMix` | 6169–6243 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6244–6328 |  |
| `renderServiceCost` | 6329–6386 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6387–6390 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6391–6441 |  |
| `syncPinnedPanel` | 6442–6475 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6476–6491 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6492–6509 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6510–6557 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6558–6563 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6564–6611 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6612–6628 |  |
| `temporalClick` | 6629–6683 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6684–6691 | neighbourhood search |
| `searchMatches` | 6692–6706 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6707–6735 |  |
| `openSearch` | 6736–6748 |  |
| `closeSearch` | 6749–6767 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6768–6780 |  |
| `closeGuide` | 6781–6788 |  |
| `maybeAutoGuide` | 6789–6805 |  |
| `flyToHood` | 6806–6825 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6826–6844 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6845–6913 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6914–7296 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7297–7323 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7324–7350 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7351–7375 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7376–7467 |  |
| `REV_CUTS` | 7468–7468 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7469–7487 |  |
| `syncMetricButtons` | 7488–7511 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7512–7518 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7519–7532 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7533–7565 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7566–7570 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7571–7620 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7621–7663 |  |
| `toggleBudgetPanel` | 7664–7689 |  |
| `syncMillRates` | 7690–7723 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7724–7744 |  |
| `applyColorAdjust` | 7745–7765 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7766–7778 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7779–7793 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7794–7811 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7812–7828 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7829–7850 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7851–7867 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7868–8121 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 8122–8138 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 8139–8161 |  |
| `syncThemeChrome` | 8162–8172 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 8173–8188 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8189–8197 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8198–8208 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8209–8222 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8223–8242 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8243–8267 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8268–8276 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8277–8343 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8344–8349 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8350–8371 |  |
| `applyMoneyDetail` | 8372–8396 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8397–8408 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8409–8416 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8417–8435 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8436–8449 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8450–8465 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8466–8482 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8483–8496 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8497–8507 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8508–8753 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8754–8763 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8764–8777 |  |
| `applySvcDriver` | 8778–8810 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8811–8813 |  |
| `urlHash` | 8814–8864 |  |
| `shareLink` | 8865–8873 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8874–8885 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8886–8892 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8893–8985 |  |
| `restoreFromHash` | 8986–9004 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 9005–9667 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1234 edges)

⚠️ **A regex reference count, not a call graph** — a name in a comment or string counts, and a nested symbol is attributed to its enclosing range. Use it for *what is central* and *would this seam hold*, never as ground truth for a final module boundary.

**Most depended-on** — moving one of these touches everything below it.

| symbol | referenced by | section |
|---|---|---|
| `state` | 135 | the Lab: a container for unfinished lenses |
| `buildLayers` | 45 | geographic reference layers (all views) |
| `tc` | 32 | tunables |
| `themed` | 19 | tunables |
| `applyView` | 18 | control appliers + the view/legend dispatchers |
| `METRICS` | 17 | tunables |
| `refreshLegend` | 17 | control appliers + the view/legend dispatchers |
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
| two tiers, answering two different questions | 30 | 27% |
| the same doubt, at 100 m | 84 | 25% |
| control appliers + the view/legend dispatchers | 259 | 20% |
| services lens views (SPEC_services.md display architecture) | 5 | 20% |
| shareable URL: the hash names the view on screen | 33 | 15% |
| how-to-read guide | 135 | 10% |
| the citywide budget panel (EXPERIMENTAL, full build only) | 13 | 8% |
| services view (SPEC_services.md UI generalization, 2026-07-05) | 20 | 0% |
| the 100 m grids' lattice (T-129) | 1 | 0% |
| the institutional uncertainty band | 3 | 0% |
| temporal lens (SPEC_temporal.md phase 3) | 4 | 0% |
| boot | 75 | 0% |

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
| `#revmix` | 6188 |
| `#svccost` | 6294 |
