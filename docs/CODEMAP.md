# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,528-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (369 indexed)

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
| `state` | 1983–2024 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 2025–2025 |  |
| `gridFetches` | 2026–2054 |  |
| `RAMPS` | 2055–2107 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2108–2142 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2143–2156 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2157–2169 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2170–2170 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2171–2177 |  |
| `AMENITY_BANDS` | 2178–2183 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2184–2184 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2185–2189 |  |
| `lrtFuture` | 2190–2191 | The LRT bands read the open-stations column unless this view's |
| `amenityCol` | 2192–2195 |  |
| `amenityOfferable` | 2196–2198 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2199–2201 |  |
| `amenityActive` | 2202–2205 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2206–2213 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2214–2219 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2220–2238 |  |
| `gridScale` | 2239–2259 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2260–2266 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2267–2278 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2279–2281 |  |
| `quantile` | 2282–2296 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2297–2331 |  |
| `moneyBlurb` | 2332–2343 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2344–2356 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2357–2410 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2411–2411 |  |
| `gridName` | 2412–2425 |  |
| `paintBackdrop` | 2426–2463 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2464–2464 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2465–2489 |  |
| `failLoading` | 2490–2503 |  |
| `hideLoading` | 2504–2559 |  |
| `topRings` | 2560–2576 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2577–2602 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2603–2603 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2604–2616 |  |
| `svcT` | 2617–2625 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2626–2639 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2640–2640 |  |
| `fmtFire` | 2641–2642 |  |
| `fmtTransit` | 2643–2644 |  |
| `fmtBike` | 2645–2657 |  |
| `fmtRoadM` | 2658–2671 |  |
| `fmtResShare` | 2672–2674 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2675–2680 |  |
| `fmtRoadsCost` | 2681–2685 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2686–2687 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2688–2689 |  |
| `fmtBikeCost` | 2690–2701 |  |
| `servicePlaneLayer` | 2702–2734 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2735–2744 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2745–2750 |  |
| `DEV_IND_TOTAL` | 2751–2753 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2754–2759 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2760–2764 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2765–2770 |  |
| `devGridOfferable` | 2771–2772 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2773–2773 |  |
| `devCol` | 2774–2774 |  |
| `_devScale` | 2775–2775 |  |
| `devScale` | 2776–2782 |  |
| `devT` | 2783–2786 |  |
| `developmentPlaneLayer` | 2787–2803 |  |
| `fmtDev` | 2804–2819 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2820–2825 |  |
| `DEV_GRID_IND_N` | 2826–2826 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2827–2829 |  |
| `devGridScale` | 2830–2856 |  |
| `devGridLayer` | 2857–2905 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2906–2907 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2908–2915 |  |
| `_infillStats` | 2916–2916 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2917–2934 |  |
| `_infillRaw` | 2935–2937 |  |
| `infillScore` | 2938–2953 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 2954–2955 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 2956–2976 |  |
| `infillColorAt` | 2977–2981 |  |
| `infillPlaneLayer` | 2982–3003 |  |
| `fmtFar` | 3004–3014 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 3015–3035 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 3036–3037 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 3038–3038 |  |
| `heightClass` | 3039–3042 |  |
| `HEIGHT_CLASS_LABELS` | 3043–3053 |  |
| `heightKnown` | 3054–3057 |  |
| `heightColor` | 3058–3067 |  |
| `FAR_STEPS` | 3068–3068 | Permitted floor area (T-123 P3): the same six-class machinery on FAR. |
| `farClass` | 3069–3072 |  |
| `FAR_CLASS_LABELS` | 3073–3073 |  |
| `farKnown` | 3074–3077 |  |
| `farColor` | 3078–3081 |  |
| `fmtFloorArea` | 3082–3085 | Floor area as the reader reads it: a multiple of the lot, FAR in brackets. |
| `ROOM_STEPS` | 3086–3086 | Room to build (T-123 P4, DECISIONS 2026-12-03): built_far_known as a |
| `roomPct` | 3087–3087 |  |
| `roomClass` | 3088–3091 |  |
| `ROOM_CLASS_LABELS` | 3092–3095 |  |
| `roomKnown` | 3096–3097 | Grey on floor area's rule, and on a null built_far_known: no known point |
| `roomColor` | 3098–3100 |  |
| `scaleLens` | 3101–3103 | Which column the one `height` view colours. A lens whose columns the file |
| `floorAreaLens` | 3104–3104 |  |
| `roomLens` | 3105–3105 |  |
| `SCALE_TITLES` | 3106–3113 |  |
| `heightCells` | 3114–3119 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3120–3176 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3177–3184 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3185–3199 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3200–3220 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3221–3221 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3222–3236 |  |
| `chgT` | 3237–3246 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3247–3277 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3278–3366 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3367–3374 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3375–3375 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3376–3383 |  |
| `deviationRate` | 3384–3436 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3437–3441 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3442–3444 |  |
| `exemptCutWord` | 3445–3476 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3477–3483 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3484–3495 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3496–3499 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3500–3504 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3505–3515 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3516–3531 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3532–3563 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3564–3641 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3642–3646 |  |
| `bandHover` | 3647–3655 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3656–3759 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3760–3764 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3765–3766 |  |
| `glassInstCells` | 3767–3774 |  |
| `glassInstCount` | 3775–3776 |  |
| `glassInstBandLayers` | 3777–3817 |  |
| `ratioInstBandLayers` | 3818–3845 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3846–3858 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3859–3860 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3861–3862 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3863–3863 |  |
| `deviationStats` | 3864–3908 |  |
| `deviationOf` | 3909–3910 |  |
| `deviationT` | 3911–3921 |  |
| `fmtDeviation` | 3922–3943 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 3944–3987 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 3988–4074 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 4075–4099 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4100–4120 |  |
| `ensureFireStations` | 4121–4137 |  |
| `transitStationsLayer` | 4138–4155 |  |
| `ensureTransitStations` | 4156–4172 |  |
| `lrtLinesLayer` | 4173–4189 |  |
| `ensureLrtLines` | 4190–4210 |  |
| `lrtRingsOn` | 4211–4211 |  |
| `lrtStationRingLayers` | 4212–4240 |  |
| `ensureLrtStations` | 4241–4256 |  |
| `bikeLinesLayer` | 4257–4273 |  |
| `ensureBikeLines` | 4274–4360 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4361–4388 |  |
| `referenceUnderLayers` | 4389–4423 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4424–4440 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4441–4460 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4461–4475 |  |
| `servicesBlurb` | 4476–4487 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4488–4524 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4525–4535 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4536–4587 |  |
| `REF_TIERS` | 4588–4609 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4610–4621 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4622–4646 |  |
| `labelPool` | 4647–4654 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4655–4708 |  |
| `CHROME_IDS` | 4709–4713 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4714–4732 |  |
| `visibleLabels` | 4733–4802 |  |
| `labelLayer` | 4803–4858 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4859–4899 |  |
| `_ratioScales` | 4900–4900 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 4901–4916 |  |
| `ratioT` | 4917–4939 |  |
| `zMatrix` | 4940–4944 |  |
| `buildLayers` | 4945–4969 |  |
| `flattenDuringEase` | 4970–4994 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 4995–5327 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5328–5357 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5358–5367 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5368–5370 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5371–5402 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5403–5409 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5410–5417 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5418–5422 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5423–5433 |  |
| `revenueLens` | 5434–5435 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5436–5468 |  |
| `SVC_COST_BASES` | 5469–5486 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5487–5495 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5496–5505 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5506–5508 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5509–5515 |  |
| `svcRank` | 5516–5520 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5521–5527 |  |
| `svcDriverReading` | 5528–5548 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5549–5549 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5550–5553 |  |
| `servicePanelFor` | 5554–5558 |  |
| `ratioPanelFor` | 5559–5584 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5585–5589 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5590–5607 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5608–5639 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5640–5645 |  |
| `sparklineSvg` | 5646–5661 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5662–5721 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5722–5727 | Development history: new supply per year |
| `devHistKey` | 5728–5737 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5738–5742 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5743–5743 |  |
| `devHistVerb` | 5744–5749 |  |
| `devHistoryFor` | 5750–5788 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5789–5808 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5809–5828 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5829–5864 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 5865–5867 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 5868–5931 |  |
| `syncTemporalPos` | 5932–5986 |  |
| `syncControlsTop` | 5987–6004 |  |
| `openTemporal` | 6005–6042 |  |
| `renderRevenueMix` | 6043–6117 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6118–6202 |  |
| `renderServiceCost` | 6203–6260 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6261–6264 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6265–6315 |  |
| `syncPinnedPanel` | 6316–6349 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6350–6365 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6366–6383 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6384–6431 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6432–6437 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6438–6485 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6486–6502 |  |
| `temporalClick` | 6503–6557 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6558–6565 | neighbourhood search |
| `searchMatches` | 6566–6580 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6581–6609 |  |
| `openSearch` | 6610–6622 |  |
| `closeSearch` | 6623–6641 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6642–6654 |  |
| `closeGuide` | 6655–6662 |  |
| `maybeAutoGuide` | 6663–6679 |  |
| `flyToHood` | 6680–6699 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6700–6718 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6719–6787 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6788–7170 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7171–7197 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7198–7224 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7225–7249 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7250–7341 |  |
| `REV_CUTS` | 7342–7342 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7343–7361 |  |
| `syncMetricButtons` | 7362–7385 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7386–7392 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7393–7406 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7407–7439 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7440–7444 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7445–7494 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7495–7537 |  |
| `toggleBudgetPanel` | 7538–7563 |  |
| `syncMillRates` | 7564–7597 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7598–7618 |  |
| `applyColorAdjust` | 7619–7639 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7640–7652 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7653–7667 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7668–7685 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7686–7702 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7703–7724 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7725–7741 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7742–7995 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 7996–8012 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 8013–8035 |  |
| `syncThemeChrome` | 8036–8046 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 8047–8062 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8063–8071 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8072–8082 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8083–8096 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8097–8116 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8117–8141 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8142–8150 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8151–8217 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8218–8223 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8224–8245 |  |
| `applyMoneyDetail` | 8246–8270 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8271–8282 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8283–8290 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8291–8309 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8310–8323 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8324–8339 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8340–8356 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8357–8370 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8371–8381 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8382–8627 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8628–8637 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8638–8651 |  |
| `applySvcDriver` | 8652–8684 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8685–8687 |  |
| `urlHash` | 8688–8736 |  |
| `shareLink` | 8737–8745 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8746–8757 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8758–8764 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8765–8853 |  |
| `restoreFromHash` | 8854–8872 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 8873–9528 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1225 edges)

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
| control appliers + the view/legend dispatchers | 259 | 20% |
| services lens views (SPEC_services.md display architecture) | 5 | 20% |
| shareable URL: the hash names the view on screen | 32 | 16% |
| how-to-read guide | 135 | 10% |
| the citywide budget panel (EXPERIMENTAL, full build only) | 13 | 8% |
| services view (SPEC_services.md UI generalization, 2026-07-05) | 20 | 0% |
| the institutional uncertainty band | 3 | 0% |
| temporal lens (SPEC_temporal.md phase 3) | 4 | 0% |
| boot | 73 | 0% |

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
| `#revmix` | 6062 |
| `#svccost` | 6168 |
