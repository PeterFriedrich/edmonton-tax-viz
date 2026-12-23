# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,689-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (379 indexed)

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
| `ratioDenom` | 1089–1089 |  |
| `ratioOf` | 1090–1090 |  |
| `ratioKept` | 1091–1112 |  |

### uses view (use-mix, 2026-07-03)

| symbol | lines | what it does |
|---|---|---|
| `USE_CATEGORIES` | 1113–1125 | uses view (use-mix, 2026-07-03) |
| `USE_BY_KEY` | 1126–1153 |  |
| `dominantUse` | 1154–1195 | Largest composition share wins (ties: first in USE_CATEGORIES order). |

### services view (SPEC_services.md UI generalization, 2026-07-05)

| symbol | lines | what it does |
|---|---|---|
| `SERVICES` | 1196–1346 | services view (SPEC_services.md UI generalization, 2026-07-05) |
| `VIEWS` | 1347–1450 | Per-view chrome. money's title/blurb stay metric-driven (METRICS). |

### the Lab: a container for unfinished lenses

| symbol | lines | what it does |
|---|---|---|
| `LAB_EXPERIMENTS` | 1451–1455 | the Lab: a container for unfinished lenses |
| `inLab` | 1456–1457 |  |
| `DEVIATION_TITLES` | 1458–1462 |  |
| `deviationTitle` | 1463–1468 |  |
| `deviationKind` | 1469–1469 | "Peers", not "the Citywide Average", on the two split cuts: they are |
| `deviationPeers` | 1470–1477 |  |
| `changeBlurb` | 1478–1495 | Change-lens blurb (COPY_DECISIONS BC1, B8 shape). It follows the window |
| `glassLead` | 1496–1508 | Grid blurb (COPY_DECISIONS BG1, B8 shape). Names the metric (B6) and the |
| `glassInstBlurb` | 1509–1525 | The azure cells need a sentence for the same reason the Lab's outlined |
| `ratioInstBlurb` | 1526–1534 | Ratio's azure needs the same sentence as Glass's, for the same reason |
| `ratioBlurb` | 1535–1543 | Ratio blurb (COPY_DECISIONS BR1, B8 shape): the denominator's P1, a |
| `amenityWhichPhrase` | 1544–1547 | Phrase it as what KEEPS the highlight. The negative form does not |
| `glassBlurb` | 1548–1554 |  |
| `infillAmenityBlurb` | 1555–1570 | Infill's amenity overlay carries no colour of its own to defend — the |
| `heightBlurb` | 1571–1586 | Uses blurb: the base zoning caveat, plus the height sentence while the |
| `floorAreaBlurb` | 1587–1598 | Permitted floor area blurb, B8 shape (COPY_DECISIONS BF1). Same P3 as |
| `roomBlurb` | 1599–1608 | Room to build blurb (COPY_DECISIONS BRB1, plan locked S278). Same P3 as |
| `usesBlurb` | 1609–1620 |  |
| `devTitle` | 1621–1626 | Development blurb, in the COPY_DECISIONS B8 shape (BD1): what the lens |
| `devBlurb` | 1627–1688 |  |
| `setBlurb` | 1689–1703 | Blurb markup (COPY_DECISIONS B8): a blank line starts a new paragraph and |
| `currentBlurb` | 1704–1720 | The active view's blurb. Read by applyView and by the camera's 2D/3D flip |
| `withColourClause` | 1721–1738 | The money/glass blurbs describe the colour transform in prose ("colour is |
| `GRID_URLS` | 1739–1745 | Glass view's spike layer: pipeline-binned 100 m cells (export_value_grid |
| `gridDetailButton` | 1746–1759 | The Detail button that selects a resolution, for the busy state in |
| `gridBytes` | 1760–1760 | Transfer size of a lazy grid, read from the network rather than written |
| `gridSize` | 1761–1775 |  |
| `fmtMB` | 1776–1786 |  |
| `showGridBusy` | 1787–1811 | The in-button sweep says WHICH control is busy; this says THAT the app is |
| `hideGridBusy` | 1812–1828 |  |
| `loadGridData` | 1829–1906 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `ensureGridData` | 1907–1960 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `warmGrid` | 1961–1985 | Speculative warm of a resolution the reader has not committed to. Silent |
| `state` | 1986–2027 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 2028–2028 |  |
| `gridFetches` | 2029–2057 |  |
| `RAMPS` | 2058–2110 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2111–2145 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2146–2159 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2160–2172 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2173–2173 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2174–2180 |  |
| `AMENITY_BANDS` | 2181–2186 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2187–2187 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2188–2192 |  |
| `lrtFuture` | 2193–2194 | The LRT bands read the open-stations column unless this view's |
| `amenityCol` | 2195–2198 |  |
| `amenityOfferable` | 2199–2201 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2202–2204 |  |
| `amenityActive` | 2205–2208 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2209–2216 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2217–2222 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2223–2241 |  |
| `gridScale` | 2242–2262 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2263–2269 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2270–2281 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2282–2284 |  |
| `quantile` | 2285–2299 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2300–2334 |  |
| `moneyBlurb` | 2335–2346 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2347–2359 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2360–2434 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2435–2435 |  |
| `gridName` | 2436–2449 |  |
| `paintBackdrop` | 2450–2487 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2488–2488 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2489–2513 |  |
| `failLoading` | 2514–2527 |  |
| `hideLoading` | 2528–2583 |  |
| `topRings` | 2584–2600 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2601–2627 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2628–2628 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2629–2641 |  |
| `svcT` | 2642–2650 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2651–2664 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2665–2665 |  |
| `fmtFire` | 2666–2667 |  |
| `fmtTransit` | 2668–2669 |  |
| `fmtBike` | 2670–2682 |  |
| `fmtRoadM` | 2683–2696 |  |
| `fmtResShare` | 2697–2699 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2700–2705 |  |
| `fmtRoadsCost` | 2706–2710 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2711–2712 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2713–2714 |  |
| `fmtBikeCost` | 2715–2726 |  |
| `servicePlaneLayer` | 2727–2760 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2761–2770 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2771–2776 |  |
| `DEV_IND_TOTAL` | 2777–2779 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2780–2785 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2786–2790 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2791–2796 |  |
| `devGridOfferable` | 2797–2798 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2799–2799 |  |
| `devCol` | 2800–2800 |  |
| `_devScale` | 2801–2801 |  |
| `devScale` | 2802–2808 |  |
| `devT` | 2809–2812 |  |
| `developmentPlaneLayer` | 2813–2830 |  |
| `fmtDev` | 2831–2854 |  |

### the 100 m grids' lattice (T-129)

| symbol | lines | what it does |
|---|---|---|
| `gridLattice` | 2855–2873 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2874–2879 |  |
| `DEV_GRID_IND_N` | 2880–2880 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2881–2883 |  |
| `devGridScale` | 2884–2910 |  |
| `devGridLayer` | 2911–2959 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2960–2961 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2962–2969 |  |
| `_infillStats` | 2970–2970 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2971–2988 |  |
| `_infillRaw` | 2989–2991 |  |
| `infillScore` | 2992–3007 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 3008–3009 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 3010–3030 |  |
| `infillColorAt` | 3031–3035 |  |
| `infillPlaneLayer` | 3036–3058 |  |
| `fmtFar` | 3059–3069 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 3070–3091 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 3092–3093 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 3094–3094 |  |
| `heightClass` | 3095–3098 |  |
| `HEIGHT_CLASS_LABELS` | 3099–3109 |  |
| `heightKnown` | 3110–3113 |  |
| `heightColor` | 3114–3123 |  |
| `FAR_STEPS` | 3124–3124 | Permitted floor area (T-123 P3): the same six-class machinery on FAR. |
| `farClass` | 3125–3128 |  |
| `FAR_CLASS_LABELS` | 3129–3129 |  |
| `farKnown` | 3130–3133 |  |
| `farColor` | 3134–3137 |  |
| `fmtFloorArea` | 3138–3141 | Floor area as the reader reads it: a multiple of the lot, FAR in brackets. |
| `ROOM_STEPS` | 3142–3142 | Room to build (T-123 P4, DECISIONS 2026-12-03): built_far_known as a |
| `roomPct` | 3143–3143 |  |
| `roomClass` | 3144–3147 |  |
| `ROOM_CLASS_LABELS` | 3148–3151 |  |
| `roomKnown` | 3152–3153 | Grey on floor area's rule, and on a null built_far_known: no known point |
| `roomColor` | 3154–3156 |  |
| `scaleLens` | 3157–3159 | Which column the one `height` view colours. A lens whose columns the file |
| `floorAreaLens` | 3160–3160 |  |
| `roomLens` | 3161–3161 |  |
| `SCALE_TITLES` | 3162–3169 |  |
| `heightCells` | 3170–3175 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3176–3237 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3238–3245 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3246–3260 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3261–3281 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3282–3282 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3283–3297 |  |
| `chgT` | 3298–3307 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3308–3338 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3339–3427 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3428–3435 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3436–3436 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3437–3444 |  |
| `deviationRate` | 3445–3497 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3498–3502 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3503–3505 |  |
| `exemptCutWord` | 3506–3537 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3538–3544 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3545–3556 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3557–3560 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3561–3565 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3566–3576 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3577–3592 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3593–3624 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3625–3702 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3703–3707 |  |
| `bandHover` | 3708–3716 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3717–3820 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3821–3825 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3826–3827 |  |
| `glassInstCells` | 3828–3835 |  |
| `glassInstCount` | 3836–3837 |  |
| `glassInstBandLayers` | 3838–3878 |  |
| `ratioInstBandLayers` | 3879–3906 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3907–3919 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3920–3921 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3922–3923 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3924–3924 |  |
| `deviationStats` | 3925–3969 |  |
| `deviationOf` | 3970–3971 |  |
| `deviationT` | 3972–3982 |  |
| `fmtDeviation` | 3983–4004 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 4005–4048 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 4049–4135 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 4136–4160 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4161–4181 |  |
| `ensureFireStations` | 4182–4198 |  |
| `transitStationsLayer` | 4199–4216 |  |
| `ensureTransitStations` | 4217–4233 |  |
| `lrtLinesLayer` | 4234–4250 |  |
| `ensureLrtLines` | 4251–4280 |  |
| `LRT_LINE_NAMES` | 4281–4281 | The City's own line colours (edmonton.ca/ets/lrt-station-locations, |
| `LRT_LINE_COLORS` | 4282–4287 |  |
| `LRT_FUTURE_COLORS` | 4288–4292 | 55% of the way to white: "a whole other colour, kept quite light" (Peter, S287). |
| `LRT_TRACK_COLORS` | 4293–4298 |  |
| `lrtStationColor` | 4299–4303 | The ring colour for a station row [lon, lat, name, lines]. |
| `lrtRingsDrawn` | 4304–4305 |  |
| `lrtRingsOn` | 4306–4306 |  |
| `lrtStationRingLayers` | 4307–4346 |  |
| `lrtTrackLayer` | 4347–4372 |  |
| `lrtLegendRow` | 4373–4377 | The legend row naming the ring colours, while the rings show: no keys |
| `ensureLrtStations` | 4378–4394 |  |
| `bikeLinesLayer` | 4395–4411 |  |
| `ensureBikeLines` | 4412–4498 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4499–4526 |  |
| `referenceUnderLayers` | 4527–4561 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4562–4578 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4579–4598 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4599–4613 |  |
| `servicesBlurb` | 4614–4625 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4626–4662 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4663–4673 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4674–4725 |  |
| `REF_TIERS` | 4726–4747 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4748–4759 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4760–4784 |  |
| `labelPool` | 4785–4792 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4793–4847 |  |
| `CHROME_IDS` | 4848–4852 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4853–4871 |  |
| `visibleLabels` | 4872–4941 |  |
| `labelLayer` | 4942–4997 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4998–5038 |  |
| `_ratioScales` | 5039–5039 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 5040–5055 |  |
| `ratioT` | 5056–5082 |  |
| `zMatrix` | 5083–5083 |  |
| `squashLayer` | 5084–5094 |  |
| `buildLayers` | 5095–5119 |  |
| `flattenDuringEase` | 5120–5144 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 5145–5482 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5483–5512 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5513–5522 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5523–5525 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5526–5557 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5558–5564 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5565–5572 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5573–5577 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5578–5588 |  |
| `revenueLens` | 5589–5590 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5591–5623 |  |
| `SVC_COST_BASES` | 5624–5641 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5642–5650 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5651–5660 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5661–5663 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5664–5670 |  |
| `svcRank` | 5671–5675 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5676–5682 |  |
| `svcDriverReading` | 5683–5703 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5704–5704 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5705–5708 |  |
| `servicePanelFor` | 5709–5713 |  |
| `ratioPanelFor` | 5714–5739 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5740–5744 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5745–5762 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5763–5794 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5795–5800 |  |
| `sparklineSvg` | 5801–5816 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5817–5876 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5877–5882 | Development history: new supply per year |
| `devHistKey` | 5883–5892 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5893–5897 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5898–5898 |  |
| `devHistVerb` | 5899–5904 |  |
| `devHistoryFor` | 5905–5943 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5944–5963 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5964–5983 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5984–6019 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 6020–6022 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 6023–6086 |  |
| `syncTemporalPos` | 6087–6141 |  |
| `syncControlsTop` | 6142–6159 |  |
| `openTemporal` | 6160–6197 |  |
| `renderRevenueMix` | 6198–6272 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6273–6357 |  |
| `renderServiceCost` | 6358–6415 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6416–6419 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6420–6470 |  |
| `syncPinnedPanel` | 6471–6504 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6505–6520 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6521–6538 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6539–6586 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6587–6592 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6593–6640 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6641–6657 |  |
| `temporalClick` | 6658–6712 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6713–6720 | neighbourhood search |
| `searchMatches` | 6721–6735 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6736–6764 |  |
| `openSearch` | 6765–6777 |  |
| `closeSearch` | 6778–6796 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6797–6809 |  |
| `closeGuide` | 6810–6817 |  |
| `maybeAutoGuide` | 6818–6834 |  |
| `flyToHood` | 6835–6854 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6855–6873 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6874–6942 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6943–7325 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7326–7352 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7353–7379 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7380–7404 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7405–7496 |  |
| `REV_CUTS` | 7497–7497 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7498–7516 |  |
| `syncMetricButtons` | 7517–7540 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7541–7547 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7548–7561 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7562–7594 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7595–7599 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7600–7649 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7650–7692 |  |
| `toggleBudgetPanel` | 7693–7718 |  |
| `syncMillRates` | 7719–7752 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7753–7773 |  |
| `applyColorAdjust` | 7774–7794 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7795–7807 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7808–7822 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7823–7840 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7841–7857 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7858–7879 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7880–7896 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7897–8154 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 8155–8171 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 8172–8194 |  |
| `syncThemeChrome` | 8195–8205 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 8206–8221 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8222–8230 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8231–8241 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8242–8255 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8256–8276 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8277–8301 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8302–8310 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8311–8377 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8378–8383 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8384–8405 |  |
| `applyMoneyDetail` | 8406–8430 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8431–8442 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8443–8450 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8451–8469 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8470–8483 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8484–8499 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8500–8516 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8517–8530 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8531–8541 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8542–8787 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8788–8797 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8798–8811 |  |
| `applySvcDriver` | 8812–8844 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8845–8847 |  |
| `urlHash` | 8848–8896 |  |
| `shareLink` | 8897–8905 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8906–8917 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8918–8924 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8925–9013 |  |
| `restoreFromHash` | 9014–9032 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 9033–9689 | Everything that needs the map surface: fetch the data, mount the deck.gl |

## Dependency graph (1246 edges)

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
| `#revmix` | 6217 |
| `#svccost` | 6323 |
