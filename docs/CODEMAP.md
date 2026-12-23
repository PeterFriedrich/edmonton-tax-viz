# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,693-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (380 indexed)

Grouped by the file's own `// --- section ---` banners, in file order.

### tunables

| symbol | lines | what it does |
|---|---|---|
| `THEMED` | 777–779 | Colours that depend on the backdrop, one value per theme (docs/UI.md → |
| `themed` | 780–784 | Throws on a missing or mis-sized light value: deck draws `undefined` |
| `tc` | 785–790 |  |
| `CENTER` | 791–795 |  |
| `HOME` | 796–796 | The default framing — single source for the map constructor and the two |
| `HOME_2D` | 797–810 |  |
| `WINDOWS` | 811–836 | Every user-facing year range on the page derives from this block — lens |
| `CELLS` | 837–846 | Grid cell edges, in metres — the same pinning problem as WINDOWS, so the |
| `glassCellLabel` | 847–851 | Prose that describes the grid ON SCREEN, as opposed to naming a button. |
| `TOKENS` | 852–927 | Static tooltips carry {{key}} placeholders so the markup stays readable |
| `money0` | 928–930 | Per-metric display config. The clamp (colour saturation) sits at the same |
| `fmtMoney` | 931–932 |  |
| `METRICS` | 933–1054 |  |

### services lens views (SPEC_services.md display architecture)

| symbol | lines | what it does |
|---|---|---|
| `RATIO_DENOMS` | 1055–1088 | Ratio view: revenue_per_acre / <service per acre> — the acres cancel, |
| `ratioDenom` | 1089–1092 |  |
| `setAsideText` | 1093–1094 | The hover's reason a hood is grey (COPY_DECISIONS J2). The share covers |
| `ratioOf` | 1095–1095 |  |
| `ratioKept` | 1096–1117 |  |

### uses view (use-mix, 2026-07-03)

| symbol | lines | what it does |
|---|---|---|
| `USE_CATEGORIES` | 1118–1130 | uses view (use-mix, 2026-07-03) |
| `USE_BY_KEY` | 1131–1158 |  |
| `dominantUse` | 1159–1200 | Largest composition share wins (ties: first in USE_CATEGORIES order). |

### services view (SPEC_services.md UI generalization, 2026-07-05)

| symbol | lines | what it does |
|---|---|---|
| `SERVICES` | 1201–1351 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `VIEWS` | 1352–1455 | Per-view chrome. money's title/blurb stay metric-driven (METRICS). |

### the Lab: a container for unfinished lenses

| symbol | lines | what it does |
|---|---|---|
| `LAB_EXPERIMENTS` | 1456–1460 | the Lab: a container for unfinished lenses |
| `inLab` | 1461–1462 |  |
| `DEVIATION_TITLES` | 1463–1467 |  |
| `deviationTitle` | 1468–1473 |  |
| `deviationKind` | 1474–1474 | "Peers", not "the Citywide Average", on the two split cuts: they are |
| `deviationPeers` | 1475–1482 |  |
| `changeBlurb` | 1483–1500 | Change-lens blurb (COPY_DECISIONS BC1, B8 shape). It follows the window |
| `glassLead` | 1501–1513 | Grid blurb (COPY_DECISIONS BG1, B8 shape). Names the metric (B6) and the |
| `glassInstBlurb` | 1514–1530 | The azure cells need a sentence for the same reason the Lab's outlined |
| `ratioInstBlurb` | 1531–1539 | Ratio's azure needs the same sentence as Glass's, for the same reason |
| `ratioBlurb` | 1540–1548 | Ratio blurb (COPY_DECISIONS BR1, B8 shape): the denominator's P1, a |
| `amenityWhichPhrase` | 1549–1552 | Phrase it as what KEEPS the highlight. The negative form does not |
| `glassBlurb` | 1553–1559 |  |
| `infillAmenityBlurb` | 1560–1575 | Infill's amenity overlay carries no colour of its own to defend — the |
| `heightBlurb` | 1576–1591 | Uses blurb: the base zoning caveat, plus the height sentence while the |
| `floorAreaBlurb` | 1592–1603 | Permitted floor area blurb, B8 shape (COPY_DECISIONS BF1). Same P3 as |
| `roomBlurb` | 1604–1613 | Room to build blurb (COPY_DECISIONS BRB1, plan locked S278). Same P3 as |
| `usesBlurb` | 1614–1625 |  |
| `devTitle` | 1626–1631 | Development blurb, in the COPY_DECISIONS B8 shape (BD1): what the lens |
| `devBlurb` | 1632–1694 |  |
| `setBlurb` | 1695–1709 | Blurb markup (COPY_DECISIONS B8): a blank line starts a new paragraph and |
| `currentBlurb` | 1710–1726 | The active view's blurb. Read by applyView and by the camera's 2D/3D flip |
| `withColourClause` | 1727–1744 | The money/glass blurbs describe the colour transform in prose ("colour is |
| `GRID_URLS` | 1745–1751 | Glass view's spike layer: pipeline-binned 100 m cells (export_value_grid |
| `gridDetailButton` | 1752–1765 | The Detail button that selects a resolution, for the busy state in |
| `gridBytes` | 1766–1766 | Transfer size of a lazy grid, read from the network rather than written |
| `gridSize` | 1767–1781 |  |
| `fmtMB` | 1782–1792 |  |
| `showGridBusy` | 1793–1817 | The in-button sweep says WHICH control is busy; this says THAT the app is |
| `hideGridBusy` | 1818–1834 |  |
| `loadGridData` | 1835–1912 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `ensureGridData` | 1913–1966 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `warmGrid` | 1967–1991 | Speculative warm of a resolution the reader has not committed to. Silent |
| `state` | 1992–2033 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 2034–2034 |  |
| `gridFetches` | 2035–2063 |  |
| `RAMPS` | 2064–2116 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2117–2151 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2152–2165 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2166–2178 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2179–2179 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2180–2186 |  |
| `AMENITY_BANDS` | 2187–2192 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2193–2193 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2194–2198 |  |
| `lrtFuture` | 2199–2200 | The LRT bands read the open-stations column unless this view's |
| `amenityCol` | 2201–2204 |  |
| `amenityOfferable` | 2205–2207 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2208–2210 |  |
| `amenityActive` | 2211–2214 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2215–2222 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2223–2228 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2229–2247 |  |
| `gridScale` | 2248–2268 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2269–2275 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2276–2287 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2288–2290 |  |
| `quantile` | 2291–2305 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2306–2340 |  |
| `moneyBlurb` | 2341–2352 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2353–2365 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2366–2440 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2441–2441 |  |
| `gridName` | 2442–2455 |  |
| `paintBackdrop` | 2456–2493 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2494–2494 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2495–2519 |  |
| `failLoading` | 2520–2533 |  |
| `hideLoading` | 2534–2589 |  |
| `topRings` | 2590–2606 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2607–2633 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2634–2634 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2635–2647 |  |
| `svcT` | 2648–2656 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2657–2670 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2671–2671 |  |
| `fmtFire` | 2672–2673 |  |
| `fmtTransit` | 2674–2675 |  |
| `fmtBike` | 2676–2688 |  |
| `fmtRoadM` | 2689–2702 |  |
| `fmtResShare` | 2703–2705 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2706–2711 |  |
| `fmtRoadsCost` | 2712–2716 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2717–2718 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2719–2720 |  |
| `fmtBikeCost` | 2721–2732 |  |
| `servicePlaneLayer` | 2733–2766 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2767–2776 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2777–2782 |  |
| `DEV_IND_TOTAL` | 2783–2785 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2786–2791 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2792–2796 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2797–2802 |  |
| `devGridOfferable` | 2803–2804 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2805–2805 |  |
| `devCol` | 2806–2806 |  |
| `_devScale` | 2807–2807 |  |
| `devScale` | 2808–2814 |  |
| `devT` | 2815–2818 |  |
| `developmentPlaneLayer` | 2819–2836 |  |
| `fmtDev` | 2837–2860 |  |

### the 100 m grids' lattice (T-129)

| symbol | lines | what it does |
|---|---|---|
| `gridLattice` | 2861–2879 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2880–2885 |  |
| `DEV_GRID_IND_N` | 2886–2886 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2887–2889 |  |
| `devGridScale` | 2890–2916 |  |
| `devGridLayer` | 2917–2965 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2966–2967 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2968–2975 |  |
| `_infillStats` | 2976–2976 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2977–2994 |  |
| `_infillRaw` | 2995–2997 |  |
| `infillScore` | 2998–3013 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 3014–3015 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 3016–3036 |  |
| `infillColorAt` | 3037–3041 |  |
| `infillPlaneLayer` | 3042–3064 |  |
| `fmtFar` | 3065–3075 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 3076–3097 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 3098–3099 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 3100–3100 |  |
| `heightClass` | 3101–3104 |  |
| `HEIGHT_CLASS_LABELS` | 3105–3115 |  |
| `heightKnown` | 3116–3119 |  |
| `heightColor` | 3120–3129 |  |
| `FAR_STEPS` | 3130–3130 | Permitted floor area (T-123 P3): the same six-class machinery on FAR. |
| `farClass` | 3131–3134 |  |
| `FAR_CLASS_LABELS` | 3135–3135 |  |
| `farKnown` | 3136–3139 |  |
| `farColor` | 3140–3143 |  |
| `fmtFloorArea` | 3144–3147 | Floor area as the reader reads it: a multiple of the lot, FAR in brackets. |
| `ROOM_STEPS` | 3148–3148 | Room to build (T-123 P4, DECISIONS 2026-12-03): built_far_known as a |
| `roomPct` | 3149–3149 |  |
| `roomClass` | 3150–3153 |  |
| `ROOM_CLASS_LABELS` | 3154–3157 |  |
| `roomKnown` | 3158–3159 | Grey on floor area's rule, and on a null built_far_known: no known point |
| `roomColor` | 3160–3162 |  |
| `scaleLens` | 3163–3165 | Which column the one `height` view colours. A lens whose columns the file |
| `floorAreaLens` | 3166–3166 |  |
| `roomLens` | 3167–3167 |  |
| `SCALE_TITLES` | 3168–3175 |  |
| `heightCells` | 3176–3181 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3182–3243 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3244–3251 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3252–3266 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3267–3287 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3288–3288 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3289–3303 |  |
| `chgT` | 3304–3313 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3314–3344 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3345–3433 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3434–3441 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3442–3442 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3443–3450 |  |
| `deviationRate` | 3451–3503 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3504–3508 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3509–3511 |  |
| `exemptCutWord` | 3512–3543 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3544–3550 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3551–3562 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3563–3566 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3567–3571 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3572–3582 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3583–3598 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3599–3630 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3631–3708 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3709–3713 |  |
| `bandHover` | 3714–3722 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3723–3826 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3827–3831 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3832–3833 |  |
| `glassInstCells` | 3834–3841 |  |
| `glassInstCount` | 3842–3843 |  |
| `glassInstBandLayers` | 3844–3884 |  |
| `ratioInstBandLayers` | 3885–3912 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3913–3925 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3926–3927 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3928–3929 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3930–3930 |  |
| `deviationStats` | 3931–3975 |  |
| `deviationOf` | 3976–3977 |  |
| `deviationT` | 3978–3988 |  |
| `fmtDeviation` | 3989–4010 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 4011–4054 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 4055–4141 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 4142–4166 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4167–4187 |  |
| `ensureFireStations` | 4188–4204 |  |
| `transitStationsLayer` | 4205–4222 |  |
| `ensureTransitStations` | 4223–4239 |  |
| `lrtLinesLayer` | 4240–4256 |  |
| `ensureLrtLines` | 4257–4286 |  |
| `LRT_LINE_NAMES` | 4287–4287 | The City's own line colours (edmonton.ca/ets/lrt-station-locations, |
| `LRT_LINE_COLORS` | 4288–4293 |  |
| `LRT_FUTURE_COLORS` | 4294–4298 | 55% of the way to white: "a whole other colour, kept quite light" (Peter, S287). |
| `LRT_TRACK_COLORS` | 4299–4304 |  |
| `lrtStationColor` | 4305–4309 | The ring colour for a station row [lon, lat, name, lines]. |
| `lrtRingsDrawn` | 4310–4311 |  |
| `lrtRingsOn` | 4312–4312 |  |
| `lrtStationRingLayers` | 4313–4352 |  |
| `lrtTrackLayer` | 4353–4378 |  |
| `lrtLegendRow` | 4379–4383 | The legend row naming the ring colours, while the rings show: no keys |
| `ensureLrtStations` | 4384–4400 |  |
| `bikeLinesLayer` | 4401–4417 |  |
| `ensureBikeLines` | 4418–4504 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4505–4532 |  |
| `referenceUnderLayers` | 4533–4567 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4568–4584 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4585–4604 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4605–4619 |  |
| `servicesBlurb` | 4620–4631 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4632–4668 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4669–4679 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4680–4731 |  |
| `REF_TIERS` | 4732–4753 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4754–4765 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4766–4790 |  |
| `labelPool` | 4791–4798 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4799–4853 |  |
| `CHROME_IDS` | 4854–4858 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4859–4877 |  |
| `visibleLabels` | 4878–4947 |  |
| `labelLayer` | 4948–5003 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 5004–5044 |  |
| `_ratioScales` | 5045–5045 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 5046–5061 |  |
| `ratioT` | 5062–5088 |  |
| `zMatrix` | 5089–5089 |  |
| `squashLayer` | 5090–5100 |  |
| `buildLayers` | 5101–5125 |  |
| `flattenDuringEase` | 5126–5150 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 5151–5488 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5489–5518 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5519–5528 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5529–5531 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5532–5563 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5564–5570 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5571–5578 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5579–5583 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5584–5594 |  |
| `revenueLens` | 5595–5596 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5597–5629 |  |
| `SVC_COST_BASES` | 5630–5647 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5648–5656 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5657–5666 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5667–5669 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5670–5676 |  |
| `svcRank` | 5677–5681 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5682–5688 |  |
| `svcDriverReading` | 5689–5709 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5710–5710 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5711–5714 |  |
| `servicePanelFor` | 5715–5719 |  |
| `ratioPanelFor` | 5720–5745 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5746–5750 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5751–5768 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5769–5800 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5801–5806 |  |
| `sparklineSvg` | 5807–5822 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5823–5882 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5883–5888 | Development history: new supply per year |
| `devHistKey` | 5889–5898 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5899–5903 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5904–5904 |  |
| `devHistVerb` | 5905–5910 |  |
| `devHistoryFor` | 5911–5949 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5950–5969 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5970–5989 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5990–6025 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 6026–6028 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 6029–6092 |  |
| `syncTemporalPos` | 6093–6147 |  |
| `syncControlsTop` | 6148–6165 |  |
| `openTemporal` | 6166–6203 |  |
| `renderRevenueMix` | 6204–6278 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6279–6363 |  |
| `renderServiceCost` | 6364–6421 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6422–6425 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6426–6476 |  |
| `syncPinnedPanel` | 6477–6510 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6511–6526 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6527–6544 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6545–6592 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6593–6598 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6599–6646 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6647–6663 |  |
| `temporalClick` | 6664–6718 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6719–6726 | neighbourhood search |
| `searchMatches` | 6727–6741 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6742–6770 |  |
| `openSearch` | 6771–6783 |  |
| `closeSearch` | 6784–6802 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6803–6815 |  |
| `closeGuide` | 6816–6823 |  |
| `maybeAutoGuide` | 6824–6840 |  |
| `flyToHood` | 6841–6860 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6861–6879 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6880–6948 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6949–7329 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7330–7356 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7357–7383 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7384–7408 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7409–7500 |  |
| `REV_CUTS` | 7501–7501 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7502–7520 |  |
| `syncMetricButtons` | 7521–7544 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7545–7551 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7552–7565 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7566–7598 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7599–7603 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7604–7653 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7654–7696 |  |
| `toggleBudgetPanel` | 7697–7722 |  |
| `syncMillRates` | 7723–7756 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7757–7777 |  |
| `applyColorAdjust` | 7778–7798 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7799–7811 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7812–7826 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7827–7844 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7845–7861 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7862–7883 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7884–7900 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7901–8158 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 8159–8175 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 8176–8198 |  |
| `syncThemeChrome` | 8199–8209 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 8210–8225 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8226–8234 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8235–8245 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8246–8259 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8260–8280 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8281–8305 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8306–8314 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8315–8381 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8382–8387 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8388–8409 |  |
| `applyMoneyDetail` | 8410–8434 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8435–8446 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8447–8454 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8455–8473 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8474–8487 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8488–8503 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8504–8520 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8521–8534 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8535–8545 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8546–8791 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8792–8801 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8802–8815 |  |
| `applySvcDriver` | 8816–8848 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8849–8851 |  |
| `urlHash` | 8852–8900 |  |
| `shareLink` | 8901–8909 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8910–8921 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8922–8928 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8929–9017 |  |
| `restoreFromHash` | 9018–9036 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 9037–9693 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1247 edges)

⚠️ **A regex reference count, not a call graph** — a name in a comment or string counts, and a nested symbol is attributed to its enclosing range. Use it for *what is central* and *would this seam hold*, never as ground truth for a final module boundary.

**Most depended-on** — moving one of these touches everything below it.

| symbol | referenced by | section |
|---|---|---|
| `state` | 135 | the Lab: a container for unfinished lenses |
| `buildLayers` | 44 | geographic reference layers (all views) |
| `tc` | 34 | tunables |
| `themed` | 22 | tunables |
| `refreshLegend` | 20 | control appliers + the view/legend dispatchers |
| `applyView` | 18 | control appliers + the view/legend dispatchers |
| `METRICS` | 17 | tunables |
| `setBlurb` | 17 | the Lab: a container for unfinished lenses |
| `SERVICES` | 16 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `CELLS` | 13 | tunables |
| `lrtFuture` | 11 | the Lab: a container for unfinished lenses |
| `quantile` | 10 | the Lab: a container for unfinished lenses |
| `ratioDenom` | 9 | services lens views (SPEC_services.md display architecture) |
| `ratioScale` | 9 | geographic reference layers (all views) |
| `deviationStats` | 9 | the same doubt, at 100 m |

**Section self-containment** — share of each section's outgoing edges that stay inside it. Low means a module cut on this banner would mostly import its neighbours.

| section | edges | self-contained |
|---|---|---|
| the Lab: a container for unfinished lenses | 150 | 64% |
| permitted height (T-123 step 3; DECISIONS 2026-12-01) | 21 | 57% |
| tunables | 16 | 56% |
| Infill lens (SPEC_development.md Lens B) | 27 | 52% |
| uses view (use-mix, 2026-07-03) | 4 | 50% |
| change lens: how each hood's share of the assessment base moved | 16 | 44% |
| base map (no basemap tiles for v1 — just a dark backdrop) | 5 | 40% |
| Development 100 m detail grid (layers-panel toggle, 2026-07-15) | 10 | 40% |
| neighbourhood search | 11 | 36% |
| geographic reference layers (all views) | 102 | 35% |
| loading overlay | 56 | 34% |
| deviation lens: revenue per developed acre against peer average | 6 | 33% |
| Development history: new supply per year | 114 | 31% |
| Money's revenue panel: where a hood's levy comes from | 36 | 31% |
| the same doubt, at 100 m | 95 | 28% |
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
| `#about-modelled` | 659 |
| `#about-budget` | 669 |
| `#about-budget-lead` | 671 |
| `#about-budget-rows` | 672 |
| `#about-budget-note` | 673 |
| `#about-split` | 678 |
| `#about-split-lead` | 680 |
| `#about-split-class` | 681 |
| `#about-split-zone` | 683 |
| `#about-split-note` | 684 |
| `#about-updated` | 696 |
| `#botleft` | 700 |
| `#compass` | 701 |
| `#rot-ccw` | 702 |
| `#tonorth` | 709 |
| `#needle` | 711 |
| `#rot-cw` | 716 |
| `#viewbtns` | 724 |
| `#recenter` | 726 |
| `#center2d` | 727 |
| `#legend` | 729 |
| `#legend-label` | 730 |
| `#legend-min` | 732 |
| `#legend-max` | 732 |
| `#legend-cats` | 734 |
| `#revmix` | 6223 |
| `#svccost` | 6329 |
