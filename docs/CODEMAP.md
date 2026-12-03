# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,460-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (366 indexed)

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
| `gridFetches` | 2020–2046 |  |
| `RAMPS` | 2047–2099 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2100–2134 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2135–2148 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2149–2161 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2162–2162 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2163–2169 |  |
| `AMENITY_BANDS` | 2170–2175 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2176–2176 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2177–2181 |  |
| `lrtFuture` | 2182–2183 | The LRT bands read the open-stations column unless this view's |
| `amenityCol` | 2184–2187 |  |
| `amenityOfferable` | 2188–2190 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2191–2193 |  |
| `amenityActive` | 2194–2197 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2198–2205 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2206–2211 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2212–2230 |  |
| `gridScale` | 2231–2251 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2252–2258 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2259–2270 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2271–2273 |  |
| `quantile` | 2274–2288 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2289–2323 |  |
| `moneyBlurb` | 2324–2335 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2336–2348 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2349–2402 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2403–2403 |  |
| `gridName` | 2404–2417 |  |
| `paintBackdrop` | 2418–2455 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2456–2456 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2457–2481 |  |
| `failLoading` | 2482–2495 |  |
| `hideLoading` | 2496–2551 |  |
| `topRings` | 2552–2568 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2569–2594 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2595–2595 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2596–2608 |  |
| `svcT` | 2609–2617 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2618–2631 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2632–2632 |  |
| `fmtFire` | 2633–2634 |  |
| `fmtTransit` | 2635–2636 |  |
| `fmtBike` | 2637–2649 |  |
| `fmtRoadM` | 2650–2663 |  |
| `fmtResShare` | 2664–2666 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2667–2672 |  |
| `fmtRoadsCost` | 2673–2677 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2678–2679 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2680–2681 |  |
| `fmtBikeCost` | 2682–2693 |  |
| `servicePlaneLayer` | 2694–2726 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2727–2736 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2737–2742 |  |
| `DEV_IND_TOTAL` | 2743–2745 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2746–2751 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2752–2756 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2757–2762 |  |
| `devGridOfferable` | 2763–2764 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2765–2765 |  |
| `devCol` | 2766–2766 |  |
| `_devScale` | 2767–2767 |  |
| `devScale` | 2768–2774 |  |
| `devT` | 2775–2778 |  |
| `developmentPlaneLayer` | 2779–2795 |  |
| `fmtDev` | 2796–2811 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2812–2817 |  |
| `DEV_GRID_IND_N` | 2818–2818 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2819–2821 |  |
| `devGridScale` | 2822–2848 |  |
| `devGridLayer` | 2849–2897 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2898–2899 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2900–2907 |  |
| `_infillStats` | 2908–2908 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2909–2926 |  |
| `_infillRaw` | 2927–2929 |  |
| `infillScore` | 2930–2945 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 2946–2947 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 2948–2968 |  |
| `infillColorAt` | 2969–2973 |  |
| `infillPlaneLayer` | 2974–2995 |  |
| `fmtFar` | 2996–3006 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 3007–3027 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 3028–3029 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 3030–3030 |  |
| `heightClass` | 3031–3034 |  |
| `HEIGHT_CLASS_LABELS` | 3035–3045 |  |
| `heightKnown` | 3046–3049 |  |
| `heightColor` | 3050–3059 |  |
| `FAR_STEPS` | 3060–3060 | Permitted floor area (T-123 P3): the same six-class machinery on FAR. |
| `farClass` | 3061–3064 |  |
| `FAR_CLASS_LABELS` | 3065–3065 |  |
| `farKnown` | 3066–3069 |  |
| `farColor` | 3070–3073 |  |
| `fmtFloorArea` | 3074–3077 | Floor area as the reader reads it: a multiple of the lot, FAR in brackets. |
| `ROOM_STEPS` | 3078–3078 | Room to build (T-123 P4, DECISIONS 2026-12-03): built_far_known as a |
| `roomPct` | 3079–3079 |  |
| `roomClass` | 3080–3083 |  |
| `ROOM_CLASS_LABELS` | 3084–3087 |  |
| `roomKnown` | 3088–3089 | Grey on floor area's rule, and on a null built_far_known: no known point |
| `roomColor` | 3090–3092 |  |
| `scaleLens` | 3093–3095 | Which column the one `height` view colours. A lens whose columns the file |
| `floorAreaLens` | 3096–3096 |  |
| `roomLens` | 3097–3097 |  |
| `SCALE_TITLES` | 3098–3105 |  |
| `heightCells` | 3106–3111 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3112–3168 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3169–3176 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3177–3191 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3192–3212 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3213–3213 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3214–3228 |  |
| `chgT` | 3229–3238 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3239–3269 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3270–3358 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3359–3366 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3367–3367 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3368–3375 |  |
| `deviationRate` | 3376–3428 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3429–3433 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3434–3436 |  |
| `exemptCutWord` | 3437–3468 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3469–3475 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3476–3487 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3488–3491 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3492–3496 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3497–3507 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3508–3523 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3524–3555 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3556–3633 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3634–3638 |  |
| `bandHover` | 3639–3647 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3648–3751 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3752–3756 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3757–3758 |  |
| `glassInstCells` | 3759–3766 |  |
| `glassInstCount` | 3767–3768 |  |
| `glassInstBandLayers` | 3769–3809 |  |
| `ratioInstBandLayers` | 3810–3837 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3838–3850 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3851–3852 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3853–3854 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3855–3855 |  |
| `deviationStats` | 3856–3900 |  |
| `deviationOf` | 3901–3902 |  |
| `deviationT` | 3903–3913 |  |
| `fmtDeviation` | 3914–3935 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 3936–3979 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 3980–4066 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 4067–4091 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4092–4112 |  |
| `ensureFireStations` | 4113–4129 |  |
| `transitStationsLayer` | 4130–4147 |  |
| `ensureTransitStations` | 4148–4164 |  |
| `lrtLinesLayer` | 4165–4181 |  |
| `ensureLrtLines` | 4182–4199 |  |
| `bikeLinesLayer` | 4200–4216 |  |
| `ensureBikeLines` | 4217–4303 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4304–4331 |  |
| `referenceUnderLayers` | 4332–4366 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4367–4383 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4384–4403 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4404–4418 |  |
| `servicesBlurb` | 4419–4430 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4431–4467 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4468–4478 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4479–4530 |  |
| `REF_TIERS` | 4531–4552 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4553–4564 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4565–4589 |  |
| `labelPool` | 4590–4597 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4598–4651 |  |
| `CHROME_IDS` | 4652–4656 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4657–4675 |  |
| `visibleLabels` | 4676–4745 |  |
| `labelLayer` | 4746–4801 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4802–4842 |  |
| `_ratioScales` | 4843–4843 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 4844–4859 |  |
| `ratioT` | 4860–4882 |  |
| `zMatrix` | 4883–4887 |  |
| `buildLayers` | 4888–4912 |  |
| `flattenDuringEase` | 4913–4937 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 4938–5270 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5271–5300 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5301–5310 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5311–5313 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5314–5345 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5346–5352 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5353–5360 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5361–5365 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5366–5376 |  |
| `revenueLens` | 5377–5378 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5379–5411 |  |
| `SVC_COST_BASES` | 5412–5429 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5430–5438 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5439–5448 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5449–5451 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5452–5458 |  |
| `svcRank` | 5459–5463 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5464–5470 |  |
| `svcDriverReading` | 5471–5491 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5492–5492 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5493–5496 |  |
| `servicePanelFor` | 5497–5501 |  |
| `ratioPanelFor` | 5502–5527 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5528–5532 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5533–5550 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5551–5582 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5583–5588 |  |
| `sparklineSvg` | 5589–5604 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5605–5664 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5665–5670 | Development history: new supply per year |
| `devHistKey` | 5671–5680 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5681–5685 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5686–5686 |  |
| `devHistVerb` | 5687–5692 |  |
| `devHistoryFor` | 5693–5731 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5732–5751 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5752–5771 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5772–5807 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 5808–5810 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 5811–5874 |  |
| `syncTemporalPos` | 5875–5929 |  |
| `syncControlsTop` | 5930–5947 |  |
| `openTemporal` | 5948–5985 |  |
| `renderRevenueMix` | 5986–6060 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6061–6145 |  |
| `renderServiceCost` | 6146–6203 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6204–6207 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6208–6258 |  |
| `syncPinnedPanel` | 6259–6292 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6293–6308 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6309–6326 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6327–6374 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6375–6380 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6381–6428 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6429–6445 |  |
| `temporalClick` | 6446–6500 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6501–6508 | neighbourhood search |
| `searchMatches` | 6509–6523 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6524–6552 |  |
| `openSearch` | 6553–6565 |  |
| `closeSearch` | 6566–6584 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6585–6597 |  |
| `closeGuide` | 6598–6605 |  |
| `maybeAutoGuide` | 6606–6622 |  |
| `flyToHood` | 6623–6642 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6643–6661 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6662–6730 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6731–7113 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7114–7140 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7141–7167 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7168–7192 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7193–7284 |  |
| `REV_CUTS` | 7285–7285 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7286–7304 |  |
| `syncMetricButtons` | 7305–7328 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7329–7335 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7336–7349 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7350–7382 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7383–7387 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7388–7437 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7438–7480 |  |
| `toggleBudgetPanel` | 7481–7506 |  |
| `syncMillRates` | 7507–7540 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7541–7561 |  |
| `applyColorAdjust` | 7562–7582 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7583–7595 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7596–7610 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7611–7628 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7629–7645 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7646–7667 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7668–7684 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7685–7938 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 7939–7955 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 7956–7978 |  |
| `syncThemeChrome` | 7979–7989 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 7990–8005 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8006–8014 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8015–8025 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8026–8039 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8040–8059 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8060–8081 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8082–8090 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8091–8157 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8158–8163 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8164–8185 |  |
| `applyMoneyDetail` | 8186–8210 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8211–8222 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8223–8230 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8231–8249 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8250–8263 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8264–8279 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8280–8296 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8297–8310 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8311–8321 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8322–8567 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8568–8577 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8578–8591 |  |
| `applySvcDriver` | 8592–8624 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8625–8627 |  |
| `urlHash` | 8628–8674 |  |
| `shareLink` | 8675–8683 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8684–8695 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8696–8702 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8703–8789 |  |
| `restoreFromHash` | 8790–8808 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 8809–9460 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1215 edges)

⚠️ **A regex reference count, not a call graph** — a name in a comment or string counts, and a nested symbol is attributed to its enclosing range. Use it for *what is central* and *would this seam hold*, never as ground truth for a final module boundary.

**Most depended-on** — moving one of these touches everything below it.

| symbol | referenced by | section |
|---|---|---|
| `state` | 133 | the Lab: a container for unfinished lenses |
| `buildLayers` | 43 | geographic reference layers (all views) |
| `tc` | 30 | tunables |
| `themed` | 18 | tunables |
| `applyView` | 18 | control appliers + the view/legend dispatchers |
| `METRICS` | 17 | tunables |
| `refreshLegend` | 17 | control appliers + the view/legend dispatchers |
| `setBlurb` | 17 | the Lab: a container for unfinished lenses |
| `SERVICES` | 16 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `CELLS` | 13 | tunables |
| `lrtFuture` | 10 | the Lab: a container for unfinished lenses |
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
| the same doubt, at 100 m | 70 | 21% |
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
| `#revmix` | 6005 |
| `#svccost` | 6111 |
