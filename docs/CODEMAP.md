# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,299-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (348 indexed)

Grouped by the file's own `// --- section ---` banners, in file order.

### tunables

| symbol | lines | what it does |
|---|---|---|
| `THEMED` | 775–777 | Colours that depend on the backdrop, one value per theme (docs/UI.md → |
| `themed` | 778–782 | Throws on a missing or mis-sized light value: deck draws `undefined` |
| `tc` | 783–788 |  |
| `CENTER` | 789–793 |  |
| `HOME` | 794–794 | The default framing — single source for the map constructor and the two |
| `HOME_2D` | 795–808 |  |
| `WINDOWS` | 809–834 | Every user-facing year range on the page derives from this block — lens |
| `CELLS` | 835–844 | Grid cell edges, in metres — the same pinning problem as WINDOWS, so the |
| `glassCellLabel` | 845–849 | Prose that describes the grid ON SCREEN, as opposed to naming a button. |
| `TOKENS` | 850–925 | Static tooltips carry {{key}} placeholders so the markup stays readable |
| `money0` | 926–928 | Per-metric display config. The clamp (colour saturation) sits at the same |
| `fmtMoney` | 929–930 |  |
| `METRICS` | 931–1052 |  |

### services lens views (SPEC_services.md display architecture)

| symbol | lines | what it does |
|---|---|---|
| `RATIO_DENOMS` | 1053–1086 | Ratio view: revenue_per_acre / <service per acre> — the acres cancel, |
| `ratioDenom` | 1087–1087 |  |
| `ratioOf` | 1088–1088 |  |
| `ratioKept` | 1089–1110 |  |

### uses view (use-mix, 2026-07-03)

| symbol | lines | what it does |
|---|---|---|
| `USE_CATEGORIES` | 1111–1123 | uses view (use-mix, 2026-07-03) |
| `USE_BY_KEY` | 1124–1151 |  |
| `dominantUse` | 1152–1193 | Largest composition share wins (ties: first in USE_CATEGORIES order). |

### services view (SPEC_services.md UI generalization, 2026-07-05)

| symbol | lines | what it does |
|---|---|---|
| `SERVICES` | 1194–1344 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `VIEWS` | 1345–1448 | Per-view chrome. money's title/blurb stay metric-driven (METRICS). |

### the Lab: a container for unfinished lenses

| symbol | lines | what it does |
|---|---|---|
| `LAB_EXPERIMENTS` | 1449–1453 | the Lab: a container for unfinished lenses |
| `inLab` | 1454–1455 |  |
| `DEVIATION_TITLES` | 1456–1460 |  |
| `deviationTitle` | 1461–1466 |  |
| `deviationKind` | 1467–1467 | "Peers", not "the Citywide Average", on the two split cuts: they are |
| `deviationPeers` | 1468–1475 |  |
| `changeBlurb` | 1476–1493 | Change-lens blurb (COPY_DECISIONS BC1, B8 shape). It follows the window |
| `glassLead` | 1494–1506 | Grid blurb (COPY_DECISIONS BG1, B8 shape). Names the metric (B6) and the |
| `glassInstBlurb` | 1507–1523 | The azure cells need a sentence for the same reason the Lab's outlined |
| `ratioInstBlurb` | 1524–1532 | Ratio's azure needs the same sentence as Glass's, for the same reason |
| `ratioBlurb` | 1533–1541 | Ratio blurb (COPY_DECISIONS BR1, B8 shape): the denominator's P1, a |
| `amenityWhichPhrase` | 1542–1545 | Phrase it as what KEEPS the highlight. The negative form does not |
| `glassBlurb` | 1546–1552 |  |
| `infillAmenityBlurb` | 1553–1568 | Infill's amenity overlay carries no colour of its own to defend — the |
| `heightBlurb` | 1569–1582 | Uses blurb: the base zoning caveat, plus the height sentence while the |
| `usesBlurb` | 1583–1594 |  |
| `devTitle` | 1595–1600 | Development blurb, in the COPY_DECISIONS B8 shape (BD1): what the lens |
| `devBlurb` | 1601–1662 |  |
| `setBlurb` | 1663–1677 | Blurb markup (COPY_DECISIONS B8): a blank line starts a new paragraph and |
| `currentBlurb` | 1678–1694 | The active view's blurb. Read by applyView and by the camera's 2D/3D flip |
| `withColourClause` | 1695–1712 | The money/glass blurbs describe the colour transform in prose ("colour is |
| `GRID_URLS` | 1713–1719 | Glass view's spike layer: pipeline-binned 100 m cells (export_value_grid |
| `gridDetailButton` | 1720–1733 | The Detail button that selects a resolution, for the busy state in |
| `gridBytes` | 1734–1734 | Transfer size of a lazy grid, read from the network rather than written |
| `gridSize` | 1735–1749 |  |
| `fmtMB` | 1750–1760 |  |
| `showGridBusy` | 1761–1783 | The in-button sweep says WHICH control is busy; this says THAT the app is |
| `hideGridBusy` | 1784–1800 |  |
| `loadGridData` | 1801–1869 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `ensureGridData` | 1870–1923 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `warmGrid` | 1924–1948 | Speculative warm of a resolution the reader has not committed to. Silent |
| `state` | 1949–1983 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 1984–1984 |  |
| `gridFetches` | 1985–2011 |  |
| `RAMPS` | 2012–2064 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2065–2099 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2100–2113 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2114–2126 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2127–2127 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2128–2134 |  |
| `AMENITY_BANDS` | 2135–2140 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2141–2141 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2142–2146 |  |
| `lrtFuture` | 2147–2148 | The LRT bands read the open-stations column unless this view's |
| `amenityCol` | 2149–2152 |  |
| `amenityOfferable` | 2153–2155 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2156–2158 |  |
| `amenityActive` | 2159–2162 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2163–2170 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2171–2176 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2177–2195 |  |
| `gridScale` | 2196–2216 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2217–2223 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2224–2235 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2236–2238 |  |
| `quantile` | 2239–2253 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2254–2288 |  |
| `moneyBlurb` | 2289–2300 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2301–2313 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2314–2367 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2368–2368 |  |
| `gridName` | 2369–2382 |  |
| `paintBackdrop` | 2383–2420 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2421–2421 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2422–2446 |  |
| `failLoading` | 2447–2460 |  |
| `hideLoading` | 2461–2516 |  |
| `topRings` | 2517–2533 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2534–2559 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2560–2560 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2561–2573 |  |
| `svcT` | 2574–2582 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2583–2596 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2597–2597 |  |
| `fmtFire` | 2598–2599 |  |
| `fmtTransit` | 2600–2601 |  |
| `fmtBike` | 2602–2614 |  |
| `fmtRoadM` | 2615–2628 |  |
| `fmtResShare` | 2629–2631 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2632–2637 |  |
| `fmtRoadsCost` | 2638–2642 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2643–2644 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2645–2646 |  |
| `fmtBikeCost` | 2647–2658 |  |
| `servicePlaneLayer` | 2659–2691 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2692–2701 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2702–2707 |  |
| `DEV_IND_TOTAL` | 2708–2710 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2711–2716 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2717–2721 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2722–2727 |  |
| `devGridOfferable` | 2728–2729 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2730–2730 |  |
| `devCol` | 2731–2731 |  |
| `_devScale` | 2732–2732 |  |
| `devScale` | 2733–2739 |  |
| `devT` | 2740–2743 |  |
| `developmentPlaneLayer` | 2744–2760 |  |
| `fmtDev` | 2761–2776 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2777–2782 |  |
| `DEV_GRID_IND_N` | 2783–2783 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2784–2786 |  |
| `devGridScale` | 2787–2813 |  |
| `devGridLayer` | 2814–2862 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2863–2864 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2865–2872 |  |
| `_infillStats` | 2873–2873 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2874–2891 |  |
| `_infillRaw` | 2892–2894 |  |
| `infillScore` | 2895–2910 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 2911–2912 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 2913–2933 |  |
| `infillColorAt` | 2934–2938 |  |
| `infillPlaneLayer` | 2939–2960 |  |
| `fmtFar` | 2961–2971 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 2972–2992 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 2993–2994 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 2995–2995 |  |
| `heightClass` | 2996–2999 |  |
| `HEIGHT_CLASS_LABELS` | 3000–3010 |  |
| `heightKnown` | 3011–3014 |  |
| `heightColor` | 3015–3021 |  |
| `heightCells` | 3022–3027 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3028–3084 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3085–3092 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3093–3107 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3108–3128 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3129–3129 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3130–3144 |  |
| `chgT` | 3145–3154 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3155–3185 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3186–3274 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3275–3282 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3283–3283 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3284–3291 |  |
| `deviationRate` | 3292–3344 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3345–3349 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3350–3352 |  |
| `exemptCutWord` | 3353–3384 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3385–3391 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3392–3403 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3404–3407 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3408–3412 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3413–3423 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3424–3439 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3440–3471 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3472–3549 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3550–3554 |  |
| `bandHover` | 3555–3563 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3564–3667 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3668–3672 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3673–3674 |  |
| `glassInstCells` | 3675–3682 |  |
| `glassInstCount` | 3683–3684 |  |
| `glassInstBandLayers` | 3685–3725 |  |
| `ratioInstBandLayers` | 3726–3753 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3754–3766 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3767–3768 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3769–3770 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3771–3771 |  |
| `deviationStats` | 3772–3816 |  |
| `deviationOf` | 3817–3818 |  |
| `deviationT` | 3819–3829 |  |
| `fmtDeviation` | 3830–3851 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 3852–3895 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 3896–3982 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 3983–4007 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4008–4028 |  |
| `ensureFireStations` | 4029–4045 |  |
| `transitStationsLayer` | 4046–4063 |  |
| `ensureTransitStations` | 4064–4080 |  |
| `lrtLinesLayer` | 4081–4097 |  |
| `ensureLrtLines` | 4098–4115 |  |
| `bikeLinesLayer` | 4116–4132 |  |
| `ensureBikeLines` | 4133–4219 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4220–4247 |  |
| `referenceUnderLayers` | 4248–4282 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4283–4299 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4300–4319 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4320–4334 |  |
| `servicesBlurb` | 4335–4346 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4347–4383 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4384–4394 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4395–4446 |  |
| `REF_TIERS` | 4447–4468 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4469–4480 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4481–4505 |  |
| `labelPool` | 4506–4513 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4514–4567 |  |
| `CHROME_IDS` | 4568–4572 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4573–4591 |  |
| `visibleLabels` | 4592–4661 |  |
| `labelLayer` | 4662–4717 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4718–4758 |  |
| `_ratioScales` | 4759–4759 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 4760–4775 |  |
| `ratioT` | 4776–4798 |  |
| `zMatrix` | 4799–4803 |  |
| `buildLayers` | 4804–4828 |  |
| `flattenDuringEase` | 4829–4853 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 4854–5186 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5187–5216 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5217–5226 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5227–5229 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5230–5261 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5262–5268 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5269–5276 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5277–5281 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5282–5292 |  |
| `revenueLens` | 5293–5294 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5295–5327 |  |
| `SVC_COST_BASES` | 5328–5345 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5346–5354 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5355–5364 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5365–5367 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5368–5374 |  |
| `svcRank` | 5375–5379 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5380–5386 |  |
| `svcDriverReading` | 5387–5407 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5408–5408 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5409–5412 |  |
| `servicePanelFor` | 5413–5417 |  |
| `ratioPanelFor` | 5418–5443 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5444–5448 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5449–5466 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5467–5498 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5499–5504 |  |
| `sparklineSvg` | 5505–5520 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5521–5580 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5581–5586 | Development history: new supply per year |
| `devHistKey` | 5587–5596 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5597–5601 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5602–5602 |  |
| `devHistVerb` | 5603–5608 |  |
| `devHistoryFor` | 5609–5647 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5648–5667 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5668–5687 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5688–5723 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 5724–5726 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 5727–5790 |  |
| `syncTemporalPos` | 5791–5845 |  |
| `syncControlsTop` | 5846–5863 |  |
| `openTemporal` | 5864–5901 |  |
| `renderRevenueMix` | 5902–5976 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 5977–6061 |  |
| `renderServiceCost` | 6062–6119 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6120–6123 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6124–6174 |  |
| `syncPinnedPanel` | 6175–6208 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6209–6224 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6225–6242 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6243–6290 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6291–6296 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6297–6344 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6345–6361 |  |
| `temporalClick` | 6362–6416 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6417–6424 | neighbourhood search |
| `searchMatches` | 6425–6439 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6440–6468 |  |
| `openSearch` | 6469–6481 |  |
| `closeSearch` | 6482–6500 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6501–6513 |  |
| `closeGuide` | 6514–6521 |  |
| `maybeAutoGuide` | 6522–6538 |  |
| `flyToHood` | 6539–6558 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6559–6577 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6578–6646 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6647–7029 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7030–7052 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `tooltipFor` | 7053–7144 |  |
| `REV_CUTS` | 7145–7145 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7146–7164 |  |
| `syncMetricButtons` | 7165–7188 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7189–7195 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7196–7209 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7210–7242 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7243–7247 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7248–7297 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7298–7340 |  |
| `toggleBudgetPanel` | 7341–7366 |  |
| `syncMillRates` | 7367–7400 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7401–7421 |  |
| `applyColorAdjust` | 7422–7442 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7443–7455 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7456–7470 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7471–7488 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7489–7505 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7506–7527 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7528–7544 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7545–7792 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 7793–7809 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 7810–7832 |  |
| `syncThemeChrome` | 7833–7843 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 7844–7859 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 7860–7868 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 7869–7879 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 7880–7891 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 7892–7911 | Toggle one amenity band. Infill only — the rows are hidden elsewhere and |
| `syncAmenityControls` | 7912–7934 | Show the amenity section in Infill only (2026-08-26 — Glass reads the |
| `heightOfferable` | 7935–7935 | Uses' Land use / Permitted height toggle (T-123 step 3), the #devmode |
| `syncUsesMode` | 7936–7950 |  |
| `applyUsesMode` | 7951–7962 |  |
| `syncDevControls` | 7963–8010 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8011–8016 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8017–8038 |  |
| `applyMoneyDetail` | 8039–8063 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8064–8075 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8076–8083 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8084–8102 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8103–8113 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8114–8121 | Development's Housing/Infill lens toggle (full build only). Infill is a |
| `syncLabControls` | 8122–8138 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8139–8152 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8153–8163 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8164–8410 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8411–8420 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8421–8434 |  |
| `applySvcDriver` | 8435–8467 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8468–8470 |  |
| `urlHash` | 8471–8517 |  |
| `shareLink` | 8518–8526 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8527–8538 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8539–8545 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8546–8626 |  |
| `restoreFromHash` | 8627–8645 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 8646–9299 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1167 edges)

⚠️ **A regex reference count, not a call graph** — a name in a comment or string counts, and a nested symbol is attributed to its enclosing range. Use it for *what is central* and *would this seam hold*, never as ground truth for a final module boundary.

**Most depended-on** — moving one of these touches everything below it.

| symbol | referenced by | section |
|---|---|---|
| `state` | 134 | the Lab: a container for unfinished lenses |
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
| the Lab: a container for unfinished lenses | 137 | 64% |
| tunables | 16 | 56% |
| Infill lens (SPEC_development.md Lens B) | 27 | 52% |
| uses view (use-mix, 2026-07-03) | 4 | 50% |
| change lens: how each hood's share of the assessment base moved | 16 | 44% |
| permitted height (T-123 step 3; DECISIONS 2026-12-01) | 12 | 42% |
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
| shareable URL: the hash names the view on screen | 30 | 17% |
| how-to-read guide | 122 | 9% |
| the citywide budget panel (EXPERIMENTAL, full build only) | 13 | 8% |
| services view (SPEC_services.md UI generalization, 2026-07-05) | 19 | 0% |
| the institutional uncertainty band | 3 | 0% |
| temporal lens (SPEC_temporal.md phase 3) | 4 | 0% |
| boot | 74 | 0% |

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
| `#amenity-hd` | 325 |
| `#amenity` | 326 |
| `#amenity-lrt-row` | 327 |
| `#amenity-lrt-on` | 328 |
| `#amenity-lrt800-row` | 330 |
| `#amenity-lrt800-on` | 331 |
| `#amenity-future-row` | 333 |
| `#amenity-future-on` | 334 |
| `#amenity-school-row` | 336 |
| `#amenity-school-on` | 337 |
| `#usesmode-hd` | 340 |
| `#usesmode` | 341 |
| `#uses-prisms-hd` | 345 |
| `#uses-prisms` | 346 |
| `#uses-prisms-on` | 348 |
| `#devmode-hd` | 351 |
| `#devmode` | 352 |
| `#devmetric-hd` | 356 |
| `#devmetric` | 357 |
| `#devwindow-hd` | 362 |
| `#devwindow` | 363 |
| `#devdetail-hd` | 368 |
| `#devdetail` | 369 |
| `#prism-hd` | 373 |
| `#prism-row` | 374 |
| `#prism-opacity` | 376 |
| `#prism-opacity-val` | 377 |
| `#services-hd` | 379 |
| `#services` | 380 |
| `#denom-hd` | 479 |
| `#denom` | 480 |
| `#ratio-denom-hd` | 484 |
| `#ratio-denom` | 485 |
| `#hoodmode` | 495 |
| `#hoodmode-btn` | 496 |
| `#coloradj` | 508 |
| `#coloradj-btn` | 509 |
| `#budget-pod` | 516 |
| `#budget-btn` | 517 |
| `#share` | 524 |
| `#share-btn` | 525 |
| `#a11y` | 528 |
| `#a11y-btn` | 529 |
| `#a11y-menu` | 530 |
| `#theme` | 532 |
| `#palette` | 537 |
| `#labels-on` | 544 |
| `#reference-on` | 552 |
| `#about` | 557 |
| `#about-btn` | 558 |
| `#about-menu` | 559 |
| `#about-src-roads` | 571 |
| `#about-src-services` | 572 |
| `#about-vintage` | 605 |
| `#about-build` | 609 |
| `#about-lot-acres` | 624 |
| `#about-modelled-roads` | 635 |
| `#about-modelled` | 657 |
| `#about-budget` | 667 |
| `#about-budget-lead` | 669 |
| `#about-budget-rows` | 670 |
| `#about-budget-note` | 671 |
| `#about-split` | 676 |
| `#about-split-lead` | 678 |
| `#about-split-class` | 679 |
| `#about-split-zone` | 681 |
| `#about-split-note` | 682 |
| `#about-updated` | 694 |
| `#botleft` | 698 |
| `#compass` | 699 |
| `#rot-ccw` | 700 |
| `#tonorth` | 707 |
| `#needle` | 709 |
| `#rot-cw` | 714 |
| `#viewbtns` | 722 |
| `#recenter` | 724 |
| `#center2d` | 725 |
| `#legend` | 727 |
| `#legend-label` | 728 |
| `#legend-min` | 730 |
| `#legend-max` | 730 |
| `#legend-cats` | 732 |
| `#revmix` | 5921 |
| `#svccost` | 6027 |
