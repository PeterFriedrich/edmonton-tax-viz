# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,260-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (345 indexed)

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
| `state` | 1939–1971 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 1972–1972 |  |
| `gridFetches` | 1973–1999 |  |
| `RAMPS` | 2000–2052 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2053–2087 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2088–2101 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2102–2114 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2115–2115 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2116–2122 |  |
| `AMENITY_BANDS` | 2123–2128 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2129–2129 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `AMENITY_COL` | 2130–2132 |  |
| `amenityOfferable` | 2133–2135 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2136–2138 |  |
| `amenityActive` | 2139–2142 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2143–2150 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2151–2156 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2157–2175 |  |
| `gridScale` | 2176–2196 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2197–2203 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2204–2215 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2216–2218 |  |
| `quantile` | 2219–2233 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2234–2268 |  |
| `moneyBlurb` | 2269–2280 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2281–2293 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2294–2347 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2348–2348 |  |
| `gridName` | 2349–2362 |  |
| `paintBackdrop` | 2363–2400 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2401–2401 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2402–2426 |  |
| `failLoading` | 2427–2440 |  |
| `hideLoading` | 2441–2496 |  |
| `topRings` | 2497–2513 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2514–2539 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2540–2540 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2541–2553 |  |
| `svcT` | 2554–2562 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2563–2576 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2577–2577 |  |
| `fmtFire` | 2578–2579 |  |
| `fmtTransit` | 2580–2581 |  |
| `fmtBike` | 2582–2594 |  |
| `fmtRoadM` | 2595–2608 |  |
| `fmtResShare` | 2609–2611 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2612–2617 |  |
| `fmtRoadsCost` | 2618–2622 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2623–2624 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2625–2626 |  |
| `fmtBikeCost` | 2627–2638 |  |
| `servicePlaneLayer` | 2639–2671 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2672–2681 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2682–2687 |  |
| `DEV_IND_TOTAL` | 2688–2690 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2691–2696 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2697–2701 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2702–2707 |  |
| `devGridOfferable` | 2708–2709 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2710–2710 |  |
| `devCol` | 2711–2711 |  |
| `_devScale` | 2712–2712 |  |
| `devScale` | 2713–2719 |  |
| `devT` | 2720–2723 |  |
| `developmentPlaneLayer` | 2724–2740 |  |
| `fmtDev` | 2741–2756 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2757–2762 |  |
| `DEV_GRID_IND_N` | 2763–2763 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2764–2766 |  |
| `devGridScale` | 2767–2793 |  |
| `devGridLayer` | 2794–2842 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2843–2844 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2845–2852 |  |
| `_infillStats` | 2853–2853 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2854–2871 |  |
| `_infillRaw` | 2872–2874 |  |
| `infillScore` | 2875–2890 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 2891–2892 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 2893–2913 |  |
| `infillColorAt` | 2914–2918 |  |
| `infillPlaneLayer` | 2919–2940 |  |
| `fmtFar` | 2941–2951 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 2952–2970 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 2971–2971 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightClass` | 2972–2975 |  |
| `HEIGHT_CLASS_LABELS` | 2976–2986 |  |
| `heightKnown` | 2987–2990 |  |
| `heightColor` | 2991–2997 |  |
| `heightCells` | 2998–3003 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3004–3060 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3061–3068 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3069–3083 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3084–3104 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3105–3105 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3106–3120 |  |
| `chgT` | 3121–3130 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3131–3161 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3162–3250 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3251–3258 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3259–3259 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3260–3267 |  |
| `deviationRate` | 3268–3320 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3321–3325 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3326–3328 |  |
| `exemptCutWord` | 3329–3360 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3361–3367 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3368–3379 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3380–3383 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3384–3388 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3389–3399 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3400–3415 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3416–3447 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3448–3525 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3526–3530 |  |
| `bandHover` | 3531–3539 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3540–3643 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3644–3648 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3649–3650 |  |
| `glassInstCells` | 3651–3658 |  |
| `glassInstCount` | 3659–3660 |  |
| `glassInstBandLayers` | 3661–3701 |  |
| `ratioInstBandLayers` | 3702–3729 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3730–3742 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3743–3744 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3745–3746 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3747–3747 |  |
| `deviationStats` | 3748–3792 |  |
| `deviationOf` | 3793–3794 |  |
| `deviationT` | 3795–3805 |  |
| `fmtDeviation` | 3806–3827 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 3828–3871 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 3872–3958 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 3959–3983 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 3984–4004 |  |
| `ensureFireStations` | 4005–4021 |  |
| `transitStationsLayer` | 4022–4039 |  |
| `ensureTransitStations` | 4040–4056 |  |
| `lrtLinesLayer` | 4057–4073 |  |
| `ensureLrtLines` | 4074–4091 |  |
| `bikeLinesLayer` | 4092–4108 |  |
| `ensureBikeLines` | 4109–4195 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4196–4223 |  |
| `referenceUnderLayers` | 4224–4258 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4259–4275 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4276–4295 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4296–4310 |  |
| `servicesBlurb` | 4311–4322 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4323–4359 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4360–4370 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4371–4422 |  |
| `REF_TIERS` | 4423–4444 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4445–4456 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4457–4481 |  |
| `labelPool` | 4482–4489 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4490–4543 |  |
| `CHROME_IDS` | 4544–4548 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4549–4567 |  |
| `visibleLabels` | 4568–4637 |  |
| `labelLayer` | 4638–4693 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4694–4734 |  |
| `_ratioScales` | 4735–4735 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 4736–4751 |  |
| `ratioT` | 4752–4774 |  |
| `zMatrix` | 4775–4779 |  |
| `buildLayers` | 4780–4804 |  |
| `flattenDuringEase` | 4805–4829 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 4830–5162 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5163–5192 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5193–5202 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5203–5205 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5206–5237 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5238–5244 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5245–5252 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5253–5257 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5258–5268 |  |
| `revenueLens` | 5269–5270 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5271–5303 |  |
| `SVC_COST_BASES` | 5304–5321 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5322–5330 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5331–5340 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5341–5343 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5344–5350 |  |
| `svcRank` | 5351–5355 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5356–5362 |  |
| `svcDriverReading` | 5363–5383 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5384–5384 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5385–5388 |  |
| `servicePanelFor` | 5389–5393 |  |
| `ratioPanelFor` | 5394–5419 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5420–5424 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5425–5442 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5443–5474 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5475–5480 |  |
| `sparklineSvg` | 5481–5496 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5497–5556 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5557–5562 | Development history: new supply per year |
| `devHistKey` | 5563–5572 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5573–5577 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5578–5578 |  |
| `devHistVerb` | 5579–5584 |  |
| `devHistoryFor` | 5585–5623 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5624–5643 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5644–5663 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5664–5699 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 5700–5702 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 5703–5766 |  |
| `syncTemporalPos` | 5767–5821 |  |
| `syncControlsTop` | 5822–5839 |  |
| `openTemporal` | 5840–5877 |  |
| `renderRevenueMix` | 5878–5952 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 5953–6037 |  |
| `renderServiceCost` | 6038–6095 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6096–6099 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6100–6150 |  |
| `syncPinnedPanel` | 6151–6184 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6185–6200 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6201–6218 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6219–6266 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6267–6272 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6273–6320 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6321–6337 |  |
| `temporalClick` | 6338–6392 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6393–6400 | neighbourhood search |
| `searchMatches` | 6401–6415 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6416–6444 |  |
| `openSearch` | 6445–6457 |  |
| `closeSearch` | 6458–6476 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6477–6489 |  |
| `closeGuide` | 6490–6497 |  |
| `maybeAutoGuide` | 6498–6514 |  |
| `flyToHood` | 6515–6534 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6535–6553 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6554–6622 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6623–7005 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7006–7027 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `tooltipFor` | 7028–7119 |  |
| `REV_CUTS` | 7120–7120 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7121–7139 |  |
| `syncMetricButtons` | 7140–7163 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7164–7170 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7171–7184 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7185–7217 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7218–7222 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7223–7272 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7273–7315 |  |
| `toggleBudgetPanel` | 7316–7341 |  |
| `syncMillRates` | 7342–7375 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7376–7396 |  |
| `applyColorAdjust` | 7397–7417 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7418–7430 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7431–7445 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7446–7463 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7464–7480 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7481–7502 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7503–7519 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7520–7767 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 7768–7784 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 7785–7807 |  |
| `syncThemeChrome` | 7808–7818 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 7819–7834 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 7835–7843 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 7844–7854 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 7855–7866 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 7867–7884 | Toggle one amenity band. Infill only — the rows are hidden elsewhere and |
| `syncAmenityControls` | 7885–7901 | Show the amenity section in Infill only (2026-08-26 — Glass reads the |
| `heightOfferable` | 7902–7902 | Uses' Land use / Permitted height toggle (T-123 step 3), the #devmode |
| `syncUsesMode` | 7903–7915 |  |
| `applyUsesMode` | 7916–7927 |  |
| `syncDevControls` | 7928–7975 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 7976–7981 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 7982–8003 |  |
| `applyMoneyDetail` | 8004–8028 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8029–8040 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8041–8048 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8049–8067 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8068–8078 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8079–8086 | Development's Housing/Infill lens toggle (full build only). Infill is a |
| `syncLabControls` | 8087–8103 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8104–8117 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8118–8128 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8129–8375 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8376–8385 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8386–8399 |  |
| `applySvcDriver` | 8400–8432 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8433–8435 |  |
| `urlHash` | 8436–8481 |  |
| `shareLink` | 8482–8490 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8491–8502 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8503–8509 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8510–8589 |  |
| `restoreFromHash` | 8590–8608 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 8609–9260 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1157 edges)

⚠️ **A regex reference count, not a call graph** — a name in a comment or string counts, and a nested symbol is attributed to its enclosing range. Use it for *what is central* and *would this seam hold*, never as ground truth for a final module boundary.

**Most depended-on** — moving one of these touches everything below it.

| symbol | referenced by | section |
|---|---|---|
| `state` | 133 | the Lab: a container for unfinished lenses |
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
| `rampColorAt` | 9 | the Lab: a container for unfinished lenses |

**Section self-containment** — share of each section's outgoing edges that stay inside it. Low means a module cut on this banner would mostly import its neighbours.

| section | edges | self-contained |
|---|---|---|
| the Lab: a container for unfinished lenses | 132 | 63% |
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
| control appliers + the view/legend dispatchers | 244 | 21% |
| services lens views (SPEC_services.md display architecture) | 5 | 20% |
| shareable URL: the hash names the view on screen | 28 | 18% |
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
| `#revmix` | 5897 |
| `#svccost` | 6003 |
