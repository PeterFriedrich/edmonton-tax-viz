# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,603-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (372 indexed)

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
| `legendGradient` | 2361–2414 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2415–2415 |  |
| `gridName` | 2416–2429 |  |
| `paintBackdrop` | 2430–2467 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2468–2468 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2469–2493 |  |
| `failLoading` | 2494–2507 |  |
| `hideLoading` | 2508–2563 |  |
| `topRings` | 2564–2580 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2581–2606 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2607–2607 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2608–2620 |  |
| `svcT` | 2621–2629 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2630–2643 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2644–2644 |  |
| `fmtFire` | 2645–2646 |  |
| `fmtTransit` | 2647–2648 |  |
| `fmtBike` | 2649–2661 |  |
| `fmtRoadM` | 2662–2675 |  |
| `fmtResShare` | 2676–2678 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2679–2684 |  |
| `fmtRoadsCost` | 2685–2689 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2690–2691 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2692–2693 |  |
| `fmtBikeCost` | 2694–2705 |  |
| `servicePlaneLayer` | 2706–2738 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2739–2748 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2749–2754 |  |
| `DEV_IND_TOTAL` | 2755–2757 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2758–2763 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2764–2768 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2769–2774 |  |
| `devGridOfferable` | 2775–2776 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2777–2777 |  |
| `devCol` | 2778–2778 |  |
| `_devScale` | 2779–2779 |  |
| `devScale` | 2780–2786 |  |
| `devT` | 2787–2790 |  |
| `developmentPlaneLayer` | 2791–2807 |  |
| `fmtDev` | 2808–2823 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2824–2829 |  |
| `DEV_GRID_IND_N` | 2830–2830 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2831–2833 |  |
| `devGridScale` | 2834–2860 |  |
| `devGridLayer` | 2861–2909 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2910–2911 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2912–2919 |  |
| `_infillStats` | 2920–2920 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2921–2938 |  |
| `_infillRaw` | 2939–2941 |  |
| `infillScore` | 2942–2957 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 2958–2959 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 2960–2980 |  |
| `infillColorAt` | 2981–2985 |  |
| `infillPlaneLayer` | 2986–3007 |  |
| `fmtFar` | 3008–3018 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 3019–3039 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 3040–3041 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 3042–3042 |  |
| `heightClass` | 3043–3046 |  |
| `HEIGHT_CLASS_LABELS` | 3047–3057 |  |
| `heightKnown` | 3058–3061 |  |
| `heightColor` | 3062–3071 |  |
| `FAR_STEPS` | 3072–3072 | Permitted floor area (T-123 P3): the same six-class machinery on FAR. |
| `farClass` | 3073–3076 |  |
| `FAR_CLASS_LABELS` | 3077–3077 |  |
| `farKnown` | 3078–3081 |  |
| `farColor` | 3082–3085 |  |
| `fmtFloorArea` | 3086–3089 | Floor area as the reader reads it: a multiple of the lot, FAR in brackets. |
| `ROOM_STEPS` | 3090–3090 | Room to build (T-123 P4, DECISIONS 2026-12-03): built_far_known as a |
| `roomPct` | 3091–3091 |  |
| `roomClass` | 3092–3095 |  |
| `ROOM_CLASS_LABELS` | 3096–3099 |  |
| `roomKnown` | 3100–3101 | Grey on floor area's rule, and on a null built_far_known: no known point |
| `roomColor` | 3102–3104 |  |
| `scaleLens` | 3105–3107 | Which column the one `height` view colours. A lens whose columns the file |
| `floorAreaLens` | 3108–3108 |  |
| `roomLens` | 3109–3109 |  |
| `SCALE_TITLES` | 3110–3117 |  |
| `heightCells` | 3118–3123 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3124–3180 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3181–3188 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3189–3203 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3204–3224 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3225–3225 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3226–3240 |  |
| `chgT` | 3241–3250 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3251–3281 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3282–3370 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3371–3378 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3379–3379 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3380–3387 |  |
| `deviationRate` | 3388–3440 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3441–3445 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3446–3448 |  |
| `exemptCutWord` | 3449–3480 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3481–3487 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3488–3499 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3500–3503 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3504–3508 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3509–3519 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3520–3535 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3536–3567 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3568–3645 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3646–3650 |  |
| `bandHover` | 3651–3659 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3660–3763 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3764–3768 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3769–3770 |  |
| `glassInstCells` | 3771–3778 |  |
| `glassInstCount` | 3779–3780 |  |
| `glassInstBandLayers` | 3781–3821 |  |
| `ratioInstBandLayers` | 3822–3849 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3850–3862 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3863–3864 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3865–3866 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3867–3867 |  |
| `deviationStats` | 3868–3912 |  |
| `deviationOf` | 3913–3914 |  |
| `deviationT` | 3915–3925 |  |
| `fmtDeviation` | 3926–3947 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 3948–3991 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 3992–4078 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 4079–4103 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4104–4124 |  |
| `ensureFireStations` | 4125–4141 |  |
| `transitStationsLayer` | 4142–4159 |  |
| `ensureTransitStations` | 4160–4176 |  |
| `lrtLinesLayer` | 4177–4193 |  |
| `ensureLrtLines` | 4194–4214 |  |
| `lrtRingsOn` | 4215–4215 |  |
| `lrtStationRingLayers` | 4216–4258 |  |
| `lrtCellPx` | 4259–4261 |  |
| `lrtStationCells` | 4262–4285 |  |
| `lrtCellOutline` | 4286–4302 |  |
| `ensureLrtStations` | 4303–4318 |  |
| `bikeLinesLayer` | 4319–4335 |  |
| `ensureBikeLines` | 4336–4422 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4423–4450 |  |
| `referenceUnderLayers` | 4451–4485 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4486–4502 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4503–4522 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4523–4537 |  |
| `servicesBlurb` | 4538–4549 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4550–4586 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4587–4597 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4598–4649 |  |
| `REF_TIERS` | 4650–4671 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4672–4683 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4684–4708 |  |
| `labelPool` | 4709–4716 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4717–4770 |  |
| `CHROME_IDS` | 4771–4775 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4776–4794 |  |
| `visibleLabels` | 4795–4864 |  |
| `labelLayer` | 4865–4920 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4921–4961 |  |
| `_ratioScales` | 4962–4962 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 4963–4978 |  |
| `ratioT` | 4979–5001 |  |
| `zMatrix` | 5002–5006 |  |
| `buildLayers` | 5007–5031 |  |
| `flattenDuringEase` | 5032–5056 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 5057–5389 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5390–5419 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5420–5429 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5430–5432 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5433–5464 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5465–5471 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5472–5479 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5480–5484 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5485–5495 |  |
| `revenueLens` | 5496–5497 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5498–5530 |  |
| `SVC_COST_BASES` | 5531–5548 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5549–5557 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5558–5567 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5568–5570 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5571–5577 |  |
| `svcRank` | 5578–5582 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5583–5589 |  |
| `svcDriverReading` | 5590–5610 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5611–5611 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5612–5615 |  |
| `servicePanelFor` | 5616–5620 |  |
| `ratioPanelFor` | 5621–5646 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5647–5651 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5652–5669 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5670–5701 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5702–5707 |  |
| `sparklineSvg` | 5708–5723 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5724–5783 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5784–5789 | Development history: new supply per year |
| `devHistKey` | 5790–5799 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5800–5804 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5805–5805 |  |
| `devHistVerb` | 5806–5811 |  |
| `devHistoryFor` | 5812–5850 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5851–5870 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5871–5890 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5891–5926 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 5927–5929 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 5930–5993 |  |
| `syncTemporalPos` | 5994–6048 |  |
| `syncControlsTop` | 6049–6066 |  |
| `openTemporal` | 6067–6104 |  |
| `renderRevenueMix` | 6105–6179 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6180–6264 |  |
| `renderServiceCost` | 6265–6322 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6323–6326 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6327–6377 |  |
| `syncPinnedPanel` | 6378–6411 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6412–6427 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6428–6445 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6446–6493 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6494–6499 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6500–6547 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6548–6564 |  |
| `temporalClick` | 6565–6619 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6620–6627 | neighbourhood search |
| `searchMatches` | 6628–6642 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6643–6671 |  |
| `openSearch` | 6672–6684 |  |
| `closeSearch` | 6685–6703 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6704–6716 |  |
| `closeGuide` | 6717–6724 |  |
| `maybeAutoGuide` | 6725–6741 |  |
| `flyToHood` | 6742–6761 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6762–6780 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6781–6849 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6850–7232 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7233–7259 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7260–7286 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7287–7311 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7312–7403 |  |
| `REV_CUTS` | 7404–7404 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7405–7423 |  |
| `syncMetricButtons` | 7424–7447 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7448–7454 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7455–7468 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7469–7501 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7502–7506 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7507–7556 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7557–7599 |  |
| `toggleBudgetPanel` | 7600–7625 |  |
| `syncMillRates` | 7626–7659 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7660–7680 |  |
| `applyColorAdjust` | 7681–7701 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7702–7714 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7715–7729 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7730–7747 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7748–7764 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7765–7786 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7787–7803 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7804–8057 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 8058–8074 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 8075–8097 |  |
| `syncThemeChrome` | 8098–8108 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 8109–8124 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8125–8133 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8134–8144 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8145–8158 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8159–8178 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8179–8203 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8204–8212 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8213–8279 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8280–8285 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8286–8307 |  |
| `applyMoneyDetail` | 8308–8332 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8333–8344 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8345–8352 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8353–8371 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8372–8385 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8386–8401 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8402–8418 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8419–8432 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8433–8443 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8444–8689 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8690–8699 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8700–8713 |  |
| `applySvcDriver` | 8714–8746 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8747–8749 |  |
| `urlHash` | 8750–8800 |  |
| `shareLink` | 8801–8809 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8810–8821 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8822–8828 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8829–8921 |  |
| `restoreFromHash` | 8922–8940 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 8941–9603 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1233 edges)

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
| loading overlay | 57 | 33% |
| deviation lens: revenue per developed acre against peer average | 6 | 33% |
| Development history: new supply per year | 114 | 31% |
| Money's revenue panel: where a hood's levy comes from | 36 | 31% |
| two tiers, answering two different questions | 30 | 27% |
| the same doubt, at 100 m | 83 | 25% |
| control appliers + the view/legend dispatchers | 259 | 20% |
| services lens views (SPEC_services.md display architecture) | 5 | 20% |
| shareable URL: the hash names the view on screen | 33 | 15% |
| how-to-read guide | 135 | 10% |
| the citywide budget panel (EXPERIMENTAL, full build only) | 13 | 8% |
| services view (SPEC_services.md UI generalization, 2026-07-05) | 20 | 0% |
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
| `#revmix` | 6124 |
| `#svccost` | 6230 |
