# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,664-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (378 indexed)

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
| `legendGradient` | 2357–2431 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2432–2432 |  |
| `gridName` | 2433–2446 |  |
| `paintBackdrop` | 2447–2484 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2485–2485 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2486–2510 |  |
| `failLoading` | 2511–2524 |  |
| `hideLoading` | 2525–2580 |  |
| `topRings` | 2581–2597 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2598–2624 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2625–2625 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2626–2638 |  |
| `svcT` | 2639–2647 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2648–2661 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2662–2662 |  |
| `fmtFire` | 2663–2664 |  |
| `fmtTransit` | 2665–2666 |  |
| `fmtBike` | 2667–2679 |  |
| `fmtRoadM` | 2680–2693 |  |
| `fmtResShare` | 2694–2696 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2697–2702 |  |
| `fmtRoadsCost` | 2703–2707 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2708–2709 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2710–2711 |  |
| `fmtBikeCost` | 2712–2723 |  |
| `servicePlaneLayer` | 2724–2757 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2758–2767 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2768–2773 |  |
| `DEV_IND_TOTAL` | 2774–2776 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2777–2782 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2783–2787 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2788–2793 |  |
| `devGridOfferable` | 2794–2795 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2796–2796 |  |
| `devCol` | 2797–2797 |  |
| `_devScale` | 2798–2798 |  |
| `devScale` | 2799–2805 |  |
| `devT` | 2806–2809 |  |
| `developmentPlaneLayer` | 2810–2827 |  |
| `fmtDev` | 2828–2851 |  |

### the 100 m grids' lattice (T-129)

| symbol | lines | what it does |
|---|---|---|
| `gridLattice` | 2852–2872 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2873–2878 |  |
| `DEV_GRID_IND_N` | 2879–2879 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2880–2882 |  |
| `devGridScale` | 2883–2909 |  |
| `devGridLayer` | 2910–2958 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2959–2960 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2961–2968 |  |
| `_infillStats` | 2969–2969 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2970–2987 |  |
| `_infillRaw` | 2988–2990 |  |
| `infillScore` | 2991–3006 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 3007–3008 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 3009–3029 |  |
| `infillColorAt` | 3030–3034 |  |
| `infillPlaneLayer` | 3035–3057 |  |
| `fmtFar` | 3058–3068 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 3069–3090 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 3091–3092 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 3093–3093 |  |
| `heightClass` | 3094–3097 |  |
| `HEIGHT_CLASS_LABELS` | 3098–3108 |  |
| `heightKnown` | 3109–3112 |  |
| `heightColor` | 3113–3122 |  |
| `FAR_STEPS` | 3123–3123 | Permitted floor area (T-123 P3): the same six-class machinery on FAR. |
| `farClass` | 3124–3127 |  |
| `FAR_CLASS_LABELS` | 3128–3128 |  |
| `farKnown` | 3129–3132 |  |
| `farColor` | 3133–3136 |  |
| `fmtFloorArea` | 3137–3140 | Floor area as the reader reads it: a multiple of the lot, FAR in brackets. |
| `ROOM_STEPS` | 3141–3141 | Room to build (T-123 P4, DECISIONS 2026-12-03): built_far_known as a |
| `roomPct` | 3142–3142 |  |
| `roomClass` | 3143–3146 |  |
| `ROOM_CLASS_LABELS` | 3147–3150 |  |
| `roomKnown` | 3151–3152 | Grey on floor area's rule, and on a null built_far_known: no known point |
| `roomColor` | 3153–3155 |  |
| `scaleLens` | 3156–3158 | Which column the one `height` view colours. A lens whose columns the file |
| `floorAreaLens` | 3159–3159 |  |
| `roomLens` | 3160–3160 |  |
| `SCALE_TITLES` | 3161–3168 |  |
| `heightCells` | 3169–3174 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3175–3236 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3237–3244 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3245–3259 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3260–3280 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3281–3281 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3282–3296 |  |
| `chgT` | 3297–3306 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3307–3337 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3338–3426 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3427–3434 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3435–3435 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3436–3443 |  |
| `deviationRate` | 3444–3496 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3497–3501 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3502–3504 |  |
| `exemptCutWord` | 3505–3536 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3537–3543 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3544–3555 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3556–3559 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3560–3564 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3565–3575 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3576–3591 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3592–3623 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3624–3701 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3702–3706 |  |
| `bandHover` | 3707–3715 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3716–3819 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3820–3824 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3825–3826 |  |
| `glassInstCells` | 3827–3834 |  |
| `glassInstCount` | 3835–3836 |  |
| `glassInstBandLayers` | 3837–3877 |  |
| `ratioInstBandLayers` | 3878–3905 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3906–3918 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3919–3920 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3921–3922 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3923–3923 |  |
| `deviationStats` | 3924–3968 |  |
| `deviationOf` | 3969–3970 |  |
| `deviationT` | 3971–3981 |  |
| `fmtDeviation` | 3982–4003 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 4004–4047 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 4048–4134 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 4135–4159 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4160–4180 |  |
| `ensureFireStations` | 4181–4197 |  |
| `transitStationsLayer` | 4198–4215 |  |
| `ensureTransitStations` | 4216–4232 |  |
| `lrtLinesLayer` | 4233–4249 |  |
| `ensureLrtLines` | 4250–4279 |  |
| `LRT_LINE_NAMES` | 4280–4280 | The City's own line colours (edmonton.ca/ets/lrt-station-locations, |
| `LRT_LINE_COLORS` | 4281–4286 |  |
| `LRT_FUTURE_COLORS` | 4287–4291 | 55% of the way to white: "a whole other colour, kept quite light" (Peter, S287). |
| `LRT_TRACK_COLORS` | 4292–4297 |  |
| `lrtStationColor` | 4298–4299 | The ring colour for a station row [lon, lat, name, lines]. |
| `lrtRingsDrawn` | 4300–4301 |  |
| `lrtRingsOn` | 4302–4302 |  |
| `lrtStationRingLayers` | 4303–4337 |  |
| `lrtTrackLayer` | 4338–4359 |  |
| `lrtLegendRow` | 4360–4364 | The legend row naming the ring colours, while the rings show. |
| `ensureLrtStations` | 4365–4380 |  |
| `bikeLinesLayer` | 4381–4397 |  |
| `ensureBikeLines` | 4398–4484 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4485–4512 |  |
| `referenceUnderLayers` | 4513–4547 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4548–4564 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4565–4584 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4585–4599 |  |
| `servicesBlurb` | 4600–4611 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4612–4648 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4649–4659 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4660–4711 |  |
| `REF_TIERS` | 4712–4733 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4734–4745 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4746–4770 |  |
| `labelPool` | 4771–4778 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4779–4833 |  |
| `CHROME_IDS` | 4834–4838 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4839–4857 |  |
| `visibleLabels` | 4858–4927 |  |
| `labelLayer` | 4928–4983 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4984–5024 |  |
| `_ratioScales` | 5025–5025 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 5026–5041 |  |
| `ratioT` | 5042–5064 |  |
| `zMatrix` | 5065–5069 |  |
| `buildLayers` | 5070–5094 |  |
| `flattenDuringEase` | 5095–5119 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 5120–5457 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5458–5487 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5488–5497 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5498–5500 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5501–5532 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5533–5539 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5540–5547 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5548–5552 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5553–5563 |  |
| `revenueLens` | 5564–5565 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5566–5598 |  |
| `SVC_COST_BASES` | 5599–5616 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5617–5625 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5626–5635 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5636–5638 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5639–5645 |  |
| `svcRank` | 5646–5650 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5651–5657 |  |
| `svcDriverReading` | 5658–5678 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5679–5679 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5680–5683 |  |
| `servicePanelFor` | 5684–5688 |  |
| `ratioPanelFor` | 5689–5714 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5715–5719 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5720–5737 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5738–5769 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5770–5775 |  |
| `sparklineSvg` | 5776–5791 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5792–5851 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5852–5857 | Development history: new supply per year |
| `devHistKey` | 5858–5867 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5868–5872 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5873–5873 |  |
| `devHistVerb` | 5874–5879 |  |
| `devHistoryFor` | 5880–5918 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5919–5938 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5939–5958 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5959–5994 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 5995–5997 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 5998–6061 |  |
| `syncTemporalPos` | 6062–6116 |  |
| `syncControlsTop` | 6117–6134 |  |
| `openTemporal` | 6135–6172 |  |
| `renderRevenueMix` | 6173–6247 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6248–6332 |  |
| `renderServiceCost` | 6333–6390 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6391–6394 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6395–6445 |  |
| `syncPinnedPanel` | 6446–6479 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6480–6495 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6496–6513 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6514–6561 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6562–6567 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6568–6615 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6616–6632 |  |
| `temporalClick` | 6633–6687 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6688–6695 | neighbourhood search |
| `searchMatches` | 6696–6710 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6711–6739 |  |
| `openSearch` | 6740–6752 |  |
| `closeSearch` | 6753–6771 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6772–6784 |  |
| `closeGuide` | 6785–6792 |  |
| `maybeAutoGuide` | 6793–6809 |  |
| `flyToHood` | 6810–6829 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6830–6848 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6849–6917 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6918–7300 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7301–7327 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7328–7354 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7355–7379 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7380–7471 |  |
| `REV_CUTS` | 7472–7472 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7473–7491 |  |
| `syncMetricButtons` | 7492–7515 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7516–7522 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7523–7536 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7537–7569 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7570–7574 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7575–7624 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7625–7667 |  |
| `toggleBudgetPanel` | 7668–7693 |  |
| `syncMillRates` | 7694–7727 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7728–7748 |  |
| `applyColorAdjust` | 7749–7769 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7770–7782 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7783–7797 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7798–7815 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7816–7832 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7833–7854 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7855–7871 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7872–8129 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 8130–8146 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 8147–8169 |  |
| `syncThemeChrome` | 8170–8180 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 8181–8196 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8197–8205 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8206–8216 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8217–8230 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8231–8251 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8252–8276 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8277–8285 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8286–8352 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8353–8358 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8359–8380 |  |
| `applyMoneyDetail` | 8381–8405 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8406–8417 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8418–8425 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8426–8444 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8445–8458 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8459–8474 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8475–8491 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8492–8505 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8506–8516 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8517–8762 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8763–8772 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8773–8786 |  |
| `applySvcDriver` | 8787–8819 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8820–8822 |  |
| `urlHash` | 8823–8871 |  |
| `shareLink` | 8872–8880 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8881–8892 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8893–8899 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8900–8988 |  |
| `restoreFromHash` | 8989–9007 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 9008–9664 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1243 edges)

⚠️ **A regex reference count, not a call graph** — a name in a comment or string counts, and a nested symbol is attributed to its enclosing range. Use it for *what is central* and *would this seam hold*, never as ground truth for a final module boundary.

**Most depended-on** — moving one of these touches everything below it.

| symbol | referenced by | section |
|---|---|---|
| `state` | 135 | the Lab: a container for unfinished lenses |
| `buildLayers` | 44 | geographic reference layers (all views) |
| `tc` | 34 | tunables |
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
| the same doubt, at 100 m | 93 | 28% |
| two tiers, answering two different questions | 30 | 27% |
| control appliers + the view/legend dispatchers | 261 | 20% |
| services lens views (SPEC_services.md display architecture) | 5 | 20% |
| shareable URL: the hash names the view on screen | 32 | 16% |
| how-to-read guide | 135 | 10% |
| the citywide budget panel (EXPERIMENTAL, full build only) | 13 | 8% |
| services view (SPEC_services.md UI generalization, 2026-07-05) | 20 | 0% |
| the 100 m grids' lattice (T-129) | 1 | 0% |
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
| `#revmix` | 6192 |
| `#svccost` | 6298 |
