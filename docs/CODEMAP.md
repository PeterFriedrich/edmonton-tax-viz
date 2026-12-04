# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,509-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (369 indexed)

Grouped by the file's own `// --- section ---` banners, in file order.

### tunables

| symbol | lines | what it does |
|---|---|---|
| `THEMED` | 773–775 | Colours that depend on the backdrop, one value per theme (docs/UI.md → |
| `themed` | 776–780 | Throws on a missing or mis-sized light value: deck draws `undefined` |
| `tc` | 781–786 |  |
| `CENTER` | 787–791 |  |
| `HOME` | 792–792 | The default framing — single source for the map constructor and the two |
| `HOME_2D` | 793–806 |  |
| `WINDOWS` | 807–832 | Every user-facing year range on the page derives from this block — lens |
| `CELLS` | 833–842 | Grid cell edges, in metres — the same pinning problem as WINDOWS, so the |
| `glassCellLabel` | 843–847 | Prose that describes the grid ON SCREEN, as opposed to naming a button. |
| `TOKENS` | 848–923 | Static tooltips carry {{key}} placeholders so the markup stays readable |
| `money0` | 924–926 | Per-metric display config. The clamp (colour saturation) sits at the same |
| `fmtMoney` | 927–928 |  |
| `METRICS` | 929–1050 |  |

### services lens views (SPEC_services.md display architecture)

| symbol | lines | what it does |
|---|---|---|
| `RATIO_DENOMS` | 1051–1084 | Ratio view: revenue_per_acre / <service per acre> — the acres cancel, |
| `ratioDenom` | 1085–1085 |  |
| `ratioOf` | 1086–1086 |  |
| `ratioKept` | 1087–1108 |  |

### uses view (use-mix, 2026-07-03)

| symbol | lines | what it does |
|---|---|---|
| `USE_CATEGORIES` | 1109–1121 | uses view (use-mix, 2026-07-03) |
| `USE_BY_KEY` | 1122–1149 |  |
| `dominantUse` | 1150–1191 | Largest composition share wins (ties: first in USE_CATEGORIES order). |

### services view (SPEC_services.md UI generalization, 2026-07-05)

| symbol | lines | what it does |
|---|---|---|
| `SERVICES` | 1192–1342 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `VIEWS` | 1343–1446 | Per-view chrome. money's title/blurb stay metric-driven (METRICS). |

### the Lab: a container for unfinished lenses

| symbol | lines | what it does |
|---|---|---|
| `LAB_EXPERIMENTS` | 1447–1451 | the Lab: a container for unfinished lenses |
| `inLab` | 1452–1453 |  |
| `DEVIATION_TITLES` | 1454–1458 |  |
| `deviationTitle` | 1459–1464 |  |
| `deviationKind` | 1465–1465 | "Peers", not "the Citywide Average", on the two split cuts: they are |
| `deviationPeers` | 1466–1473 |  |
| `changeBlurb` | 1474–1491 | Change-lens blurb (COPY_DECISIONS BC1, B8 shape). It follows the window |
| `glassLead` | 1492–1504 | Grid blurb (COPY_DECISIONS BG1, B8 shape). Names the metric (B6) and the |
| `glassInstBlurb` | 1505–1521 | The azure cells need a sentence for the same reason the Lab's outlined |
| `ratioInstBlurb` | 1522–1530 | Ratio's azure needs the same sentence as Glass's, for the same reason |
| `ratioBlurb` | 1531–1539 | Ratio blurb (COPY_DECISIONS BR1, B8 shape): the denominator's P1, a |
| `amenityWhichPhrase` | 1540–1543 | Phrase it as what KEEPS the highlight. The negative form does not |
| `glassBlurb` | 1544–1550 |  |
| `infillAmenityBlurb` | 1551–1566 | Infill's amenity overlay carries no colour of its own to defend — the |
| `heightBlurb` | 1567–1582 | Uses blurb: the base zoning caveat, plus the height sentence while the |
| `floorAreaBlurb` | 1583–1594 | Permitted floor area blurb, B8 shape (COPY_DECISIONS BF1). Same P3 as |
| `roomBlurb` | 1595–1604 | Room to build blurb (COPY_DECISIONS BRB1, plan locked S278). Same P3 as |
| `usesBlurb` | 1605–1616 |  |
| `devTitle` | 1617–1622 | Development blurb, in the COPY_DECISIONS B8 shape (BD1): what the lens |
| `devBlurb` | 1623–1684 |  |
| `setBlurb` | 1685–1699 | Blurb markup (COPY_DECISIONS B8): a blank line starts a new paragraph and |
| `currentBlurb` | 1700–1716 | The active view's blurb. Read by applyView and by the camera's 2D/3D flip |
| `withColourClause` | 1717–1734 | The money/glass blurbs describe the colour transform in prose ("colour is |
| `GRID_URLS` | 1735–1741 | Glass view's spike layer: pipeline-binned 100 m cells (export_value_grid |
| `gridDetailButton` | 1742–1755 | The Detail button that selects a resolution, for the busy state in |
| `gridBytes` | 1756–1756 | Transfer size of a lazy grid, read from the network rather than written |
| `gridSize` | 1757–1771 |  |
| `fmtMB` | 1772–1782 |  |
| `showGridBusy` | 1783–1805 | The in-button sweep says WHICH control is busy; this says THAT the app is |
| `hideGridBusy` | 1806–1822 |  |
| `loadGridData` | 1823–1900 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `ensureGridData` | 1901–1954 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `warmGrid` | 1955–1979 | Speculative warm of a resolution the reader has not committed to. Silent |
| `state` | 1980–2018 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 2019–2019 |  |
| `gridFetches` | 2020–2048 |  |
| `RAMPS` | 2049–2101 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2102–2136 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2137–2150 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2151–2163 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2164–2164 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2165–2171 |  |
| `AMENITY_BANDS` | 2172–2177 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2178–2178 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2179–2183 |  |
| `lrtFuture` | 2184–2185 | The LRT bands read the open-stations column unless this view's |
| `amenityCol` | 2186–2189 |  |
| `amenityOfferable` | 2190–2192 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2193–2195 |  |
| `amenityActive` | 2196–2199 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2200–2207 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2208–2213 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2214–2232 |  |
| `gridScale` | 2233–2253 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2254–2260 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2261–2272 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2273–2275 |  |
| `quantile` | 2276–2290 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2291–2325 |  |
| `moneyBlurb` | 2326–2337 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2338–2350 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2351–2404 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2405–2405 |  |
| `gridName` | 2406–2419 |  |
| `paintBackdrop` | 2420–2457 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2458–2458 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2459–2483 |  |
| `failLoading` | 2484–2497 |  |
| `hideLoading` | 2498–2553 |  |
| `topRings` | 2554–2570 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2571–2596 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2597–2597 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2598–2610 |  |
| `svcT` | 2611–2619 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2620–2633 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2634–2634 |  |
| `fmtFire` | 2635–2636 |  |
| `fmtTransit` | 2637–2638 |  |
| `fmtBike` | 2639–2651 |  |
| `fmtRoadM` | 2652–2665 |  |
| `fmtResShare` | 2666–2668 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2669–2674 |  |
| `fmtRoadsCost` | 2675–2679 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2680–2681 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2682–2683 |  |
| `fmtBikeCost` | 2684–2695 |  |
| `servicePlaneLayer` | 2696–2728 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2729–2738 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2739–2744 |  |
| `DEV_IND_TOTAL` | 2745–2747 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2748–2753 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2754–2758 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2759–2764 |  |
| `devGridOfferable` | 2765–2766 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2767–2767 |  |
| `devCol` | 2768–2768 |  |
| `_devScale` | 2769–2769 |  |
| `devScale` | 2770–2776 |  |
| `devT` | 2777–2780 |  |
| `developmentPlaneLayer` | 2781–2797 |  |
| `fmtDev` | 2798–2813 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2814–2819 |  |
| `DEV_GRID_IND_N` | 2820–2820 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2821–2823 |  |
| `devGridScale` | 2824–2850 |  |
| `devGridLayer` | 2851–2899 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2900–2901 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2902–2909 |  |
| `_infillStats` | 2910–2910 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2911–2928 |  |
| `_infillRaw` | 2929–2931 |  |
| `infillScore` | 2932–2947 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 2948–2949 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 2950–2970 |  |
| `infillColorAt` | 2971–2975 |  |
| `infillPlaneLayer` | 2976–2997 |  |
| `fmtFar` | 2998–3008 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 3009–3029 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 3030–3031 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 3032–3032 |  |
| `heightClass` | 3033–3036 |  |
| `HEIGHT_CLASS_LABELS` | 3037–3047 |  |
| `heightKnown` | 3048–3051 |  |
| `heightColor` | 3052–3061 |  |
| `FAR_STEPS` | 3062–3062 | Permitted floor area (T-123 P3): the same six-class machinery on FAR. |
| `farClass` | 3063–3066 |  |
| `FAR_CLASS_LABELS` | 3067–3067 |  |
| `farKnown` | 3068–3071 |  |
| `farColor` | 3072–3075 |  |
| `fmtFloorArea` | 3076–3079 | Floor area as the reader reads it: a multiple of the lot, FAR in brackets. |
| `ROOM_STEPS` | 3080–3080 | Room to build (T-123 P4, DECISIONS 2026-12-03): built_far_known as a |
| `roomPct` | 3081–3081 |  |
| `roomClass` | 3082–3085 |  |
| `ROOM_CLASS_LABELS` | 3086–3089 |  |
| `roomKnown` | 3090–3091 | Grey on floor area's rule, and on a null built_far_known: no known point |
| `roomColor` | 3092–3094 |  |
| `scaleLens` | 3095–3097 | Which column the one `height` view colours. A lens whose columns the file |
| `floorAreaLens` | 3098–3098 |  |
| `roomLens` | 3099–3099 |  |
| `SCALE_TITLES` | 3100–3107 |  |
| `heightCells` | 3108–3113 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3114–3170 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3171–3178 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3179–3193 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3194–3214 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3215–3215 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3216–3230 |  |
| `chgT` | 3231–3240 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3241–3271 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3272–3360 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3361–3368 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3369–3369 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3370–3377 |  |
| `deviationRate` | 3378–3430 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3431–3435 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3436–3438 |  |
| `exemptCutWord` | 3439–3470 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3471–3477 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3478–3489 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3490–3493 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3494–3498 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3499–3509 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3510–3525 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3526–3557 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3558–3635 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3636–3640 |  |
| `bandHover` | 3641–3649 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3650–3753 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3754–3758 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3759–3760 |  |
| `glassInstCells` | 3761–3768 |  |
| `glassInstCount` | 3769–3770 |  |
| `glassInstBandLayers` | 3771–3811 |  |
| `ratioInstBandLayers` | 3812–3839 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3840–3852 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3853–3854 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3855–3856 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3857–3857 |  |
| `deviationStats` | 3858–3902 |  |
| `deviationOf` | 3903–3904 |  |
| `deviationT` | 3905–3915 |  |
| `fmtDeviation` | 3916–3937 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 3938–3981 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 3982–4068 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 4069–4093 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4094–4114 |  |
| `ensureFireStations` | 4115–4131 |  |
| `transitStationsLayer` | 4132–4149 |  |
| `ensureTransitStations` | 4150–4166 |  |
| `lrtLinesLayer` | 4167–4183 |  |
| `ensureLrtLines` | 4184–4204 |  |
| `lrtRingsOn` | 4205–4205 |  |
| `lrtStationRingLayers` | 4206–4232 |  |
| `ensureLrtStations` | 4233–4248 |  |
| `bikeLinesLayer` | 4249–4265 |  |
| `ensureBikeLines` | 4266–4352 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4353–4380 |  |
| `referenceUnderLayers` | 4381–4415 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4416–4432 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4433–4452 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4453–4467 |  |
| `servicesBlurb` | 4468–4479 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4480–4516 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4517–4527 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4528–4579 |  |
| `REF_TIERS` | 4580–4601 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4602–4613 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4614–4638 |  |
| `labelPool` | 4639–4646 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4647–4700 |  |
| `CHROME_IDS` | 4701–4705 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4706–4724 |  |
| `visibleLabels` | 4725–4794 |  |
| `labelLayer` | 4795–4850 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4851–4891 |  |
| `_ratioScales` | 4892–4892 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 4893–4908 |  |
| `ratioT` | 4909–4931 |  |
| `zMatrix` | 4932–4936 |  |
| `buildLayers` | 4937–4961 |  |
| `flattenDuringEase` | 4962–4986 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 4987–5319 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5320–5349 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5350–5359 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5360–5362 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5363–5394 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5395–5401 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5402–5409 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5410–5414 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5415–5425 |  |
| `revenueLens` | 5426–5427 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5428–5460 |  |
| `SVC_COST_BASES` | 5461–5478 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5479–5487 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5488–5497 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5498–5500 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5501–5507 |  |
| `svcRank` | 5508–5512 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5513–5519 |  |
| `svcDriverReading` | 5520–5540 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5541–5541 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5542–5545 |  |
| `servicePanelFor` | 5546–5550 |  |
| `ratioPanelFor` | 5551–5576 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5577–5581 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5582–5599 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5600–5631 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5632–5637 |  |
| `sparklineSvg` | 5638–5653 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5654–5713 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5714–5719 | Development history: new supply per year |
| `devHistKey` | 5720–5729 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5730–5734 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5735–5735 |  |
| `devHistVerb` | 5736–5741 |  |
| `devHistoryFor` | 5742–5780 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5781–5800 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5801–5820 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5821–5856 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 5857–5859 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 5860–5923 |  |
| `syncTemporalPos` | 5924–5978 |  |
| `syncControlsTop` | 5979–5996 |  |
| `openTemporal` | 5997–6034 |  |
| `renderRevenueMix` | 6035–6109 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6110–6194 |  |
| `renderServiceCost` | 6195–6252 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6253–6256 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6257–6307 |  |
| `syncPinnedPanel` | 6308–6341 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6342–6357 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6358–6375 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6376–6423 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6424–6429 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6430–6477 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6478–6494 |  |
| `temporalClick` | 6495–6549 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6550–6557 | neighbourhood search |
| `searchMatches` | 6558–6572 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6573–6601 |  |
| `openSearch` | 6602–6614 |  |
| `closeSearch` | 6615–6633 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6634–6646 |  |
| `closeGuide` | 6647–6654 |  |
| `maybeAutoGuide` | 6655–6671 |  |
| `flyToHood` | 6672–6691 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6692–6710 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6711–6779 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6780–7162 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7163–7189 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7190–7216 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7217–7241 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7242–7333 |  |
| `REV_CUTS` | 7334–7334 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7335–7353 |  |
| `syncMetricButtons` | 7354–7377 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7378–7384 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7385–7398 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7399–7431 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7432–7436 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7437–7486 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7487–7529 |  |
| `toggleBudgetPanel` | 7530–7555 |  |
| `syncMillRates` | 7556–7589 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7590–7610 |  |
| `applyColorAdjust` | 7611–7631 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7632–7644 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7645–7659 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7660–7677 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7678–7694 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7695–7716 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7717–7733 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7734–7987 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 7988–8004 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 8005–8027 |  |
| `syncThemeChrome` | 8028–8038 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 8039–8054 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8055–8063 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8064–8074 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8075–8088 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8089–8108 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8109–8130 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8131–8139 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8140–8206 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8207–8212 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8213–8234 |  |
| `applyMoneyDetail` | 8235–8259 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8260–8271 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8272–8279 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8280–8298 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8299–8312 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8313–8328 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8329–8345 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8346–8359 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8360–8370 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8371–8616 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8617–8626 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8627–8640 |  |
| `applySvcDriver` | 8641–8673 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8674–8676 |  |
| `urlHash` | 8677–8723 |  |
| `shareLink` | 8724–8732 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8733–8744 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8745–8751 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8752–8838 |  |
| `restoreFromHash` | 8839–8857 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 8858–9509 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1223 edges)

⚠️ **A regex reference count, not a call graph** — a name in a comment or string counts, and a nested symbol is attributed to its enclosing range. Use it for *what is central* and *would this seam hold*, never as ground truth for a final module boundary.

**Most depended-on** — moving one of these touches everything below it.

| symbol | referenced by | section |
|---|---|---|
| `state` | 134 | the Lab: a container for unfinished lenses |
| `buildLayers` | 44 | geographic reference layers (all views) |
| `tc` | 31 | tunables |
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
| loading overlay | 57 | 33% |
| deviation lens: revenue per developed acre against peer average | 6 | 33% |
| Development history: new supply per year | 114 | 31% |
| Money's revenue panel: where a hood's levy comes from | 36 | 31% |
| two tiers, answering two different questions | 30 | 27% |
| the same doubt, at 100 m | 78 | 23% |
| control appliers + the view/legend dispatchers | 258 | 20% |
| services lens views (SPEC_services.md display architecture) | 5 | 20% |
| shareable URL: the hash names the view on screen | 31 | 16% |
| how-to-read guide | 135 | 10% |
| the citywide budget panel (EXPERIMENTAL, full build only) | 13 | 8% |
| services view (SPEC_services.md UI generalization, 2026-07-05) | 20 | 0% |
| the institutional uncertainty band | 3 | 0% |
| temporal lens (SPEC_temporal.md phase 3) | 4 | 0% |
| boot | 73 | 0% |

## Element ids (153) — the control surface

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
| `#amenity-school-row` | 344 |
| `#amenity-school-on` | 345 |
| `#uses-prisms-hd` | 348 |
| `#uses-prisms` | 349 |
| `#uses-prisms-on` | 351 |
| `#devmetric-hd` | 354 |
| `#devmetric` | 355 |
| `#devwindow-hd` | 360 |
| `#devwindow` | 361 |
| `#devdetail-hd` | 366 |
| `#devdetail` | 367 |
| `#prism-hd` | 371 |
| `#prism-row` | 372 |
| `#prism-opacity` | 374 |
| `#prism-opacity-val` | 375 |
| `#services-hd` | 377 |
| `#services` | 378 |
| `#denom-hd` | 477 |
| `#denom` | 478 |
| `#ratio-denom-hd` | 482 |
| `#ratio-denom` | 483 |
| `#hoodmode` | 493 |
| `#hoodmode-btn` | 494 |
| `#coloradj` | 506 |
| `#coloradj-btn` | 507 |
| `#budget-pod` | 514 |
| `#budget-btn` | 515 |
| `#share` | 522 |
| `#share-btn` | 523 |
| `#a11y` | 526 |
| `#a11y-btn` | 527 |
| `#a11y-menu` | 528 |
| `#theme` | 530 |
| `#palette` | 535 |
| `#labels-on` | 542 |
| `#reference-on` | 550 |
| `#about` | 555 |
| `#about-btn` | 556 |
| `#about-menu` | 557 |
| `#about-src-roads` | 569 |
| `#about-src-services` | 570 |
| `#about-vintage` | 603 |
| `#about-build` | 607 |
| `#about-lot-acres` | 622 |
| `#about-modelled-roads` | 633 |
| `#about-modelled` | 655 |
| `#about-budget` | 665 |
| `#about-budget-lead` | 667 |
| `#about-budget-rows` | 668 |
| `#about-budget-note` | 669 |
| `#about-split` | 674 |
| `#about-split-lead` | 676 |
| `#about-split-class` | 677 |
| `#about-split-zone` | 679 |
| `#about-split-note` | 680 |
| `#about-updated` | 692 |
| `#botleft` | 696 |
| `#compass` | 697 |
| `#rot-ccw` | 698 |
| `#tonorth` | 705 |
| `#needle` | 707 |
| `#rot-cw` | 712 |
| `#viewbtns` | 720 |
| `#recenter` | 722 |
| `#center2d` | 723 |
| `#legend` | 725 |
| `#legend-label` | 726 |
| `#legend-min` | 728 |
| `#legend-max` | 728 |
| `#legend-cats` | 730 |
| `#revmix` | 6054 |
| `#svccost` | 6160 |
