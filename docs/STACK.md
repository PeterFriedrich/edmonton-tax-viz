# STACK — what this project is built out of

One page, current as of **2026-09-18** (every count and version in it re-measured
that day). Answers "what am I working with?" without
reading four other docs. **Versions here are the pinned ones**, not ranges —
if a number here disagrees with `requirements*.txt` or `web/vendor/README.md`,
those files are right and this is stale.

Related: `docs/ARCHITECTURE.md` (module interfaces + data flow — the *how*),
`docs/SPEC_deployment.md` (deploy design), `docs/security-audit.md` (supply
chain), `docs/PERFORMANCE.md` (render + boot cost), `docs/VIZ_STACK.md` (why the
*rendering* choices are what they are, plus the measured contrast with
`map.kunicki.app`).

---

## 1. The shape of it

**A Python batch pipeline that writes static files, and a single-file web map
that reads them.** No server, no database, no API of our own, no build step for
the front end. GitHub Actions runs the pipeline on a schedule and pushes the
result to GitHub Pages.

```
Socrata (data.edmonton.ca)  →  src/*.py  →  web/data/*.{geojson,json}  →  web/index.html
        raw CSV/JSON            pandas +        static artifacts            deck.gl + maplibre
                                geopandas
```

---

## 2. Python — the pipeline

**Python 3.12.13**, in `.venv/`. ⚠️ **The system `python` is 3.6.8** — always
invoke `.venv/bin/python` explicitly; a bare `python` will fail on modern syntax.

| package | version | role |
|---|---|---|
| `pandas` | 3.0.3 | every table |
| `geopandas` | 1.1.3 | spatial joins, dissolves, area |
| `shapely` | 2.1.2 | geometry ops (`buffer(0)` repair) |
| `pyogrio` | 0.12.1 | GeoJSON/shapefile I/O |
| `pyproj` | 3.7.2 | reprojection |
| `numpy` | 2.4.6 | numerics |
| `scipy` | 1.18.0 | spatial indexing / stats |
| `matplotlib` | 3.10.9 | Phase 1 static choropleths only |
| `requests` | 2.34.2 | Socrata fetches |
| `pytest` | 9.0.3 | tests |

⚠️ **`EPSG:3400` (NAD83 / Alberta 10-TM Forest) is the metric CRS everywhere.**
Set it explicitly before any `.area` call — `EPSG:4326` areas are degrees², which
produce wrong numbers and no error. `EPSG:26911` is a valid metric CRS but is
**not** used here and counts as an inconsistency if it appears.

### Two requirements files, and they are not interchangeable

- **`requirements.txt`** — the authoritative full-environment freeze (~130 pins),
  including JupyterLab for local exploration.
- **`requirements-ci.txt`** — the slim runner set. ⚠️ **Bump both in lockstep
  when a pipeline dependency changes**; the CI file re-pins the same versions
  rather than resolving its own.

⚠️ **`scikit-learn` (1.9.0) is in the freeze but deliberately NOT in CI.** It is
used by exactly one exploratory tool (`tools/ml_feature_importance.py`), never by
the pipeline. **Nothing in `src/`, `scripts/` or `main.py` may import it** — that
would break the scheduled refresh, and no test would catch it locally.

---

## 3. Front end — deliberately frameworkless

**No React, no bundler, no npm install to serve the site, no transpile step.**

- `web/index.html` — **~453 KB, 7,904 lines**, hand-edited, markup + all the JS.
  Navigate it via `docs/CODEMAP.md` (generated symbol index, 304 symbols,
  auto-refreshed by a `PostToolUse` hook) rather than scanning.
- `web/styles.css` — ~55 KB, 920 lines, all CSS (extracted 2026-07-29).

### Vendored, not CDN-loaded

| file | package | version | on disk |
|---|---|---|---|
| `web/vendor/deck.gl-9.0.38.min.js` | deck.gl | 9.0.38 | 1.19 MB |
| `web/vendor/maplibre-gl-4.7.1.js` | maplibre-gl | 4.7.1 | 784 KB |
| `web/vendor/maplibre-gl-4.7.1.css` | maplibre-gl | 4.7.1 | 64 KB |
| `web/vendor/source-sans-3-600-latin.woff2` | Source Sans 3 (label font) | weight 600, Latin subset | 16 KB |

⚠️ **Vendoring is a security decision, not a convenience one** (`security-audit.md`
S1): every displayed dollar figure executes through these libraries, so a
compromised CDN could silently alter civic numbers. SHA-256s are recorded in
`web/vendor/README.md` and were cross-verified against two independent CDNs.
**Never point a `<script src>` back at a CDN without SRI.**

**No basemap tiles** — the map draws on a flat dark backdrop, so the page has no
runtime third-party network dependency at all.

### The one build step

`scripts/build_site.py` fans the single hand-edited `web/index.html` into the
two-build Pages tree: `/` (public, curated) and `/full/` (specialist,
everything), by rewriting a `DEFAULT_BUILD` literal. ⚠️ It is **not** in the
served tree, so `deploy.yml` lists it explicitly as a trigger path.

---

## 4. Data sources

All Edmonton Open Data (Socrata, `data.edmonton.ca`), fetched over HTTPS at run
time — the pipeline does **not** read `data/raw/` for the audit tools.

| resource | what |
|---|---|
| `q7d6-ambg` | Property Assessment Data — current year (the live roll) |
| `qi6a-xuwt` | Property Assessment Data — historical. ⚠️ **Published as 2012–2025; only 2012–2023 is usable.** 2024 and 2025 are both proven incomplete and omitted by decision, so the temporal lens shows **2012–2023 + 2026** and the gap is deliberately two years wide. `docs/SPEC_temporal.md` §0 before touching it |
| plus | property info, zoning, roads, permits, fire, GTFS transit, bike, schools |

Full per-source detail, column names and quirks: **`data/DATA.md`** — read it
before touching any data file. Known upstream defects: `docs/DATA_ISSUES.md`.

⚠️ **HTTPS from the Oracle box needs `certifi`** — the system CA bundle is stale
and missing post-2021 roots, so a "host unreachable"/000 here is usually local:

```bash
REQUESTS_CA_BUNDLE=$(.venv/bin/python -m certifi) .venv/bin/python <script>
```

---

## 5. Testing

**Two independent harnesses.**

- **pytest** — 66 test files, **1,187 tests**, ~18 s here and ~14 s on GitHub. Tiers and what each can see:
  `docs/ARCHITECTURE.md` §Testing.
- **Playwright + Chromium** — `tools/profiling/`, **76 JS scripts**: `verify-*`
  (44) assert behaviour, `shot-*` capture screenshots, and `audit-*` **measure
  without asserting** — an audit probe prints an inventory for a human to judge
  and has no pass/fail, so it is not part of any suite and a sweep that greps for
  `PASS` must not score it. Node **v20.20.2**,
  `playwright ^1.61.1`. One python tool sits beside them
  (`compose-readme-sxs.py`, Pillow) — the README shot is captured in node and
  composed in python, because the two runtimes own different halves.

⚠️ **Playwright is installed only in `tools/profiling/node_modules`** — a script
in `/tmp` cannot `require('playwright')`. Put the script in that directory.

⚠️ **Run verify scripts ONE AT A TIME.** Concurrent runs manufacture failures on
this 4-core box and corrupt every timing. Check `ps aux | grep -c "[c]hrome"` and
`/proc/loadavg` before trusting a red or a number.

⚠️ **This box has no GPU** — `ANGLE (… SwiftShader driver)`, software WebGL. Use
it for A/B comparison only; never read an absolute render or boot timing off it
(`docs/PERFORMANCE.md`).

Doc integrity has its own guard: `scripts/check_doc_citations.py`.

---

## 6. Notebooks

`jupytext` 1.19.5 + `nbconvert` 7.17.1 + `ipykernel` 7.2.0. Sources are `.py`
(jupytext light format), not `.ipynb`, so they diff cleanly.

- **`notebooks/verified/`** — gate the weekly publish; run in `refresh.yml`.
  See `docs/VERIFICATION.md`.
- **`notebooks/standalone/`** — the published evidence reports behind
  `docs/DATA_ISSUES.md`. See `docs/EVIDENCE_NOTEBOOKS.md`. A monthly
  check (`evidence-recheck.yml`, §7) re-runs them and reports whether each
  finding still holds; it does not update the published pages.

---

## 7. CI/CD — seven GitHub Actions workflows

| workflow | trigger | does |
|---|---|---|
| `tests.yml` | every PR + push to `master` | pytest, plus the two **static repo guards** that need no network — `check_doc_citations.py` and `check_cost_copy.py` (blurb rates vs `city_unit_costs.json`). **The required check is the job id `test`**, not the workflow name |
| `pr-body.yml` | every PR, and every edit of its description | `check_pr_body.py`: a high-risk PR reports its `/code-review` (`CHANGE_PIPELINE.md` 2.2). Job id `pr-body` |
| `deploy.yml` | push to `master` touching site code | rebuild, gate on `verify-smoke.js` (both builds) + `verify-blurbs.js` (public root), deploy Pages. Excludes `web/data/**` (the refresh run already deployed it) |
| `refresh.yml` | weekly, Mon 08:00 UTC + manual | download → `main.py` → guards → verified notebooks → commit data → deploy |
| `vintage-digest.yml` | monthly, 1st at 14:00 UTC | files the vintage/pin digest issue. `RUNBOOK.md` §0 |
| `evidence-recheck.yml` | monthly, 15th at 14:00 UTC + manual | re-executes every `notebooks/standalone/` evidence notebook against live sources and files an issue. `RUNBOOK.md` §0e, `EVIDENCE_NOTEBOOKS.md` |
| `verify-sweep.yml` | manual only (stage 1) | the whole verify suite on both builds; files an issue, gates nothing |

**Hosting: GitHub Pages.** Static artifact, gzipped by Pages,
`cache-control: max-age=600`.

⚠️ **`master` is branch-protected** (since 2026-08-29). Force-push and deletion
are blocked as a side effect. ⚠️ **A failed deploy after a `web/**` merge is
silent** — check `gh run list`.

---

## 8. Repo layout

| path | count | what |
|---|---|---|
| `src/` | 22 modules | the pipeline; each independently runnable |
| `scripts/` | 29 | guards, site build, status generation |
| `tools/` | 18 py + 70 js | audits + the headless harness |
| `tests/` | 53 files | pytest |
| `docs/` | 93 | specs, findings, decisions, runbook |
| `web/` | — | the served site |
| `data/raw/`, `data/processed/` | — | local snapshots; **never `Read` these** (`docs/TOKEN_EFFICIENCY.md`) |

### Mass — what counts as our own source

`.gitattributes` is the convention, and it is the only one: `linguist-vendored`
for third-party code, `linguist-generated` for build output. Ask git rather than
assembling a file list by hand —

```bash
git check-attr --all -- <path>          # is this ours?
git ls-files | while read f; do git check-attr linguist-generated \
  linguist-vendored -- "$f"; done | grep ': set$'         # everything excluded
```

Match `: set$`, not `-v unspecified` — the latter also catches
`web/notebooks/index.html`, a hand-written page with the attribute deliberately
**`unset`**, and over-counts by one. The excluded set grows every time a
notebook export lands, so there is no "right" count to check against; re-run
the command.

Under that convention (**re-measured 2026-09-18**): **markdown 5,357 KB ÷ source
3,032 KB = 1.77:1**, with 26 files / 21.7 MB excluded as vendored or generated.
The markdown splits `docs/` 2,586 · `session-summary/` 2,295 (98% of it archived
out of the loaded path) · `TODO.md` 273 · `data/` 159.

⚠️ **This is a sanity check computed on request, NOT a tracked metric.** An
outside review led with **0.68:1** — a figure this project supplied, which had
counted vendored libraries and exported notebook HTML as hand-written code. The
same repo then measured 1.79 and 1.98 depending only on which directories the
denominator admitted. **A number that swings 3× on a packaging decision, with no
prose changed, is measuring packaging.** Do not put a ceiling on it, do not track
it turn-to-turn, and do not quote a figure from this section without re-running
the commands above — that is the staleness this project keeps catching. The
number worth watching instead is **what actually loads per session** (**~312 KB
on 2026-09-18, 88% of it `TODO.md`** — the two `CLAUDE.md` files, `TODO.md`, the
newest session summary and the memory index): see
`docs/external/REVIEW_doc_apparatus_2026-09-15_PREMISES.md` premises A2 and P10.

---

## 9. What this project deliberately does NOT use

Recorded so nobody proposes them as improvements without reopening a decision.

- **No GIS desktop software** (QGIS/ArcGIS) — Python-only, by project rule.
- **No database** — static files are the interface.
- **No front-end framework, and no JS toolchain in the publish path** — one
  hand-edited HTML file. ⚠️ **The ES-module split was DECIDED AGAINST on
  2026-09-05** (`DECISIONS.md`; `docs/FINDINGS_frontend_architecture_verdict.md`):
  the file stays one file, with three re-open triggers — do not re-propose it on
  size alone. `scripts/build_site.py` is a build step (stdlib, no JS); a bundler
  is what the rule forbids.
- **No CDN at runtime** — see §3.
- **No CSS preprocessor**, no TypeScript. A **read-only** JS checker in
  `tests.yml` (`tsc --checkJs --noEmit` or eslint — emits nothing to `_site/`)
  is **allowed since 2026-09-05** (`DECISIONS.md`) but **still not installed**
  (confirmed 2026-09-18: no `tsc` in `tools/profiling/node_modules/.bin`, no
  `tsc`/`eslint` step in `tests.yml`);
  S1 constrains what executes on the page, not what reads the source.
