# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,287-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (346 indexed)

Grouped by the file's own `// --- section ---` banners, in file order.

### tunables

| symbol | lines | what it does |
|---|---|---|
| `THEMED` | 771–773 | Colours that depend on the backdrop, one value per theme (docs/UI.md → |
| `themed` | 774–778 | Throws on a missing or mis-sized light value: deck draws `undefined` |
| `tc` | 779–784 |  |
| `CENTER` | 785–789 |  |
| `HOME` | 790–790 | The default framing — single source for the map constructor and the two |
| `HOME_2D` | 791–804 |  |
| `WINDOWS` | 805–830 | Every user-facing year range on the page derives from this block — lens |
| `CELLS` | 831–840 | Grid cell edges, in metres — the same pinning problem as WINDOWS, so the |
| `glassCellLabel` | 841–845 | Prose that describes the grid ON SCREEN, as opposed to naming a button. |
| `TOKENS` | 846–921 | Static tooltips carry {{key}} placeholders so the markup stays readable |
| `money0` | 922–924 | Per-metric display config. The clamp (colour saturation) sits at the same |
| `fmtMoney` | 925–926 |  |
| `METRICS` | 927–1048 |  |

### services lens views (SPEC_services.md display architecture)

| symbol | lines | what it does |
|---|---|---|
| `RATIO_DENOMS` | 1049–1082 | Ratio view: revenue_per_acre / <service per acre> — the acres cancel, |
| `ratioDenom` | 1083–1083 |  |
| `ratioOf` | 1084–1084 |  |
| `ratioKept` | 1085–1106 |  |

### uses view (use-mix, 2026-07-03)

| symbol | lines | what it does |
|---|---|---|
| `USE_CATEGORIES` | 1107–1119 | uses view (use-mix, 2026-07-03) |
| `USE_BY_KEY` | 1120–1147 |  |
| `dominantUse` | 1148–1189 | Largest composition share wins (ties: first in USE_CATEGORIES order). |

### services view (SPEC_services.md UI generalization, 2026-07-05)

| symbol | lines | what it does |
|---|---|---|
| `SERVICES` | 1190–1340 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `VIEWS` | 1341–1444 | Per-view chrome. money's title/blurb stay metric-driven (METRICS). |

### the Lab: a container for unfinished lenses

| symbol | lines | what it does |
|---|---|---|
| `LAB_EXPERIMENTS` | 1445–1449 | the Lab: a container for unfinished lenses |
| `inLab` | 1450–1451 |  |
| `DEVIATION_TITLES` | 1452–1456 |  |
| `deviationTitle` | 1457–1462 |  |
| `deviationKind` | 1463–1463 | "Peers", not "the Citywide Average", on the two split cuts: they are |
| `deviationPeers` | 1464–1471 |  |
| `changeBlurb` | 1472–1489 | Change-lens blurb (COPY_DECISIONS BC1, B8 shape). It follows the window |
| `glassLead` | 1490–1502 | Grid blurb (COPY_DECISIONS BG1, B8 shape). Names the metric (B6) and the |
| `glassInstBlurb` | 1503–1519 | The azure cells need a sentence for the same reason the Lab's outlined |
| `ratioInstBlurb` | 1520–1528 | Ratio's azure needs the same sentence as Glass's, for the same reason |
| `ratioBlurb` | 1529–1537 | Ratio blurb (COPY_DECISIONS BR1, B8 shape): the denominator's P1, a |
| `amenityWhichPhrase` | 1538–1541 | Phrase it as what KEEPS the highlight. The negative form does not |
| `glassBlurb` | 1542–1548 |  |
| `infillAmenityBlurb` | 1549–1564 | Infill's amenity overlay carries no colour of its own to defend — the |
| `heightBlurb` | 1565–1578 | Uses blurb: the base zoning caveat, plus the height sentence while the |
| `usesBlurb` | 1579–1590 |  |
| `devTitle` | 1591–1596 | Development blurb, in the COPY_DECISIONS B8 shape (BD1): what the lens |
| `devBlurb` | 1597–1658 |  |
| `setBlurb` | 1659–1673 | Blurb markup (COPY_DECISIONS B8): a blank line starts a new paragraph and |
| `currentBlurb` | 1674–1690 | The active view's blurb. Read by applyView and by the camera's 2D/3D flip |
| `withColourClause` | 1691–1708 | The money/glass blurbs describe the colour transform in prose ("colour is |
| `GRID_URLS` | 1709–1715 | Glass view's spike layer: pipeline-binned 100 m cells (export_value_grid |
| `gridDetailButton` | 1716–1729 | The Detail button that selects a resolution, for the busy state in |
| `gridBytes` | 1730–1730 | Transfer size of a lazy grid, read from the network rather than written |
| `gridSize` | 1731–1745 |  |
| `fmtMB` | 1746–1756 |  |
| `showGridBusy` | 1757–1779 | The in-button sweep says WHICH control is busy; this says THAT the app is |
| `hideGridBusy` | 1780–1796 |  |
| `loadGridData` | 1797–1865 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `ensureGridData` | 1866–1919 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `warmGrid` | 1920–1944 | Speculative warm of a resolution the reader has not committed to. Silent |
| `state` | 1945–1979 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 1980–1980 |  |
| `gridFetches` | 1981–2007 |  |
| `RAMPS` | 2008–2060 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2061–2095 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2096–2109 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2110–2122 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2123–2123 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2124–2130 |  |
| `AMENITY_BANDS` | 2131–2136 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2137–2137 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2138–2142 |  |
| `lrtFuture` | 2143–2144 | The LRT bands read the open-stations column unless this view's |
| `amenityCol` | 2145–2148 |  |
| `amenityOfferable` | 2149–2151 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2152–2154 |  |
| `amenityActive` | 2155–2158 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2159–2166 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2167–2172 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2173–2191 |  |
| `gridScale` | 2192–2212 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2213–2219 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2220–2231 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2232–2234 |  |
| `quantile` | 2235–2249 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2250–2284 |  |
| `moneyBlurb` | 2285–2296 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2297–2309 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2310–2363 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2364–2364 |  |
| `gridName` | 2365–2378 |  |
| `paintBackdrop` | 2379–2416 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2417–2417 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2418–2442 |  |
| `failLoading` | 2443–2456 |  |
| `hideLoading` | 2457–2512 |  |
| `topRings` | 2513–2529 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2530–2555 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2556–2556 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2557–2569 |  |
| `svcT` | 2570–2578 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2579–2592 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2593–2593 |  |
| `fmtFire` | 2594–2595 |  |
| `fmtTransit` | 2596–2597 |  |
| `fmtBike` | 2598–2610 |  |
| `fmtRoadM` | 2611–2624 |  |
| `fmtResShare` | 2625–2627 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2628–2633 |  |
| `fmtRoadsCost` | 2634–2638 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2639–2640 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2641–2642 |  |
| `fmtBikeCost` | 2643–2654 |  |
| `servicePlaneLayer` | 2655–2687 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2688–2697 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2698–2703 |  |
| `DEV_IND_TOTAL` | 2704–2706 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2707–2712 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2713–2717 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2718–2723 |  |
| `devGridOfferable` | 2724–2725 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2726–2726 |  |
| `devCol` | 2727–2727 |  |
| `_devScale` | 2728–2728 |  |
| `devScale` | 2729–2735 |  |
| `devT` | 2736–2739 |  |
| `developmentPlaneLayer` | 2740–2756 |  |
| `fmtDev` | 2757–2772 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2773–2778 |  |
| `DEV_GRID_IND_N` | 2779–2779 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2780–2782 |  |
| `devGridScale` | 2783–2809 |  |
| `devGridLayer` | 2810–2858 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2859–2860 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2861–2868 |  |
| `_infillStats` | 2869–2869 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2870–2887 |  |
| `_infillRaw` | 2888–2890 |  |
| `infillScore` | 2891–2906 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 2907–2908 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 2909–2929 |  |
| `infillColorAt` | 2930–2934 |  |
| `infillPlaneLayer` | 2935–2956 |  |
| `fmtFar` | 2957–2967 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 2968–2988 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 2989–2990 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 2991–2991 |  |
| `heightClass` | 2992–2995 |  |
| `HEIGHT_CLASS_LABELS` | 2996–3006 |  |
| `heightKnown` | 3007–3010 |  |
| `heightColor` | 3011–3017 |  |
| `heightCells` | 3018–3023 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3024–3080 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3081–3088 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3089–3103 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3104–3124 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3125–3125 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3126–3140 |  |
| `chgT` | 3141–3150 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3151–3181 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3182–3270 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3271–3278 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3279–3279 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3280–3287 |  |
| `deviationRate` | 3288–3340 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3341–3345 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3346–3348 |  |
| `exemptCutWord` | 3349–3380 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3381–3387 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3388–3399 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3400–3403 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3404–3408 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3409–3419 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3420–3435 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3436–3467 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3468–3545 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3546–3550 |  |
| `bandHover` | 3551–3559 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3560–3663 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3664–3668 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3669–3670 |  |
| `glassInstCells` | 3671–3678 |  |
| `glassInstCount` | 3679–3680 |  |
| `glassInstBandLayers` | 3681–3721 |  |
| `ratioInstBandLayers` | 3722–3749 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3750–3762 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3763–3764 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3765–3766 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3767–3767 |  |
| `deviationStats` | 3768–3812 |  |
| `deviationOf` | 3813–3814 |  |
| `deviationT` | 3815–3825 |  |
| `fmtDeviation` | 3826–3847 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 3848–3891 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 3892–3978 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 3979–4003 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4004–4024 |  |
| `ensureFireStations` | 4025–4041 |  |
| `transitStationsLayer` | 4042–4059 |  |
| `ensureTransitStations` | 4060–4076 |  |
| `lrtLinesLayer` | 4077–4093 |  |
| `ensureLrtLines` | 4094–4111 |  |
| `bikeLinesLayer` | 4112–4128 |  |
| `ensureBikeLines` | 4129–4215 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4216–4243 |  |
| `referenceUnderLayers` | 4244–4278 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4279–4295 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4296–4315 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4316–4330 |  |
| `servicesBlurb` | 4331–4342 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4343–4379 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4380–4390 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4391–4442 |  |
| `REF_TIERS` | 4443–4464 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4465–4476 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4477–4501 |  |
| `labelPool` | 4502–4509 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4510–4563 |  |
| `CHROME_IDS` | 4564–4568 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4569–4587 |  |
| `visibleLabels` | 4588–4657 |  |
| `labelLayer` | 4658–4713 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4714–4754 |  |
| `_ratioScales` | 4755–4755 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 4756–4771 |  |
| `ratioT` | 4772–4794 |  |
| `zMatrix` | 4795–4799 |  |
| `buildLayers` | 4800–4824 |  |
| `flattenDuringEase` | 4825–4849 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 4850–5182 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5183–5212 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5213–5222 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5223–5225 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5226–5257 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5258–5264 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5265–5272 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5273–5277 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5278–5288 |  |
| `revenueLens` | 5289–5290 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5291–5323 |  |
| `SVC_COST_BASES` | 5324–5341 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5342–5350 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5351–5360 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5361–5363 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5364–5370 |  |
| `svcRank` | 5371–5375 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5376–5382 |  |
| `svcDriverReading` | 5383–5403 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5404–5404 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5405–5408 |  |
| `servicePanelFor` | 5409–5413 |  |
| `ratioPanelFor` | 5414–5439 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5440–5444 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5445–5462 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5463–5494 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5495–5500 |  |
| `sparklineSvg` | 5501–5516 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5517–5576 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5577–5582 | Development history: new supply per year |
| `devHistKey` | 5583–5592 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5593–5597 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5598–5598 |  |
| `devHistVerb` | 5599–5604 |  |
| `devHistoryFor` | 5605–5643 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5644–5663 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5664–5683 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5684–5719 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 5720–5722 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 5723–5786 |  |
| `syncTemporalPos` | 5787–5841 |  |
| `syncControlsTop` | 5842–5859 |  |
| `openTemporal` | 5860–5897 |  |
| `renderRevenueMix` | 5898–5972 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 5973–6057 |  |
| `renderServiceCost` | 6058–6115 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6116–6119 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6120–6170 |  |
| `syncPinnedPanel` | 6171–6204 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6205–6220 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6221–6238 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6239–6286 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6287–6292 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6293–6340 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6341–6357 |  |
| `temporalClick` | 6358–6412 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6413–6420 | neighbourhood search |
| `searchMatches` | 6421–6435 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6436–6464 |  |
| `openSearch` | 6465–6477 |  |
| `closeSearch` | 6478–6496 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6497–6509 |  |
| `closeGuide` | 6510–6517 |  |
| `maybeAutoGuide` | 6518–6534 |  |
| `flyToHood` | 6535–6554 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6555–6573 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6574–6642 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6643–7025 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7026–7048 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `tooltipFor` | 7049–7140 |  |
| `REV_CUTS` | 7141–7141 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7142–7160 |  |
| `syncMetricButtons` | 7161–7184 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7185–7191 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7192–7205 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7206–7238 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7239–7243 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7244–7293 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7294–7336 |  |
| `toggleBudgetPanel` | 7337–7362 |  |
| `syncMillRates` | 7363–7396 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7397–7417 |  |
| `applyColorAdjust` | 7418–7438 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7439–7451 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7452–7466 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7467–7484 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7485–7501 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7502–7523 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7524–7540 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7541–7788 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 7789–7805 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 7806–7828 |  |
| `syncThemeChrome` | 7829–7839 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 7840–7855 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 7856–7864 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 7865–7875 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 7876–7889 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 7890–7909 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 7910–7931 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 7932–7940 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 7941–8000 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8001–8006 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8007–8028 |  |
| `applyMoneyDetail` | 8029–8053 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8054–8065 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8066–8073 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8074–8092 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8093–8103 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8104–8111 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8112–8128 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8129–8142 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8143–8153 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8154–8398 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8399–8408 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8409–8422 |  |
| `applySvcDriver` | 8423–8455 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8456–8458 |  |
| `urlHash` | 8459–8505 |  |
| `shareLink` | 8506–8514 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8515–8526 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8527–8533 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8534–8616 |  |
| `restoreFromHash` | 8617–8635 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 8636–9287 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1166 edges)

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
| control appliers + the view/legend dispatchers | 244 | 20% |
| services lens views (SPEC_services.md display architecture) | 5 | 20% |
| shareable URL: the hash names the view on screen | 30 | 17% |
| how-to-read guide | 122 | 9% |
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
| `#uses-prisms-hd` | 340 |
| `#uses-prisms` | 341 |
| `#uses-prisms-on` | 343 |
| `#devmode-hd` | 346 |
| `#devmode` | 347 |
| `#devmetric-hd` | 352 |
| `#devmetric` | 353 |
| `#devwindow-hd` | 358 |
| `#devwindow` | 359 |
| `#devdetail-hd` | 364 |
| `#devdetail` | 365 |
| `#prism-hd` | 369 |
| `#prism-row` | 370 |
| `#prism-opacity` | 372 |
| `#prism-opacity-val` | 373 |
| `#services-hd` | 375 |
| `#services` | 376 |
| `#denom-hd` | 475 |
| `#denom` | 476 |
| `#ratio-denom-hd` | 480 |
| `#ratio-denom` | 481 |
| `#hoodmode` | 491 |
| `#hoodmode-btn` | 492 |
| `#coloradj` | 504 |
| `#coloradj-btn` | 505 |
| `#budget-pod` | 512 |
| `#budget-btn` | 513 |
| `#share` | 520 |
| `#share-btn` | 521 |
| `#a11y` | 524 |
| `#a11y-btn` | 525 |
| `#a11y-menu` | 526 |
| `#theme` | 528 |
| `#palette` | 533 |
| `#labels-on` | 540 |
| `#reference-on` | 548 |
| `#about` | 553 |
| `#about-btn` | 554 |
| `#about-menu` | 555 |
| `#about-src-roads` | 567 |
| `#about-src-services` | 568 |
| `#about-vintage` | 601 |
| `#about-build` | 605 |
| `#about-lot-acres` | 620 |
| `#about-modelled-roads` | 631 |
| `#about-modelled` | 653 |
| `#about-budget` | 663 |
| `#about-budget-lead` | 665 |
| `#about-budget-rows` | 666 |
| `#about-budget-note` | 667 |
| `#about-split` | 672 |
| `#about-split-lead` | 674 |
| `#about-split-class` | 675 |
| `#about-split-zone` | 677 |
| `#about-split-note` | 678 |
| `#about-updated` | 690 |
| `#botleft` | 694 |
| `#compass` | 695 |
| `#rot-ccw` | 696 |
| `#tonorth` | 703 |
| `#needle` | 705 |
| `#rot-cw` | 710 |
| `#viewbtns` | 718 |
| `#recenter` | 720 |
| `#center2d` | 721 |
| `#legend` | 723 |
| `#legend-label` | 724 |
| `#legend-min` | 726 |
| `#legend-max` | 726 |
| `#legend-cats` | 728 |
| `#revmix` | 5917 |
| `#svccost` | 6023 |
