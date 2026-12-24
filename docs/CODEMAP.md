# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,700-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (380 indexed)

Grouped by the file's own `// --- section ---` banners, in file order.

### tunables

| symbol | lines | what it does |
|---|---|---|
| `THEMED` | 778–780 | Colours that depend on the backdrop, one value per theme (docs/UI.md → |
| `themed` | 781–785 | Throws on a missing or mis-sized light value: deck draws `undefined` |
| `tc` | 786–791 |  |
| `CENTER` | 792–796 |  |
| `HOME` | 797–797 | The default framing — single source for the map constructor and the two |
| `HOME_2D` | 798–811 |  |
| `WINDOWS` | 812–837 | Every user-facing year range on the page derives from this block — lens |
| `CELLS` | 838–847 | Grid cell edges, in metres — the same pinning problem as WINDOWS, so the |
| `glassCellLabel` | 848–852 | Prose that describes the grid ON SCREEN, as opposed to naming a button. |
| `TOKENS` | 853–928 | Static tooltips carry {{key}} placeholders so the markup stays readable |
| `money0` | 929–931 | Per-metric display config. The clamp (colour saturation) sits at the same |
| `fmtMoney` | 932–933 |  |
| `METRICS` | 934–1055 |  |

### services lens views (SPEC_services.md display architecture)

| symbol | lines | what it does |
|---|---|---|
| `RATIO_DENOMS` | 1056–1089 | Ratio view: revenue_per_acre / <service per acre> — the acres cancel, |
| `ratioDenom` | 1090–1093 |  |
| `setAsideText` | 1094–1095 | The hover's reason a hood is grey (COPY_DECISIONS J2). The share covers |
| `ratioOf` | 1096–1096 |  |
| `ratioKept` | 1097–1118 |  |

### uses view (use-mix, 2026-07-03)

| symbol | lines | what it does |
|---|---|---|
| `USE_CATEGORIES` | 1119–1131 | uses view (use-mix, 2026-07-03) |
| `USE_BY_KEY` | 1132–1159 |  |
| `dominantUse` | 1160–1201 | Largest composition share wins (ties: first in USE_CATEGORIES order). |

### services view (SPEC_services.md UI generalization, 2026-07-05)

| symbol | lines | what it does |
|---|---|---|
| `SERVICES` | 1202–1352 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `VIEWS` | 1353–1456 | Per-view chrome. money's title/blurb stay metric-driven (METRICS). |

### the Lab: a container for unfinished lenses

| symbol | lines | what it does |
|---|---|---|
| `LAB_EXPERIMENTS` | 1457–1461 | the Lab: a container for unfinished lenses |
| `inLab` | 1462–1463 |  |
| `DEVIATION_TITLES` | 1464–1468 |  |
| `deviationTitle` | 1469–1474 |  |
| `deviationKind` | 1475–1475 | "Peers", not "the Citywide Average", on the two split cuts: they are |
| `deviationPeers` | 1476–1483 |  |
| `changeBlurb` | 1484–1501 | Change-lens blurb (COPY_DECISIONS BC1, B8 shape). It follows the window |
| `glassLead` | 1502–1514 | Grid blurb (COPY_DECISIONS BG1, B8 shape). Names the metric (B6) and the |
| `glassInstBlurb` | 1515–1531 | The azure cells need a sentence for the same reason the Lab's outlined |
| `ratioInstBlurb` | 1532–1540 | Ratio's azure needs the same sentence as Glass's, for the same reason |
| `ratioBlurb` | 1541–1549 | Ratio blurb (COPY_DECISIONS BR1, B8 shape): the denominator's P1, a |
| `amenityWhichPhrase` | 1550–1553 | Phrase it as what KEEPS the highlight. The negative form does not |
| `glassBlurb` | 1554–1560 |  |
| `infillAmenityBlurb` | 1561–1576 | Infill's amenity overlay carries no colour of its own to defend — the |
| `heightBlurb` | 1577–1592 | Uses blurb: the base zoning caveat, plus the height sentence while the |
| `floorAreaBlurb` | 1593–1604 | Permitted floor area blurb, B8 shape (COPY_DECISIONS BF1). Same P3 as |
| `roomBlurb` | 1605–1614 | Room to build blurb (COPY_DECISIONS BRB1, plan locked S278). Same P3 as |
| `usesBlurb` | 1615–1626 |  |
| `devTitle` | 1627–1632 | Development blurb, in the COPY_DECISIONS B8 shape (BD1): what the lens |
| `devBlurb` | 1633–1695 |  |
| `setBlurb` | 1696–1710 | Blurb markup (COPY_DECISIONS B8): a blank line starts a new paragraph and |
| `currentBlurb` | 1711–1727 | The active view's blurb. Read by applyView and by the camera's 2D/3D flip |
| `withColourClause` | 1728–1745 | The money/glass blurbs describe the colour transform in prose ("colour is |
| `GRID_URLS` | 1746–1752 | Glass view's spike layer: pipeline-binned 100 m cells (export_value_grid |
| `gridDetailButton` | 1753–1766 | The Detail button that selects a resolution, for the busy state in |
| `gridBytes` | 1767–1767 | Transfer size of a lazy grid, read from the network rather than written |
| `gridSize` | 1768–1782 |  |
| `fmtMB` | 1783–1793 |  |
| `showGridBusy` | 1794–1818 | The in-button sweep says WHICH control is busy; this says THAT the app is |
| `hideGridBusy` | 1819–1835 |  |
| `loadGridData` | 1836–1913 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `ensureGridData` | 1914–1967 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `warmGrid` | 1968–1992 | Speculative warm of a resolution the reader has not committed to. Silent |
| `state` | 1993–2034 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 2035–2035 |  |
| `gridFetches` | 2036–2064 |  |
| `RAMPS` | 2065–2117 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2118–2152 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2153–2166 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2167–2179 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2180–2180 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2181–2187 |  |
| `AMENITY_BANDS` | 2188–2193 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2194–2194 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2195–2199 |  |
| `lrtFuture` | 2200–2201 | The LRT bands read the open-stations column unless this view's |
| `amenityCol` | 2202–2205 |  |
| `amenityOfferable` | 2206–2208 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2209–2211 |  |
| `amenityActive` | 2212–2215 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2216–2223 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2224–2229 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2230–2248 |  |
| `gridScale` | 2249–2269 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2270–2276 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2277–2288 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2289–2291 |  |
| `quantile` | 2292–2306 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2307–2341 |  |
| `moneyBlurb` | 2342–2353 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2354–2366 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2367–2441 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2442–2442 |  |
| `gridName` | 2443–2456 |  |
| `paintBackdrop` | 2457–2494 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2495–2495 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2496–2520 |  |
| `failLoading` | 2521–2534 |  |
| `hideLoading` | 2535–2590 |  |
| `topRings` | 2591–2607 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2608–2634 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2635–2635 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2636–2648 |  |
| `svcT` | 2649–2657 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2658–2671 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2672–2672 |  |
| `fmtFire` | 2673–2674 |  |
| `fmtTransit` | 2675–2676 |  |
| `fmtBike` | 2677–2689 |  |
| `fmtRoadM` | 2690–2703 |  |
| `fmtResShare` | 2704–2706 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2707–2712 |  |
| `fmtRoadsCost` | 2713–2717 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2718–2719 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2720–2721 |  |
| `fmtBikeCost` | 2722–2733 |  |
| `servicePlaneLayer` | 2734–2767 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2768–2777 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2778–2783 |  |
| `DEV_IND_TOTAL` | 2784–2786 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2787–2792 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2793–2797 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2798–2803 |  |
| `devGridOfferable` | 2804–2805 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2806–2806 |  |
| `devCol` | 2807–2807 |  |
| `_devScale` | 2808–2808 |  |
| `devScale` | 2809–2815 |  |
| `devT` | 2816–2819 |  |
| `developmentPlaneLayer` | 2820–2837 |  |
| `fmtDev` | 2838–2861 |  |

### the 100 m grids' lattice (T-129)

| symbol | lines | what it does |
|---|---|---|
| `gridLattice` | 2862–2880 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2881–2886 |  |
| `DEV_GRID_IND_N` | 2887–2887 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2888–2890 |  |
| `devGridScale` | 2891–2917 |  |
| `devGridLayer` | 2918–2966 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2967–2968 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2969–2976 |  |
| `_infillStats` | 2977–2977 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2978–2995 |  |
| `_infillRaw` | 2996–2998 |  |
| `infillScore` | 2999–3014 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 3015–3016 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 3017–3037 |  |
| `infillColorAt` | 3038–3042 |  |
| `infillPlaneLayer` | 3043–3065 |  |
| `fmtFar` | 3066–3076 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 3077–3098 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 3099–3100 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 3101–3101 |  |
| `heightClass` | 3102–3105 |  |
| `HEIGHT_CLASS_LABELS` | 3106–3116 |  |
| `heightKnown` | 3117–3120 |  |
| `heightColor` | 3121–3130 |  |
| `FAR_STEPS` | 3131–3131 | Permitted floor area (T-123 P3): the same six-class machinery on FAR. |
| `farClass` | 3132–3135 |  |
| `FAR_CLASS_LABELS` | 3136–3136 |  |
| `farKnown` | 3137–3140 |  |
| `farColor` | 3141–3144 |  |
| `fmtFloorArea` | 3145–3148 | Floor area as the reader reads it: a multiple of the lot, FAR in brackets. |
| `ROOM_STEPS` | 3149–3149 | Room to build (T-123 P4, DECISIONS 2026-12-03): built_far_known as a |
| `roomPct` | 3150–3150 |  |
| `roomClass` | 3151–3154 |  |
| `ROOM_CLASS_LABELS` | 3155–3158 |  |
| `roomKnown` | 3159–3160 | Grey on floor area's rule, and on a null built_far_known: no known point |
| `roomColor` | 3161–3163 |  |
| `scaleLens` | 3164–3166 | Which column the one `height` view colours. A lens whose columns the file |
| `floorAreaLens` | 3167–3167 |  |
| `roomLens` | 3168–3168 |  |
| `SCALE_TITLES` | 3169–3176 |  |
| `heightCells` | 3177–3182 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3183–3244 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3245–3252 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3253–3267 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3268–3288 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3289–3289 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3290–3304 |  |
| `chgT` | 3305–3314 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3315–3345 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3346–3434 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3435–3442 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3443–3443 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3444–3451 |  |
| `deviationRate` | 3452–3504 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3505–3509 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3510–3512 |  |
| `exemptCutWord` | 3513–3544 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3545–3551 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3552–3563 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3564–3567 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3568–3572 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3573–3583 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3584–3599 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3600–3631 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3632–3709 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3710–3714 |  |
| `bandHover` | 3715–3723 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3724–3827 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3828–3832 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3833–3834 |  |
| `glassInstCells` | 3835–3842 |  |
| `glassInstCount` | 3843–3844 |  |
| `glassInstBandLayers` | 3845–3885 |  |
| `ratioInstBandLayers` | 3886–3913 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3914–3926 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3927–3928 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3929–3930 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3931–3931 |  |
| `deviationStats` | 3932–3976 |  |
| `deviationOf` | 3977–3978 |  |
| `deviationT` | 3979–3989 |  |
| `fmtDeviation` | 3990–4011 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 4012–4055 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 4056–4142 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 4143–4167 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4168–4188 |  |
| `ensureFireStations` | 4189–4205 |  |
| `transitStationsLayer` | 4206–4223 |  |
| `ensureTransitStations` | 4224–4240 |  |
| `lrtLinesLayer` | 4241–4257 |  |
| `ensureLrtLines` | 4258–4287 |  |
| `LRT_LINE_NAMES` | 4288–4288 | The City's own line colours (edmonton.ca/ets/lrt-station-locations, |
| `LRT_LINE_COLORS` | 4289–4294 |  |
| `LRT_FUTURE_COLORS` | 4295–4299 | 55% of the way to white: "a whole other colour, kept quite light" (Peter, S287). |
| `LRT_TRACK_COLORS` | 4300–4305 |  |
| `lrtStationColor` | 4306–4310 | The ring colour for a station row [lon, lat, name, lines]. |
| `lrtRingsDrawn` | 4311–4312 |  |
| `lrtRingsOn` | 4313–4313 |  |
| `lrtStationRingLayers` | 4314–4353 |  |
| `lrtTrackLayer` | 4354–4379 |  |
| `lrtLegendRow` | 4380–4384 | The legend row naming the ring colours, while the rings show: no keys |
| `ensureLrtStations` | 4385–4401 |  |
| `bikeLinesLayer` | 4402–4418 |  |
| `ensureBikeLines` | 4419–4505 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4506–4533 |  |
| `referenceUnderLayers` | 4534–4568 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4569–4585 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4586–4605 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4606–4620 |  |
| `servicesBlurb` | 4621–4632 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4633–4669 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4670–4680 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4681–4732 |  |
| `REF_TIERS` | 4733–4754 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4755–4766 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4767–4791 |  |
| `labelPool` | 4792–4799 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4800–4854 |  |
| `CHROME_IDS` | 4855–4859 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4860–4878 |  |
| `visibleLabels` | 4879–4948 |  |
| `labelLayer` | 4949–5004 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 5005–5045 |  |
| `_ratioScales` | 5046–5046 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 5047–5062 |  |
| `ratioT` | 5063–5089 |  |
| `zMatrix` | 5090–5090 |  |
| `squashLayer` | 5091–5101 |  |
| `buildLayers` | 5102–5126 |  |
| `flattenDuringEase` | 5127–5151 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 5152–5489 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5490–5519 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5520–5529 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5530–5532 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5533–5564 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5565–5571 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5572–5579 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5580–5584 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5585–5595 |  |
| `revenueLens` | 5596–5597 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5598–5630 |  |
| `SVC_COST_BASES` | 5631–5648 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5649–5657 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5658–5667 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5668–5670 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5671–5677 |  |
| `svcRank` | 5678–5682 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5683–5689 |  |
| `svcDriverReading` | 5690–5710 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5711–5711 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5712–5715 |  |
| `servicePanelFor` | 5716–5720 |  |
| `ratioPanelFor` | 5721–5746 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5747–5751 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5752–5769 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5770–5801 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5802–5807 |  |
| `sparklineSvg` | 5808–5823 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5824–5883 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5884–5889 | Development history: new supply per year |
| `devHistKey` | 5890–5899 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5900–5904 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5905–5905 |  |
| `devHistVerb` | 5906–5911 |  |
| `devHistoryFor` | 5912–5950 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5951–5970 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5971–5990 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5991–6026 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 6027–6029 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 6030–6093 |  |
| `syncTemporalPos` | 6094–6148 |  |
| `syncControlsTop` | 6149–6166 |  |
| `openTemporal` | 6167–6204 |  |
| `renderRevenueMix` | 6205–6279 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6280–6364 |  |
| `renderServiceCost` | 6365–6422 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6423–6426 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6427–6477 |  |
| `syncPinnedPanel` | 6478–6511 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6512–6527 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6528–6545 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6546–6593 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6594–6599 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6600–6647 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6648–6664 |  |
| `temporalClick` | 6665–6719 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6720–6727 | neighbourhood search |
| `searchMatches` | 6728–6742 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6743–6771 |  |
| `openSearch` | 6772–6784 |  |
| `closeSearch` | 6785–6803 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6804–6816 |  |
| `closeGuide` | 6817–6824 |  |
| `maybeAutoGuide` | 6825–6841 |  |
| `flyToHood` | 6842–6861 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6862–6880 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6881–6949 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6950–7330 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7331–7357 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7358–7384 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7385–7409 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7410–7501 |  |
| `REV_CUTS` | 7502–7502 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7503–7521 |  |
| `syncMetricButtons` | 7522–7545 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7546–7552 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7553–7566 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7567–7599 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7600–7604 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7605–7654 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7655–7697 |  |
| `toggleBudgetPanel` | 7698–7723 |  |
| `syncMillRates` | 7724–7757 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7758–7778 |  |
| `applyColorAdjust` | 7779–7799 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7800–7812 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7813–7827 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7828–7845 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7846–7862 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7863–7884 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7885–7901 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7902–8159 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 8160–8176 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 8177–8199 |  |
| `syncThemeChrome` | 8200–8210 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 8211–8226 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8227–8235 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8236–8246 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8247–8260 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8261–8281 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8282–8306 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8307–8315 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8316–8382 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8383–8388 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8389–8410 |  |
| `applyMoneyDetail` | 8411–8435 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8436–8447 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8448–8455 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8456–8474 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8475–8488 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8489–8504 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8505–8521 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8522–8535 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8536–8546 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8547–8792 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8793–8802 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8803–8816 |  |
| `applySvcDriver` | 8817–8849 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8850–8852 |  |
| `urlHash` | 8853–8901 |  |
| `shareLink` | 8902–8910 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8911–8922 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8923–8929 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8930–9018 |  |
| `restoreFromHash` | 9019–9037 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 9038–9700 | Everything that needs the map surface: fetch the data, mount the deck.gl |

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
| `#about-lot-acres` | 626 |
| `#about-modelled-roads` | 637 |
| `#about-modelled` | 660 |
| `#about-budget` | 670 |
| `#about-budget-lead` | 672 |
| `#about-budget-rows` | 673 |
| `#about-budget-note` | 674 |
| `#about-split` | 679 |
| `#about-split-lead` | 681 |
| `#about-split-class` | 682 |
| `#about-split-zone` | 684 |
| `#about-split-note` | 685 |
| `#about-updated` | 697 |
| `#botleft` | 701 |
| `#compass` | 702 |
| `#rot-ccw` | 703 |
| `#tonorth` | 710 |
| `#needle` | 712 |
| `#rot-cw` | 717 |
| `#viewbtns` | 725 |
| `#recenter` | 727 |
| `#center2d` | 728 |
| `#legend` | 730 |
| `#legend-label` | 731 |
| `#legend-min` | 733 |
| `#legend-max` | 733 |
| `#legend-cats` | 735 |
| `#revmix` | 6224 |
| `#svccost` | 6330 |
