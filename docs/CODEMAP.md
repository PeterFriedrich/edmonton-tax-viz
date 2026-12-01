# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,271-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (347 indexed)

Grouped by the file's own `// --- section ---` banners, in file order.

### tunables

| symbol | lines | what it does |
|---|---|---|
| `THEMED` | 772–774 | Colours that depend on the backdrop, one value per theme (docs/UI.md → |
| `themed` | 775–779 | Throws on a missing or mis-sized light value: deck draws `undefined` |
| `tc` | 780–785 |  |
| `CENTER` | 786–790 |  |
| `HOME` | 791–791 | The default framing — single source for the map constructor and the two |
| `HOME_2D` | 792–805 |  |
| `WINDOWS` | 806–831 | Every user-facing year range on the page derives from this block — lens |
| `CELLS` | 832–841 | Grid cell edges, in metres — the same pinning problem as WINDOWS, so the |
| `glassCellLabel` | 842–846 | Prose that describes the grid ON SCREEN, as opposed to naming a button. |
| `TOKENS` | 847–922 | Static tooltips carry {{key}} placeholders so the markup stays readable |
| `money0` | 923–925 | Per-metric display config. The clamp (colour saturation) sits at the same |
| `fmtMoney` | 926–927 |  |
| `METRICS` | 928–1049 |  |

### services lens views (SPEC_services.md display architecture)

| symbol | lines | what it does |
|---|---|---|
| `RATIO_DENOMS` | 1050–1083 | Ratio view: revenue_per_acre / <service per acre> — the acres cancel, |
| `ratioDenom` | 1084–1084 |  |
| `ratioOf` | 1085–1085 |  |
| `ratioKept` | 1086–1107 |  |

### uses view (use-mix, 2026-07-03)

| symbol | lines | what it does |
|---|---|---|
| `USE_CATEGORIES` | 1108–1120 | uses view (use-mix, 2026-07-03) |
| `USE_BY_KEY` | 1121–1148 |  |
| `dominantUse` | 1149–1190 | Largest composition share wins (ties: first in USE_CATEGORIES order). |

### services view (SPEC_services.md UI generalization, 2026-07-05)

| symbol | lines | what it does |
|---|---|---|
| `SERVICES` | 1191–1341 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `VIEWS` | 1342–1445 | Per-view chrome. money's title/blurb stay metric-driven (METRICS). |

### the Lab: a container for unfinished lenses

| symbol | lines | what it does |
|---|---|---|
| `LAB_EXPERIMENTS` | 1446–1450 | the Lab: a container for unfinished lenses |
| `inLab` | 1451–1452 |  |
| `DEVIATION_TITLES` | 1453–1457 |  |
| `deviationTitle` | 1458–1463 |  |
| `deviationKind` | 1464–1464 | "Peers", not "the Citywide Average", on the two split cuts: they are |
| `deviationPeers` | 1465–1472 |  |
| `changeBlurb` | 1473–1490 | Change-lens blurb (COPY_DECISIONS BC1, B8 shape). It follows the window |
| `glassLead` | 1491–1503 | Grid blurb (COPY_DECISIONS BG1, B8 shape). Names the metric (B6) and the |
| `glassInstBlurb` | 1504–1520 | The azure cells need a sentence for the same reason the Lab's outlined |
| `ratioInstBlurb` | 1521–1529 | Ratio's azure needs the same sentence as Glass's, for the same reason |
| `ratioBlurb` | 1530–1538 | Ratio blurb (COPY_DECISIONS BR1, B8 shape): the denominator's P1, a |
| `amenityWhichPhrase` | 1539–1541 | Phrase it as what KEEPS the highlight. The negative form does not |
| `glassBlurb` | 1542–1548 |  |
| `infillAmenityBlurb` | 1549–1564 | Infill's amenity overlay carries no colour of its own to defend — the |
| `heightBlurb` | 1565–1576 | Uses blurb: the base zoning caveat, plus the height sentence while the |
| `usesBlurb` | 1577–1588 |  |
| `devTitle` | 1589–1594 | Development blurb, in the COPY_DECISIONS B8 shape (BD1): what the lens |
| `devBlurb` | 1595–1656 |  |
| `setBlurb` | 1657–1671 | Blurb markup (COPY_DECISIONS B8): a blank line starts a new paragraph and |
| `currentBlurb` | 1672–1688 | The active view's blurb. Read by applyView and by the camera's 2D/3D flip |
| `withColourClause` | 1689–1706 | The money/glass blurbs describe the colour transform in prose ("colour is |
| `GRID_URLS` | 1707–1713 | Glass view's spike layer: pipeline-binned 100 m cells (export_value_grid |
| `gridDetailButton` | 1714–1727 | The Detail button that selects a resolution, for the busy state in |
| `gridBytes` | 1728–1728 | Transfer size of a lazy grid, read from the network rather than written |
| `gridSize` | 1729–1743 |  |
| `fmtMB` | 1744–1754 |  |
| `showGridBusy` | 1755–1777 | The in-button sweep says WHICH control is busy; this says THAT the app is |
| `hideGridBusy` | 1778–1794 |  |
| `loadGridData` | 1795–1859 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `ensureGridData` | 1860–1913 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `warmGrid` | 1914–1938 | Speculative warm of a resolution the reader has not committed to. Silent |
| `state` | 1939–1973 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 1974–1974 |  |
| `gridFetches` | 1975–2001 |  |
| `RAMPS` | 2002–2054 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2055–2089 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2090–2103 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2104–2116 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2117–2117 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2118–2124 |  |
| `AMENITY_BANDS` | 2125–2130 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2131–2131 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2132–2132 |  |
| `AMENITY_COL` | 2133–2135 |  |
| `amenityOfferable` | 2136–2138 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2139–2141 |  |
| `amenityActive` | 2142–2145 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2146–2153 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2154–2159 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2160–2178 |  |
| `gridScale` | 2179–2199 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2200–2206 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2207–2218 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2219–2221 |  |
| `quantile` | 2222–2236 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2237–2271 |  |
| `moneyBlurb` | 2272–2283 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2284–2296 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2297–2350 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2351–2351 |  |
| `gridName` | 2352–2365 |  |
| `paintBackdrop` | 2366–2403 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2404–2404 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2405–2429 |  |
| `failLoading` | 2430–2443 |  |
| `hideLoading` | 2444–2499 |  |
| `topRings` | 2500–2516 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2517–2542 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2543–2543 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2544–2556 |  |
| `svcT` | 2557–2565 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2566–2579 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2580–2580 |  |
| `fmtFire` | 2581–2582 |  |
| `fmtTransit` | 2583–2584 |  |
| `fmtBike` | 2585–2597 |  |
| `fmtRoadM` | 2598–2611 |  |
| `fmtResShare` | 2612–2614 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2615–2620 |  |
| `fmtRoadsCost` | 2621–2625 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2626–2627 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2628–2629 |  |
| `fmtBikeCost` | 2630–2641 |  |
| `servicePlaneLayer` | 2642–2674 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2675–2684 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2685–2690 |  |
| `DEV_IND_TOTAL` | 2691–2693 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2694–2699 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2700–2704 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2705–2710 |  |
| `devGridOfferable` | 2711–2712 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2713–2713 |  |
| `devCol` | 2714–2714 |  |
| `_devScale` | 2715–2715 |  |
| `devScale` | 2716–2722 |  |
| `devT` | 2723–2726 |  |
| `developmentPlaneLayer` | 2727–2743 |  |
| `fmtDev` | 2744–2759 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2760–2765 |  |
| `DEV_GRID_IND_N` | 2766–2766 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2767–2769 |  |
| `devGridScale` | 2770–2796 |  |
| `devGridLayer` | 2797–2845 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2846–2847 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2848–2855 |  |
| `_infillStats` | 2856–2856 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2857–2874 |  |
| `_infillRaw` | 2875–2877 |  |
| `infillScore` | 2878–2893 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 2894–2895 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 2896–2916 |  |
| `infillColorAt` | 2917–2921 |  |
| `infillPlaneLayer` | 2922–2943 |  |
| `fmtFar` | 2944–2954 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 2955–2975 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 2976–2977 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 2978–2978 |  |
| `heightClass` | 2979–2982 |  |
| `HEIGHT_CLASS_LABELS` | 2983–2993 |  |
| `heightKnown` | 2994–2997 |  |
| `heightColor` | 2998–3004 |  |
| `heightCells` | 3005–3010 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3011–3067 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3068–3075 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3076–3090 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3091–3111 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3112–3112 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3113–3127 |  |
| `chgT` | 3128–3137 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3138–3168 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3169–3257 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3258–3265 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3266–3266 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3267–3274 |  |
| `deviationRate` | 3275–3327 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3328–3332 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3333–3335 |  |
| `exemptCutWord` | 3336–3367 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3368–3374 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3375–3386 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3387–3390 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3391–3395 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3396–3406 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3407–3422 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3423–3454 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3455–3532 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3533–3537 |  |
| `bandHover` | 3538–3546 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3547–3650 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3651–3655 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3656–3657 |  |
| `glassInstCells` | 3658–3665 |  |
| `glassInstCount` | 3666–3667 |  |
| `glassInstBandLayers` | 3668–3708 |  |
| `ratioInstBandLayers` | 3709–3736 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3737–3749 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3750–3751 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3752–3753 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3754–3754 |  |
| `deviationStats` | 3755–3799 |  |
| `deviationOf` | 3800–3801 |  |
| `deviationT` | 3802–3812 |  |
| `fmtDeviation` | 3813–3834 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 3835–3878 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 3879–3965 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 3966–3990 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 3991–4011 |  |
| `ensureFireStations` | 4012–4028 |  |
| `transitStationsLayer` | 4029–4046 |  |
| `ensureTransitStations` | 4047–4063 |  |
| `lrtLinesLayer` | 4064–4080 |  |
| `ensureLrtLines` | 4081–4098 |  |
| `bikeLinesLayer` | 4099–4115 |  |
| `ensureBikeLines` | 4116–4202 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4203–4230 |  |
| `referenceUnderLayers` | 4231–4265 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4266–4282 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4283–4302 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4303–4317 |  |
| `servicesBlurb` | 4318–4329 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4330–4366 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4367–4377 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4378–4429 |  |
| `REF_TIERS` | 4430–4451 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4452–4463 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4464–4488 |  |
| `labelPool` | 4489–4496 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4497–4550 |  |
| `CHROME_IDS` | 4551–4555 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4556–4574 |  |
| `visibleLabels` | 4575–4644 |  |
| `labelLayer` | 4645–4700 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4701–4741 |  |
| `_ratioScales` | 4742–4742 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 4743–4758 |  |
| `ratioT` | 4759–4781 |  |
| `zMatrix` | 4782–4786 |  |
| `buildLayers` | 4787–4811 |  |
| `flattenDuringEase` | 4812–4836 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 4837–5169 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5170–5199 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5200–5209 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5210–5212 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5213–5244 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5245–5251 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5252–5259 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5260–5264 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5265–5275 |  |
| `revenueLens` | 5276–5277 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5278–5310 |  |
| `SVC_COST_BASES` | 5311–5328 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5329–5337 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5338–5347 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5348–5350 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5351–5357 |  |
| `svcRank` | 5358–5362 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5363–5369 |  |
| `svcDriverReading` | 5370–5390 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5391–5391 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5392–5395 |  |
| `servicePanelFor` | 5396–5400 |  |
| `ratioPanelFor` | 5401–5426 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5427–5431 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5432–5449 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5450–5481 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5482–5487 |  |
| `sparklineSvg` | 5488–5503 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5504–5563 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5564–5569 | Development history: new supply per year |
| `devHistKey` | 5570–5579 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5580–5584 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5585–5585 |  |
| `devHistVerb` | 5586–5591 |  |
| `devHistoryFor` | 5592–5630 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5631–5650 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5651–5670 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5671–5706 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 5707–5709 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 5710–5773 |  |
| `syncTemporalPos` | 5774–5828 |  |
| `syncControlsTop` | 5829–5846 |  |
| `openTemporal` | 5847–5884 |  |
| `renderRevenueMix` | 5885–5959 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 5960–6044 |  |
| `renderServiceCost` | 6045–6102 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6103–6106 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6107–6157 |  |
| `syncPinnedPanel` | 6158–6191 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6192–6207 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6208–6225 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6226–6273 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6274–6279 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6280–6327 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6328–6344 |  |
| `temporalClick` | 6345–6399 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6400–6407 | neighbourhood search |
| `searchMatches` | 6408–6422 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6423–6451 |  |
| `openSearch` | 6452–6464 |  |
| `closeSearch` | 6465–6483 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6484–6496 |  |
| `closeGuide` | 6497–6504 |  |
| `maybeAutoGuide` | 6505–6521 |  |
| `flyToHood` | 6522–6541 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6542–6560 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6561–6629 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6630–7012 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7013–7034 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `tooltipFor` | 7035–7126 |  |
| `REV_CUTS` | 7127–7127 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7128–7146 |  |
| `syncMetricButtons` | 7147–7170 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7171–7177 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7178–7191 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7192–7224 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7225–7229 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7230–7279 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7280–7322 |  |
| `toggleBudgetPanel` | 7323–7348 |  |
| `syncMillRates` | 7349–7382 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7383–7403 |  |
| `applyColorAdjust` | 7404–7424 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7425–7437 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7438–7452 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7453–7470 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7471–7487 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7488–7509 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7510–7526 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7527–7774 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 7775–7791 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 7792–7814 |  |
| `syncThemeChrome` | 7815–7825 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 7826–7841 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 7842–7850 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 7851–7861 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 7862–7873 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 7874–7893 | Toggle one amenity band. Infill only — the rows are hidden elsewhere and |
| `syncAmenityControls` | 7894–7910 | Show the amenity section in Infill only (2026-08-26 — Glass reads the |
| `heightOfferable` | 7911–7911 | Uses' Land use / Permitted height toggle (T-123 step 3), the #devmode |
| `syncUsesMode` | 7912–7926 |  |
| `applyUsesMode` | 7927–7938 |  |
| `syncDevControls` | 7939–7986 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 7987–7992 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 7993–8014 |  |
| `applyMoneyDetail` | 8015–8039 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8040–8051 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8052–8059 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8060–8078 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8079–8089 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8090–8097 | Development's Housing/Infill lens toggle (full build only). Infill is a |
| `syncLabControls` | 8098–8114 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8115–8128 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8129–8139 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8140–8386 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8387–8396 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8397–8410 |  |
| `applySvcDriver` | 8411–8443 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8444–8446 |  |
| `urlHash` | 8447–8492 |  |
| `shareLink` | 8493–8501 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8502–8513 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8514–8520 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8521–8600 |  |
| `restoreFromHash` | 8601–8619 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 8620–9271 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1158 edges)

⚠️ **A regex reference count, not a call graph** — a name in a comment or string counts, and a nested symbol is attributed to its enclosing range. Use it for *what is central* and *would this seam hold*, never as ground truth for a final module boundary.

**Most depended-on** — moving one of these touches everything below it.

| symbol | referenced by | section |
|---|---|---|
| `state` | 132 | the Lab: a container for unfinished lenses |
| `buildLayers` | 42 | geographic reference layers (all views) |
| `tc` | 29 | tunables |
| `themed` | 18 | tunables |
| `applyView` | 18 | control appliers + the view/legend dispatchers |
| `METRICS` | 17 | tunables |
| `SERVICES` | 16 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `refreshLegend` | 16 | control appliers + the view/legend dispatchers |
| `setBlurb` | 16 | the Lab: a container for unfinished lenses |
| `CELLS` | 13 | tunables |
| `quantile` | 10 | the Lab: a container for unfinished lenses |
| `esc` | 10 | money view (default): the classic metric prisms |
| `ratioDenom` | 9 | services lens views (SPEC_services.md display architecture) |
| `ratioScale` | 9 | geographic reference layers (all views) |
| `deviationStats` | 9 | the same doubt, at 100 m |

**Section self-containment** — share of each section's outgoing edges that stay inside it. Low means a module cut on this banner would mostly import its neighbours.

| section | edges | self-contained |
|---|---|---|
| the Lab: a container for unfinished lenses | 132 | 63% |
| tunables | 16 | 56% |
| Infill lens (SPEC_development.md Lens B) | 27 | 52% |
| uses view (use-mix, 2026-07-03) | 4 | 50% |
| permitted height (T-123 step 3; DECISIONS 2026-12-01) | 11 | 45% |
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
| control appliers + the view/legend dispatchers | 245 | 21% |
| services lens views (SPEC_services.md display architecture) | 5 | 20% |
| shareable URL: the hash names the view on screen | 29 | 17% |
| how-to-read guide | 120 | 9% |
| the citywide budget panel (EXPERIMENTAL, full build only) | 13 | 8% |
| services view (SPEC_services.md UI generalization, 2026-07-05) | 19 | 0% |
| the institutional uncertainty band | 3 | 0% |
| temporal lens (SPEC_temporal.md phase 3) | 4 | 0% |
| boot | 74 | 0% |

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
| `#amenity-hd` | 325 |
| `#amenity` | 326 |
| `#amenity-lrt-row` | 327 |
| `#amenity-lrt-on` | 328 |
| `#amenity-lrt800-row` | 330 |
| `#amenity-lrt800-on` | 331 |
| `#amenity-school-row` | 333 |
| `#amenity-school-on` | 334 |
| `#usesmode-hd` | 337 |
| `#usesmode` | 338 |
| `#uses-prisms-hd` | 342 |
| `#uses-prisms` | 343 |
| `#uses-prisms-on` | 345 |
| `#devmode-hd` | 348 |
| `#devmode` | 349 |
| `#devmetric-hd` | 353 |
| `#devmetric` | 354 |
| `#devwindow-hd` | 359 |
| `#devwindow` | 360 |
| `#devdetail-hd` | 365 |
| `#devdetail` | 366 |
| `#prism-hd` | 370 |
| `#prism-row` | 371 |
| `#prism-opacity` | 373 |
| `#prism-opacity-val` | 374 |
| `#services-hd` | 376 |
| `#services` | 377 |
| `#denom-hd` | 476 |
| `#denom` | 477 |
| `#ratio-denom-hd` | 481 |
| `#ratio-denom` | 482 |
| `#hoodmode` | 492 |
| `#hoodmode-btn` | 493 |
| `#coloradj` | 505 |
| `#coloradj-btn` | 506 |
| `#budget-pod` | 513 |
| `#budget-btn` | 514 |
| `#share` | 521 |
| `#share-btn` | 522 |
| `#a11y` | 525 |
| `#a11y-btn` | 526 |
| `#a11y-menu` | 527 |
| `#theme` | 529 |
| `#palette` | 534 |
| `#labels-on` | 541 |
| `#reference-on` | 549 |
| `#about` | 554 |
| `#about-btn` | 555 |
| `#about-menu` | 556 |
| `#about-src-roads` | 568 |
| `#about-src-services` | 569 |
| `#about-vintage` | 602 |
| `#about-build` | 606 |
| `#about-lot-acres` | 621 |
| `#about-modelled-roads` | 632 |
| `#about-modelled` | 654 |
| `#about-budget` | 664 |
| `#about-budget-lead` | 666 |
| `#about-budget-rows` | 667 |
| `#about-budget-note` | 668 |
| `#about-split` | 673 |
| `#about-split-lead` | 675 |
| `#about-split-class` | 676 |
| `#about-split-zone` | 678 |
| `#about-split-note` | 679 |
| `#about-updated` | 691 |
| `#botleft` | 695 |
| `#compass` | 696 |
| `#rot-ccw` | 697 |
| `#tonorth` | 704 |
| `#needle` | 706 |
| `#rot-cw` | 711 |
| `#viewbtns` | 719 |
| `#recenter` | 721 |
| `#center2d` | 722 |
| `#legend` | 724 |
| `#legend-label` | 725 |
| `#legend-min` | 727 |
| `#legend-max` | 727 |
| `#legend-cats` | 729 |
| `#revmix` | 5904 |
| `#svccost` | 6010 |
