# Case study: Edmonton Revenue Per Acre

Status: presentable
Last reviewed: 2026-12-14 at dbc25fc

This file is the source of facts about this project for the portfolio site
(`~/PeterFriedrich.github.io/docs/SIBLINGS.md`). Every line cites where it
comes from; when this file and a cited source disagree, the source is right.

## Summary
An interactive 3D map of where Edmonton's municipal property-tax revenue comes from, per acre of land, by neighbourhood and in 50 m grid cells, built entirely from open data. [README.md §What This Is]
It is for residents and anyone following Edmonton's debate over development costs and suburban growth; it maps the revenue half of that question and does not rule on whether a neighbourhood pays its way. [README.md §What This Is] [README.md §Why Now]
Alongside the map it publishes reproducible reports on defects found in the City's own open data. [README.md §Status]

## What it built
- A public interactive map with four lenses: Money (tax revenue or assessed value per acre), Development (new dwelling units and permits per acre, with a per-year history for each neighbourhood), Services (the road network and its modelled cost) and Ratio (revenue per road metre). [README.md §Status]
- A choice of denominator: ground acres (neighbourhood boundary area) or parcel/lot acres (the Urban3-style view). [README.md §Methodology]
- A grid view at 100 m or 50 m cells, the resolution at which single high-value parcels stop being averaged into their neighbours. [README.md §Status] [docs/DECISIONS.md, row 2026-09-01]
- Assessment-over-time history per neighbourhood (2012–2023 and 2026; 2024 and 2025 are omitted because the published slices are incomplete). [docs/SPEC_temporal.md §0]
- A set of standalone data-quality reports, each recomputing its figures at run time and asserting its own invariants. [README.md §Status] [docs/EVIDENCE_NOTEBOOKS.md]
- A methods notebook, re-executed every week, defining every metric, denominator and model. [README.md §Technical Docs]
- A full/specialist build with extra controls, for visitors coming from the repo. [README.md §Status]

## Stack
- Python 3.12 batch pipeline: pandas, geopandas, shapely, pyogrio, pyproj, numpy, scipy; tests in pytest. [docs/STACK.md §2]
- Front end: a single static HTML page with deck.gl and MapLibre, no framework and no build step. [docs/STACK.md §1]
- Data: City of Edmonton Open Data (Socrata), chiefly the property assessment roll (~440,000 records), plus neighbourhood boundaries, zoning, road centrelines, fire-rescue events, building permits and lot sizes; published mill rates and utility tariffs. [README.md §Methodology]
- Hosting: GitHub Pages; a weekly GitHub Actions workflow regenerates the data from open data and redeploys. No server, database or API of its own. [docs/STACK.md §1] [README.md §Status]
- No GIS desktop software. [README.md §Methodology]

## Results
- Citywide municipal levy reconciled to $2.78B in both grid resolutions against the pipeline total, as of 2026-09-01 (2025/2026 roll at that date). [docs/DECISIONS.md, row 2026-09-01]
- A register of defects in the City's published data, each with its evidence and whether the publisher has been told: nine issues logged as of 2026-11-13 (one was this project's own, since fixed). [docs/DATA_ISSUES.md §Status at a glance]
- Four data-quality reports published on the site, as of 2026-12-14. [README.md §Status]
- Examples: the current roll is published under the wrong coverage year; 2,448 accounts are missing from the 2024 historical slice. [README.md §Status] [docs/DATA_ISSUES.md §1] [docs/DATA_ISSUES.md §3]

## Dates
- Started: 2026-03-21 (first commit). [commit dd24026]
- 2026-07-02: first cost-side lens (roads) live on the public site. [docs/PLAN_public_release.md §1] [PR #8]
- 2026-07-09: public-release plan set: ship on the existing Pages site, no new hosting. [docs/DECISIONS.md, row 2026-07-09]
- 2026-07-31: assessment-over-time lens promoted to the public build. [docs/DECISIONS.md, row 2026-07-31]
- 2026-09-01: grid view refined to 50 m cells. [docs/DECISIONS.md, row 2026-09-01]
- Release announcement: None yet.

## Links
- Repo: https://github.com/PeterFriedrich/edmonton-tax-viz [https://github.com/PeterFriedrich/edmonton-tax-viz]
- Live map: https://peterfriedrich.github.io/edmonton-tax-viz/ [README.md §Status]
- Data-quality reports: https://peterfriedrich.github.io/edmonton-tax-viz/notebooks/ [README.md §Status]
- Methods: https://peterfriedrich.github.io/edmonton-tax-viz/verified/02_methods.html [README.md §Technical Docs]
- Release notes: None yet.

## Images
- `docs/assets/hood-vs-50m-grid.png`. Alt text: "Edmonton tax revenue per acre, shown by neighbourhood and again in 50 m grid cells." Shows municipal property-tax revenue per acre from the same camera at two resolutions; height and colour are revenue per acre, grey is set-aside natural and undeveloped land. [README.md, header image and caption]

## Not for publication
- Don't present the cost-side figures (stormwater, water/sanitary, road cost) as billed amounts or sum them into one cost; they are modelled, shown as magnitude only. [README.md §Status]
- Don't claim the project shows which neighbourhoods pay their way, or that it reproduces the published lifecycle-cost studies. [README.md §What This Is]
- Don't describe the Uses or Lab views, or the Infill and Industrial controls, as part of the public map; they sit in the full build or are experimental. [README.md §Status] [web/index.html, the `#views` buttons]
- Figures in Results change with each weekly refresh; restate them only with their as-of date. [README.md §Status]
