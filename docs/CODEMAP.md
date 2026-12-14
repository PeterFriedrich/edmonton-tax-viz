# CODEMAP — `web/index.html`

**Generated — do not hand-edit.** `python tools/codemap.py`

`web/index.html` is a single ~9,690-line file holding the whole front end. This is the lookup table for it: jump to a symbol's range instead of scanning. **Line numbers go stale on the next edit — regenerate rather than citing them.** Prose should still name symbols, not lines.

## Symbols (379 indexed)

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
| `showGridBusy` | 1786–1810 | The in-button sweep says WHICH control is busy; this says THAT the app is |
| `hideGridBusy` | 1811–1827 |  |
| `loadGridData` | 1828–1905 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `ensureGridData` | 1906–1959 | Infill reads the grid too (amenity bands), but it is not in Money's Detail |
| `warmGrid` | 1960–1984 | Speculative warm of a resolution the reader has not committed to. Silent |
| `state` | 1985–2026 | Active metric defaults to revenue (matches the static HTML chrome above). |
| `gridStore` | 2027–2027 |  |
| `gridFetches` | 2028–2056 |  |
| `RAMPS` | 2057–2109 | Three neutral, luminance-sequential ramps to compare: dark = low, bright = |
| `THEME_RAMPS` | 2110–2144 | The ramps for a light backdrop, per theme (docs/UI.md → Light mode, phase |
| `activeRamp` | 2145–2158 | The ramp actually drawn: the palette choice under the current theme. |
| `rampSetAside` | 2159–2171 | The set-aside colour beside a RAMP-coloured surface. Only where the |
| `lotKey` | 2172–2172 | The metric's lot-acre column name (value_per_acre -> value_per_lot_acre). |
| `gridColKey` | 2173–2179 |  |
| `AMENITY_BANDS` | 2180–2185 | Amenity bands (SPEC_development.md "Amenity distance"). ⚠️ CONVENTIONS, |
| `AMENITY_ROWS` | 2186–2186 | Which rows each view offers (DECISIONS 2026-12-01, amending 2026-08-26's |
| `amenityOf` | 2187–2191 |  |
| `lrtFuture` | 2192–2193 | The LRT bands read the open-stations column unless this view's |
| `amenityCol` | 2194–2197 |  |
| `amenityOfferable` | 2198–2200 | Whether a row can be offered at all: this view lists it, and the column |
| `amenityOn` | 2201–2203 |  |
| `amenityActive` | 2204–2207 | Whether any band is actually filtering right now. |
| `amenityInBand` | 2208–2215 | A cell is in band when it clears EVERY active band. ⚠️ A null distance |
| `gridCellsFor` | 2216–2221 | The cells actually drawn for a column, cached so the layer's data |
| `moneyColKey` | 2222–2240 |  |
| `gridScale` | 2241–2261 | Glass grid scale anchors, per metric + denominator, computed once from |
| `scaleT` | 2262–2268 | Colour transform of the clamped ratio, per metric (FINDINGS §6.1 / §6.3): |
| `rampColorAt` | 2269–2280 | Interpolate the active ramp at t in [0,1]. |
| `colorFor` | 2281–2283 |  |
| `quantile` | 2284–2298 | Linear-interpolated quantile of a pre-sorted array. |
| `moneyScale` | 2299–2333 |  |
| `moneyBlurb` | 2334–2345 | The money blurb (COPY_DECISIONS BM1, B8 shape): the metric's own P1 under |
| `fillFor` | 2346–2358 | Per-feature fill: set-aside hoods grey, everything else the ramp colour at |
| `legendGradient` | 2359–2433 | Legend gradient for the CURRENT ramp under the CURRENT view's transform: |

### base map (no basemap tiles for v1 — just a dark backdrop)

| symbol | lines | what it does |
|---|---|---|
| `GRID_INK` | 2434–2434 |  |
| `gridName` | 2435–2448 |  |
| `paintBackdrop` | 2449–2486 | The backdrop's three MapLibre layers, after a theme or ramp change. |

### loading overlay

| symbol | lines | what it does |
|---|---|---|
| `framePainted` | 2487–2487 | Resolve-only. A failure calls failLoading() directly rather than |
| `basemapReady` | 2488–2512 |  |
| `failLoading` | 2513–2526 |  |
| `hideLoading` | 2527–2582 |  |
| `topRings` | 2583–2599 | Build the roof ring of each prism: the polygon's exterior ring lifted to |
| `roadLayers` | 2600–2626 | The roads ground layer (services + ratio views). When roads drive the |
| `_svcScales` | 2627–2627 | Per-column service scale anchors, computed once from the data (tracks |
| `svcScale` | 2628–2640 |  |
| `svcT` | 2641–2649 | Clamped ramp position for a plane-service value under its transform. |
| `fmtStorm` | 2650–2663 | All seven dollar readouts below floor through `money0` — a nonzero cost |
| `under2dp` | 2664–2664 |  |
| `fmtFire` | 2665–2666 |  |
| `fmtTransit` | 2667–2668 |  |
| `fmtBike` | 2669–2681 |  |
| `fmtRoadM` | 2682–2695 |  |
| `fmtResShare` | 2696–2698 | ⚠️ "0% of revenue is residential" reads as NOBODY LIVES HERE, and on the |
| `fmtWater` | 2699–2704 |  |
| `fmtRoadsCost` | 2705–2709 | Stage 2 operating-cost readouts. Each says "operating" in the readout |
| `fmtRoadsLife` | 2710–2711 | Same rule one step more important: this is the SAME METRES as |
| `fmtTransitCost` | 2712–2713 |  |
| `fmtBikeCost` | 2714–2725 |  |
| `servicePlaneLayer` | 2726–2759 | The shared service ground plane (services view): flat hoods coloured |
| `DEV_COLS` | 2760–2769 | Development & Infill lens A (SPEC_development.md): a flat hood plane |
| `DEV_TOTAL_COLS` | 2770–2775 |  |
| `DEV_IND_TOTAL` | 2776–2778 | Industrial permit COUNT total per window, for the tooltip (no units total). |
| `devIndustrial` | 2779–2784 | Industrial is a hood-level choropleth, and (since 2026-08-18) also has |
| `devIndCellsPresent` | 2785–2789 | Industrial detail cells exist only if the window actually has geocoded |
| `devGridActive` | 2790–2795 |  |
| `devGridOfferable` | 2796–2797 | Whether the Detail toggle + Spikes picker should be OFFERED (independent of |
| `DEV_WINDOW_LABEL` | 2798–2798 |  |
| `devCol` | 2799–2799 |  |
| `_devScale` | 2800–2800 |  |
| `devScale` | 2801–2807 |  |
| `devT` | 2808–2811 |  |
| `developmentPlaneLayer` | 2812–2829 |  |
| `fmtDev` | 2830–2853 |  |

### the 100 m grids' lattice (T-129)

| symbol | lines | what it does |
|---|---|---|
| `gridLattice` | 2854–2874 |  |

### Development 100 m detail grid (layers-panel toggle, 2026-07-15)

| symbol | lines | what it does |
|---|---|---|
| `DEV_GRID_COLS` | 2875–2880 |  |
| `DEV_GRID_IND_N` | 2881–2881 | Industrial's companion permit-count column, per window. |
| `devGridColKey` | 2882–2884 |  |
| `devGridScale` | 2885–2911 |  |
| `devGridLayer` | 2912–2960 |  |

### Infill lens (SPEC_development.md Lens B)

| symbol | lines | what it does |
|---|---|---|
| `infillIncluded` | 2961–2962 | Infill lens (SPEC_development.md Lens B) |
| `meanStd` | 2963–2970 |  |
| `_infillStats` | 2971–2971 | Cached per activity column (far stats are constant, activity stats and the |
| `infillStats` | 2972–2989 |  |
| `_infillRaw` | 2990–2992 |  |
| `infillScore` | 2993–3008 | Signed score for a hood (null when excluded), and its clamped t in [-1,1]. |
| `infillOppSuppressed` | 3009–3010 | Asymmetric residential gate (SPEC_development.md Lens B): the OPPORTUNITY |
| `infillT` | 3011–3031 |  |
| `infillColorAt` | 3032–3036 |  |
| `infillPlaneLayer` | 3037–3059 |  |
| `fmtFar` | 3060–3070 | ⚠️ NO FLOOR, DECIDED — do not "fix" this. DECISIONS.md 2026-09-20 closed |
| `amenityHighlightGridLayer` | 3071–3092 |  |

### permitted height (T-123 step 3; DECISIONS 2026-12-01)

| symbol | lines | what it does |
|---|---|---|
| `HEIGHT_STEPS` | 3093–3094 | permitted height (T-123 step 3; DECISIONS 2026-12-01) |
| `heightRampAt` | 3095–3095 |  |
| `heightClass` | 3096–3099 |  |
| `HEIGHT_CLASS_LABELS` | 3100–3110 |  |
| `heightKnown` | 3111–3114 |  |
| `heightColor` | 3115–3124 |  |
| `FAR_STEPS` | 3125–3125 | Permitted floor area (T-123 P3): the same six-class machinery on FAR. |
| `farClass` | 3126–3129 |  |
| `FAR_CLASS_LABELS` | 3130–3130 |  |
| `farKnown` | 3131–3134 |  |
| `farColor` | 3135–3138 |  |
| `fmtFloorArea` | 3139–3142 | Floor area as the reader reads it: a multiple of the lot, FAR in brackets. |
| `ROOM_STEPS` | 3143–3143 | Room to build (T-123 P4, DECISIONS 2026-12-03): built_far_known as a |
| `roomPct` | 3144–3144 |  |
| `roomClass` | 3145–3148 |  |
| `ROOM_CLASS_LABELS` | 3149–3152 |  |
| `roomKnown` | 3153–3154 | Grey on floor area's rule, and on a null built_far_known: no known point |
| `roomColor` | 3155–3157 |  |
| `scaleLens` | 3158–3160 | Which column the one `height` view colours. A lens whose columns the file |
| `floorAreaLens` | 3161–3161 |  |
| `roomLens` | 3162–3162 |  |
| `SCALE_TITLES` | 3163–3170 |  |
| `heightCells` | 3171–3176 | The cells drawn: every cell, or only those inside the LRT band. Cached per |
| `heightGridLayer` | 3177–3238 |  |

### change lens: how each hood's share of the assessment base moved

| symbol | lines | what it does |
|---|---|---|
| `CHG_WINDOWS` | 3239–3246 | change lens: how each hood's share of the assessment base moved |
| `CHG_WINDOW_LABEL` | 3247–3261 | Pinned in WINDOWS, and still deliberately NOT derived from temporal.json's |
| `changeFor` | 3262–3282 | Endpoint pair + elapsed years for one hood over the active window, or |
| `_chgStats` | 3283–3283 | Per-arm p95 clamps, cached per window. Per-arm for the same structural |
| `chgStats` | 3284–3298 |  |
| `chgT` | 3299–3308 | Clamped t in [-1,1]; null = off the scale (no baseline, or no history). |
| `fmtChg` | 3309–3339 | Two decimals: the median hood's rate is well under 1%/yr, and one decimal |
| `changePrismLayer` | 3340–3428 |  |

### deviation lens: revenue per developed acre against peer average

| symbol | lines | what it does |
|---|---|---|
| `DEVIATION_POP` | 3429–3436 | deviation lens: revenue per developed acre against peer average |
| `devAcreFrac` | 3437–3437 | Guard sf >= 1: two hoods are 100% set-aside, and both are already |
| `inDeviationPop` | 3438–3445 |  |
| `deviationRate` | 3446–3498 | The hood's own rate on the developed base. The boundary acreage cancels |

### the institutional uncertainty band

| symbol | lines | what it does |
|---|---|---|
| `EXEMPT_COL` | 3499–3503 | ⚠️ THE SHARE OF THE CUT BEING DRAWN, not of the total levy |
| `exemptFrac` | 3504–3506 |  |
| `exemptCutWord` | 3507–3538 | COPY_DECISIONS F6 (option A): the caveat names the cut its share is of. |

### two tiers, answering two different questions

| symbol | lines | what it does |
|---|---|---|
| `deviationBandRaw` | 3539–3545 | Ordered so `deviationStats` can run without touching `isUncertain` — it |
| `instShiftDeviation` | 3546–3557 | Distance between the two worlds on the LEVIED world's ramp — the one |
| `isUncertain` | 3558–3561 | ⚠️ This selection contains every band that CROSSES ZERO on today's data |
| `instCaveatOnly` | 3562–3566 | Caveat without the range: ≥25% institutional, but the two worlds draw the |
| `deviationBandedCount` | 3567–3577 | Counted out here rather than inside deviationStats, which the shift now |
| `instShiftMoney` | 3578–3593 | The same question on the Money ramp. ⚠️ FIXED TRANSFORM, deliberately NOT |
| `instBandedMoney` | 3594–3625 | Money's outlined hoods: the caveat tier, narrowed to the ones whose two |
| `instBandedRatio` | 3626–3703 | Ratio's band (Peter, 2026-09-12: the lens "doesn't line up color wise |
| `isBandLayer` | 3704–3708 |  |
| `bandHover` | 3709–3717 | ⚠️ Clones the LIVE layers instead of calling buildLayers(). A rebuild would |
| `instBandLayers` | 3718–3821 |  |

### the same doubt, at 100 m

| symbol | lines | what it does |
|---|---|---|
| `GRID_EXEMPT_COL` | 3822–3826 | ⚠️ THE RAMP FILL SURVIVES HERE, WHICH MONEY'S BAND DELIBERATELY DOES NOT |
| `gridExemptCol` | 3827–3828 |  |
| `glassInstCells` | 3829–3836 |  |
| `glassInstCount` | 3837–3838 |  |
| `glassInstBandLayers` | 3839–3879 |  |
| `ratioInstBandLayers` | 3880–3907 | Ratio's pair. ⚠️ SHAPED ON GLASS, NOT ON MONEY, because Ratio is a |
| `deviationRateExempt` | 3908–3920 | The rate with institutional revenue removed — the other coherent world. |
| `deviationBand` | 3921–3922 | Both endpoints as deviations, each against ITS OWN scenario average. |
| `deviationBandSpan` | 3923–3924 | Ordered for display, so a printed range never reads high-to-low. |
| `_devStats` | 3925–3925 |  |
| `deviationStats` | 3926–3970 |  |
| `deviationOf` | 3971–3972 |  |
| `deviationT` | 3973–3983 |  |
| `fmtDeviation` | 3984–4005 | Signed money, minus sign carried OUTSIDE the dollar sign ("−$4,120", not |
| `deviationLayer` | 4006–4049 | ⚠️ EXTRUDED, AND THE DEFICIT HALF EXTRUDES DOWNWARD. deck.gl 9.0.38 |
| `deviationBandLayers` | 4050–4136 | The two endpoints of every banded hood, as bare OUTLINES — one layer per |
| `deviationBlurb` | 4137–4161 | ⚠️ KEEP THIS SHORT. Development's and Infill's blurbs are 442px and 479px |
| `fireStationsLayer` | 4162–4182 |  |
| `ensureFireStations` | 4183–4199 |  |
| `transitStationsLayer` | 4200–4217 |  |
| `ensureTransitStations` | 4218–4234 |  |
| `lrtLinesLayer` | 4235–4251 |  |
| `ensureLrtLines` | 4252–4281 |  |
| `LRT_LINE_NAMES` | 4282–4282 | The City's own line colours (edmonton.ca/ets/lrt-station-locations, |
| `LRT_LINE_COLORS` | 4283–4288 |  |
| `LRT_FUTURE_COLORS` | 4289–4293 | 55% of the way to white: "a whole other colour, kept quite light" (Peter, S287). |
| `LRT_TRACK_COLORS` | 4294–4299 |  |
| `lrtStationColor` | 4300–4304 | The ring colour for a station row [lon, lat, name, lines]. |
| `lrtRingsDrawn` | 4305–4306 |  |
| `lrtRingsOn` | 4307–4307 |  |
| `lrtStationRingLayers` | 4308–4347 |  |
| `lrtTrackLayer` | 4348–4373 |  |
| `lrtLegendRow` | 4374–4378 | The legend row naming the ring colours, while the rings show: no keys |
| `ensureLrtStations` | 4379–4395 |  |
| `bikeLinesLayer` | 4396–4412 |  |
| `ensureBikeLines` | 4413–4499 |  |

### geographic reference layers (all views)

| symbol | lines | what it does |
|---|---|---|
| `referenceSplit` | 4500–4527 |  |
| `referenceUnderLayers` | 4528–4562 | Bottom of the stack: the water, under everything the map draws. |
| `boundaryLayer` | 4563–4579 | One constant-styled outline layer. Returns [] for an empty collection so |
| `referenceOverLayers` | 4580–4599 | Top of the stack: the highways, over the data they help locate. |
| `ensureReference` | 4600–4614 |  |
| `servicesBlurb` | 4615–4626 | Services-view blurb (COPY_DECISIONS BS1, B8 shape): the colour-driving |
| `hoodHoverLayer` | 4627–4663 | Flat invisible hood layer for the services/ratio views: keeps the hood |
| `_measureEm` | 4664–4674 | True rendered width of a name, in ems (multiply by the label size for |
| `labelAnchors` | 4675–4726 |  |
| `REF_TIERS` | 4727–4748 | Per-tier text style. `base` feeds placeSize(), which scales it with the |
| `placeSize` | 4749–4760 | `base` is the tier's full size (REF_TIERS), defaulted to PLACE_SIZE so the |
| `placeAnchors` | 4761–4785 |  |
| `labelPool` | 4786–4793 | The pool the declutterer sweeps: each class gated by its OWN toggle, so |
| `labelZ` | 4794–4848 |  |
| `CHROME_IDS` | 4849–4853 | The HTML chrome the labels have to dodge. The sweep declutters labels |
| `chromeBoxes` | 4854–4872 |  |
| `visibleLabels` | 4873–4942 |  |
| `labelLayer` | 4943–4998 | The labels layer (all views, toggled from the lens panel). Billboarded |
| `withSelectedHood` | 4999–5039 |  |
| `_ratioScales` | 5040–5040 | Ratio-view scale anchors, computed once per DENOMINATOR from its kept |
| `ratioScale` | 5041–5056 |  |
| `ratioT` | 5057–5083 |  |
| `zMatrix` | 5084–5084 |  |
| `squashLayer` | 5085–5095 |  |
| `buildLayers` | 5096–5120 |  |
| `flattenDuringEase` | 5121–5145 | Center 2D lowers the heights over the LAST QUARTER OF THE TILT instead |
| `buildViewLayers` | 5146–5483 |  |

### money view (default): the classic metric prisms

| symbol | lines | what it does |
|---|---|---|
| `esc` | 5484–5513 | Entity-escape untrusted data-derived strings before they go into the |

### temporal lens (SPEC_temporal.md phase 3)

| symbol | lines | what it does |
|---|---|---|
| `TEMPORAL_SERIES` | 5514–5523 | temporal lens (SPEC_temporal.md phase 3) |
| `fmtPct` | 5524–5526 | Two decimals, so the floor is "<0.01%" where `fmtMix`'s one decimal |
| `fmtBig` | 5527–5558 | Assessment totals run $10M-$10B across hoods, so the unit has to follow |

### Money's revenue panel: where a hood's levy comes from

| symbol | lines | what it does |
|---|---|---|
| `fmtMix` | 5559–5565 | Sub-0.1% shares print as "<0.1%", never a rounded "0.0%" — a category that |
| `fmtLevy` | 5566–5573 | ⚠️ NOT fmtBig, which is calibrated for ASSESSMENT totals ($10M-$10B) and |
| `revenueMix` | 5574–5578 | Every non-zero category, largest first. Nothing is dropped as noise here: |
| `hoodProps` | 5579–5589 |  |
| `revenueLens` | 5590–5591 | Where the panel shows the breakdown instead of the history. Two tests, |
| `revenuePanelFor` | 5592–5624 |  |
| `SVC_COST_BASES` | 5625–5642 | The Services panel: this hood's revenue per acre set against what the City |
| `SVC_FAMILY` | 5643–5651 | A layer and its cost twin measure the same subject two ways, so the panel |
| `NO_SVC_COST` | 5652–5661 | Why the family has no cost, in the service's own terms. ⚠️ Each states a |
| `SVC_OPS_NOTE` | 5662–5664 | ⚠️ Exposed by scoping the panel to one family: the operating group's note |
| `SVC_FAMILY_COST` | 5665–5671 |  |
| `svcRank` | 5672–5676 | 1 = highest. Ranked over the hoods that HAVE the column, not over all 406, |
| `ordSuffix` | 5677–5683 |  |
| `svcDriverReading` | 5684–5704 | What the colour-driving service measures for this hood, as a number and as |
| `serviceLens` | 5705–5705 | Lens test and per-hood test kept separate, the same split revenueLens / |
| `svcCostRows` | 5706–5709 |  |
| `servicePanelFor` | 5710–5714 |  |
| `ratioPanelFor` | 5715–5740 | Ratio carries the cost-as-a-share-of-tax panel that Services had until |
| `hoodPanelLens` | 5741–5745 | Whether the pinned-hood PANEL applies to the current view. Services now has |
| `temporalFor` | 5746–5763 | Decoded series for one hood, or null when the lens can't speak for it |
| `temporalGeom` | 5764–5795 | Point coordinates plus the run boundaries, shared by both renderers so the |
| `runPath` | 5796–5801 |  |
| `sparklineSvg` | 5802–5817 | The hover teaser: line + a dot on the latest point. No axes, no band |
| `temporalChartSvg` | 5818–5877 | The pinned chart: same geometry, plus the things only a 300px box can |

### Development history: new supply per year

| symbol | lines | what it does |
|---|---|---|
| `DEVH_SERIES` | 5878–5883 | Development history: new supply per year |
| `devHistKey` | 5884–5893 | Which series the panel and teaser read, following the Development |
| `DEVH_NOUN` | 5894–5898 | Singular, plural, and the VERB each series takes. The verb is per-series |
| `devHistNoun` | 5899–5899 |  |
| `devHistVerb` | 5900–5905 |  |
| `devHistoryFor` | 5906–5944 | One hood's series for the ACTIVE sub-metric, or null when the lens cannot |
| `devHistGeom` | 5945–5964 | Column geometry. Zero-based by construction: every bar starts at the |
| `devHistSparkSvg` | 5965–5984 | The hover teaser. No axes and no labels at 28px — the muted row beneath it |
| `devHistChartSvg` | 5985–6020 | The pinned chart: same columns plus what a 300px box can hold — a peak |
| `devHistoryPanelFor` | 6021–6023 | Where the panel shows new supply over time instead of the history or the |
| `renderDevHistory` | 6024–6087 |  |
| `syncTemporalPos` | 6088–6142 |  |
| `syncControlsTop` | 6143–6160 |  |
| `openTemporal` | 6161–6198 |  |
| `renderRevenueMix` | 6199–6273 | Where the hood's levy comes from, by the zoning of each property. The |
| `renderRatioCost` | 6274–6358 |  |
| `renderServiceCost` | 6359–6416 | The Services panel: what each cost IS for this hood, in dollars, and where |
| `fmtSvcRatio` | 6417–6420 | Under 10% the ratio rounds to "0%" for three of the four services, which |
| `renderHistory` | 6421–6471 |  |
| `syncPinnedPanel` | 6472–6505 | The panel's CONTENT is lens-dependent now, so a metric or view switch |
| `closeTemporal` | 6506–6521 | Un-pin. In PANEL mode the panel stays up showing its prompt, because the |
| `syncHoodModePod` | 6522–6539 | The readout-mode pod is offered only where BOTH destinations exist: the |
| `applyHoodMode` | 6540–6587 | Where a hood's detail appears. Leaving panel mode takes the panel with it; |
| `noHover` | 6588–6593 | A finger cannot hover, so touch needs a stage the mouse gets for free. |
| `openPeek` | 6594–6641 | The touch-only preview: the view's headline number for one hood, and an |
| `closePeek` | 6642–6658 |  |
| `temporalClick` | 6659–6713 | Click a hood to pin its history; click the pinned one again to unpin. |

### neighbourhood search

| symbol | lines | what it does |
|---|---|---|
| `searchNorm` | 6714–6721 | neighbourhood search |
| `searchMatches` | 6722–6736 | Ranked: the name starts with the query, then a later WORD does (so |
| `renderSearchList` | 6737–6765 |  |
| `openSearch` | 6766–6778 |  |
| `closeSearch` | 6779–6797 |  |

### how-to-read guide

| symbol | lines | what it does |
|---|---|---|
| `openGuide` | 6798–6810 |  |
| `closeGuide` | 6811–6818 |  |
| `maybeAutoGuide` | 6819–6835 |  |
| `flyToHood` | 6836–6855 | Keep the current tilt and rotation, so the camera moves TO the hood |
| `pickSearch` | 6856–6874 | A pick reads exactly like tapping or clicking the hood (temporalClick |
| `primaryRow` | 6875–6943 | Panel mode's one-line hover: the view's HEADLINE number and nothing else, |
| `viewTooltip` | 6944–7326 | Tooltip content is per-view (closure over `state`) and, inside money, |
| `heightTip` | 7327–7353 | The sparkline rides on every tooltip WHOSE PANEL IS THE HISTORY PANEL |
| `floorAreaTip` | 7354–7380 | Permitted floor area's cell tooltip. The estimate is always NAMED as one |
| `roomTip` | 7381–7405 | Room to build's cell tooltip: both FARs on the SAME (known) land, so the |
| `tooltipFor` | 7406–7497 |  |
| `REV_CUTS` | 7498–7498 | Switch metric: rebuild layers and update the title/legend/toggle chrome. |
| `isRevenue` | 7499–7517 |  |
| `syncMetricButtons` | 7518–7541 | Paint the metric row and whichever row 2 belongs to it — the cuts under |
| `MILL_CUT_CLASSES` | 7542–7548 | Which classes each revenue cut is actually billed at |
| `MILL_LABELS` | 7549–7562 | Abbreviated so all three rates fit ONE line at the title's width. Every |
| `renderBudgetContext` | 7563–7595 | The Data & Methods pod's citywide budget-scale section (2026-08-03). |
| `SPLIT_CLASS_LABELS` | 7596–7600 | The Data & Methods pod's citywide tax split (2026-11-17). Two cuts of one |
| `renderCitywideLevy` | 7601–7650 |  |

### the citywide budget panel (EXPERIMENTAL, full build only)

| symbol | lines | what it does |
|---|---|---|
| `renderBudgetPanel` | 7651–7693 |  |
| `toggleBudgetPanel` | 7694–7719 |  |
| `syncMillRates` | 7720–7753 | Paint the pod, gate it to the money view's revenue cuts, and place it. |

### control appliers + the view/legend dispatchers

| symbol | lines | what it does |
|---|---|---|
| `applyMetric` | 7754–7774 |  |
| `applyColorAdjust` | 7775–7795 | Colour Adjustment (sqrt scaling) — a runtime toggle for the money/glass |
| `syncColorAdjust` | 7796–7808 | Sync the Colour Adjustment button to the toggle, and HIDE it in views |
| `applyDenom` | 7809–7823 | Switch the denominator (ground vs lot acres). Shown in the Glass and |
| `applyRatioDenom` | 7824–7841 | Switch the Ratio view's denominator (per road metre vs per fire event). |
| `applyDevMetric` | 7842–7858 | Development sub-metric picker (dwelling units \| permits \| industrial). |
| `syncDevChrome` | 7859–7880 | Shared development-view chrome refresh after a metric/window switch: the |
| `applyDevWindow` | 7881–7897 | Development-view window toggle (5yr base <-> 3yr recent <-> since 2009). |
| `refreshLegend` | 7898–8155 | Sync the whole legend to the current view. roads: the network's linear |
| `usesLegendCats` | 8156–8172 | Legend rows for the uses view: the categories actually on screen |
| `applyTheme` | 8173–8195 |  |
| `syncThemeChrome` | 8196–8206 | The theme's wording and buttons outside the map. Also run once at boot, |
| `applyPalette` | 8207–8222 | Switch colour ramp: rebuild layers, restyle the background + legend gradient. |
| `applyLabels` | 8223–8231 | Toggle the neighbourhood-name labels (accessibility-menu checkbox). |
| `applyReference` | 8232–8242 | Toggle the orientation set: river, ring road, and the regional place |
| `applyUsesPrisms` | 8243–8256 | Toggle the Uses view's residential prisms (height = share of zoned |
| `applyAmenity` | 8257–8277 | Toggle one amenity band, or Permitted height's "future" modifier (not a |
| `syncAmenityControls` | 8278–8302 | Show each view's own rows (AMENITY_ROWS: Infill and Permitted height; |
| `heightOfferable` | 8303–8311 | Permitted height (T-123) is a lens of Development since 2026-12-02 (it was |
| `syncDevControls` | 8312–8378 | Sync the Development pickers' visibility to the current mode. The |
| `syncPrismRow` | 8379–8384 | The age spikes ride on the Glass grid file — kick its (shared, single) |
| `applyDevDetail` | 8385–8406 |  |
| `applyMoneyDetail` | 8407–8431 | Money's render toggle: Neighbourhood prisms (view "money") vs the |
| `syncMoneyDetail` | 8432–8443 | The Detail row's active button. Three buttons over two views, so the grid |
| `applyMoneyMode` | 8444–8451 | Money's Current/Change lens toggle. Change is a full-only render-mode of |
| `applyChgWindow` | 8452–8470 | Switch the change lens's window. State-only when the lens isn't on screen, |
| `syncChangeControls` | 8471–8484 | Reveal the change window picker, and re-run the metric rows that host the |
| `applyDevMode` | 8485–8500 | Development's Housing built / Permitted height / Infill lens toggle (full |
| `syncLabControls` | 8501–8517 | The Lab's controls: the experiment picker (only once there are two — see |
| `applyLabCut` | 8518–8531 | Switch the deviation experiment's revenue cut. Its average, per-arm |
| `setPrismOpacity` | 8532–8542 | Set the ratio view's ghost-prism opacity (0–100). UI-state only — the |
| `applyView` | 8543–8788 | Switch view (money \| services \| ratio \| uses \| glass). Road geometry |
| `syncServiceControls` | 8789–8798 | Services-view controls. `applyService` flips a service on/off; |
| `applyService` | 8799–8812 |  |
| `applySvcDriver` | 8813–8845 |  |

### shareable URL: the hash names the view on screen

| symbol | lines | what it does |
|---|---|---|
| `METRIC_FROM_URL` | 8846–8848 |  |
| `urlHash` | 8849–8897 |  |
| `shareLink` | 8898–8906 | Absolute on purpose: the full build carries <base href="../">, and a |
| `copyShareLink` | 8907–8918 | With no clipboard (an insecure origin, a denied permission) the link goes |
| `offered` | 8919–8925 | On screen, ignoring the Options fold: a folded panel on a phone hides |
| `applyUrlState` | 8926–9014 |  |
| `restoreFromHash` | 9015–9033 | Once, at the end of boot, after every build and data gate has run. The |

### boot

| symbol | lines | what it does |
|---|---|---|
| `boot` | 9034–9690 | Everything that needs the map surface: fetch the data, mount the deck.gl |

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
| `#revmix` | 6218 |
| `#svccost` | 6324 |
