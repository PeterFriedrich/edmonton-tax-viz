# Token Efficiency

Practices for keeping context/token usage low as the codebase grows. This is a
living doc — add to it whenever a new "don't read that raw" or "that directory is
growing" lesson comes up.

## Baseline (measured 2026-07-01)

Rough tokens ≈ bytes ÷ 4. ⚠️ **Measured 2026-10-10 (S225): this repo runs ~2.4
characters per token**, markdown and code alike (Opus 5/5.5;
`FINDINGS_dev_velocity.md` §2), so ÷4 understates by ~1.7×. The tables below
keep their ÷4 figures as recorded; divide bytes by 2.4 for a current estimate.

| Category | Size | ~tokens | Notes |
|---|---|---|---|
| `src/` (7 modules) | 32 KB | ~8k | largest: `join_and_calculate.py` (255 ln), `load_zoning.py` (244 ln) |
| `tests/` | 31 KB | ~8k | mirrors `src/` |
| `docs/` | 78 KB | ~19k | largest: `ARCHITECTURE.md` (315 ln) |
| `web/index.html` | 15 KB | ~4k | single hand-edited file (365 ln) |
| root docs (TODO/DATA/README/…) | ~21 KB | ~5k | |
| `session-summary/` | 125 KB | ~31k | ⅓ of the corpus — the fastest grower |
| **whole tracked text corpus** | 376 KB | **~94k if you read *everything*** | nobody should |

**Verdict (2026-07-01, ⚠️ SUPERSEDED — see the re-measure below):** code + docs
are nowhere near a problem. Reading every source, test, doc, and the web file at
once is ~44k tokens; a typical task touches a handful and costs single-digit
thousands. No file is large enough to warrant splitting (biggest source module is
255 lines). The only unbounded grower is `session-summary/`.

⚠️ **That verdict inverted, and the prediction inside it was half right.**
`session-summary/` did grow — but `docs/` grew *faster*, and the sentence *"code +
docs are nowhere near a problem"* is now the wrong way round: **code is still
fine and docs are the problem.** Re-measured below.

## Re-measure (2026-09-09, S152) — ⚠️ the corpus grew ~18× in ten weeks

Human-authored, tracked, excluding `web/data`, `web/vendor` and `web/notebooks`:

| Category | Size | ~tokens | vs 2026-07-01 |
|---|---|---|---|
| `src/` | 323 KB | ~83k | 8k → 83k |
| `tests/` | 496 KB | ~127k | 8k → 127k |
| **`docs/`** (74 files) | **2,088 KB** | **~535k** | **19k → 535k — 28×** |
| **`session-summary/`** (97 files) | **2,005 KB** | **~513k** | **31k → 513k — 17×** |
| `tools/` (42 verify scripts + helpers) | 778 KB | ~199k | not tracked then |
| `scripts/` | 307 KB | ~78k | not tracked then |
| `web/index.html` + `styles.css` | 479 KB | ~123k | 4k → 123k |
| root `*.md` (TODO/README/DATA…) | 265 KB | ~68k | 5k → 68k |
| **whole human-authored corpus** | **6.8 MB** | **~1,750k** | **94k → 1,750k — 18×** |

**Generated/vendored, never to be read whole** (they are not in the total above,
but nothing stops a glob reaching them): `web/data/` **16.4 MB ≈ ~4,200k tokens**,
`web/vendor/` + `web/notebooks/` **4.0 MB ≈ ~1,020k**. Rule 1 already bans the raw
`.geojson`; **`web/data/value_grid_50.json` is 8.0 MB on its own** and is the same
hazard in a file extension rule 1 does not name.

⚠️ **The biggest single files are all PROSE, and two of them are index files whose
own headers promise brevity:**

| file | size | ~tokens |
|---|---|---|
| `docs/DECISIONS.md` | **412 KB** | ~103k |
| `docs/TODO_archive.md` | 173 KB | ~43k |
| `docs/UI.md` | 135 KB | ~34k |
| `docs/AUDIT_LEDGER.md` | **102 KB** | ~26k |
| `docs/ARCHITECTURE.md` | 83 KB | ~21k |

⚠️ **`DECISIONS.md` grew 367 KB → 412 KB (12%) in the five days** between the
drift item's measurement (`TODO.md`, opened 2026-09-04, full numbers in
`FINDINGS_decisions_index_drift.md`) and this one. **The open trim-or-rewrite
decision is getting more expensive while it waits**, and `AUDIT_LEDGER.md` carries
the same drift under a header naming the same rule.

**What this does NOT change:** the per-task cost. Nobody reads the corpus; a task
still touches a handful of files for single-digit thousands of tokens, and the
`web/index.html` split is still refuted on its own measurement (see *Files to
watch*). ⚠️ **What it does change is the FLOOR** — `CLAUDE.md` instructs every
session to read `TODO.md`, plus an index doc and the latest handoff, before doing
anything. That floor is now ~60k tokens of `TODO.md` alone (⚠️ 2026-10-10: that
is what the file *holds*; sessions read ~4.7k tokens of it, never the whole
file — `FINDINGS_dev_velocity.md` §5a). **The lever here is
what the standing instructions require, not how the files are split.**

Re-measure anytime with:

```bash
git ls-files | grep -vE '\.(geojson|png|csv)$' | xargs wc -l | sort -n | tail -30
```

## Rules

1. **Never `Read` raw data files.** `data/raw/zoning.geojson` is 9.2 MB ≈ **2.3M
   tokens** — one raw read blows the entire context window. `neighbourhoods.geojson`
   (2.8 MB) and the exported `web/data/*.geojson` (535 KB ≈ ~130k tokens) are the
   same hazard. Always inspect via a small python/geopandas snippet that prints a
   *summary* (shape, columns, `head`, value counts, a few rows) — never the raw
   bytes. The same goes for the assessment CSV.

2. **Read only the latest session summary.** Per `CLAUDE.md`, start work from the
   newest handoff. Do NOT bulk-read or glob-grep across the whole directory ("when
   did we decide X" over `session-summary/*.md` pulls tens of thousands of tokens).
   Keep the **3 most recent** handoffs **of each role** at the top level (the
   worktree sessions' names end `-report` or `-web`, listed in `ROLES` in
   `scripts/handoff_gap.py`, which `tests/test_loaded_path.py` and the SessionStart
   hook both read; one session = one role); older ones live in
   `session-summary/archive/` so a `session-summary/*.md` glob doesn't reach them.
   Move your own role's oldest out when its 4th accumulates. Counted across roles,
   S251 archived the report session's only handoff.

3. **Prefer targeted reads over whole-file reads for anything large.** Use `Read`
   with `offset`/`limit`, or `grep`/`Grep` to locate the lines first, when a file is
   more than a couple hundred lines. Read the section you need, not the whole file.

4. **Keep modules small and single-purpose.** The existing `src/` boundary (one
   processing step per file, ≤~250 lines) is what keeps per-task reads cheap. If a
   module crosses ~400 lines, that's the signal to split — not a hard rule, but the
   point where a reader pays for lines they don't need.

5. **Navigate `web/index.html` by SYMBOL, via `docs/CODEMAP.md`.** Generated by
   `python tools/codemap.py` — every top-level symbol with its line range and a
   one-line purpose, plus every element id, **grouped by the file's own
   `// --- section ---` banners** (you usually know the area before the symbol).
   Look the symbol up, then read that range. **Regenerate rather than citing its
   line numbers** (they drift within a session; an `infillColorAt` citation
   drifted 16 lines in one day).
   **Regeneration is AUTOMATIC** — a `PostToolUse` hook in `.claude/settings.json`
   re-runs `tools/codemap.py` (40 ms) whenever `Edit`/`Write` touches
   `web/index.html`, so the map is fresh without anyone remembering. It derives
   the repo root from the edited file's path (no hardcoded checkout location, so
   it works in the cloud VM too) and can never fail a tool call. Run
   `python tools/codemap.py` by hand if you edit the file outside the tools, or
   if `/hooks` is disabled.
   Freshness is handled *there*, not by a test: a stale map degrades
   *gracefully* (line numbers shift by the size of the edit, and a 20-line drift
   inside a 178-line range still lands you in the right function), so it is not
   worth a build failure.
   ⚠️ **A staleness test was written and REMOVED the same day (2026-07-30).**
   `pytest` is `refresh.yml`'s *"guard before regenerating"* step, so a red test
   stops the weekly data refresh — no download, no regen, no deploy. **A
   documentation artifact must never be able to halt the data pipeline.**
   `tests/test_codemap.py` therefore tests the **extractor against current
   source**, never the committed file: it guards the failure that actually
   matters, the regex going **blind** (a function in an unmatched style vanishes
   from the map with no warning). If that fails, fix the `SYMBOL` pattern; do not
   delete the assertion — completeness is the map's whole value.
   Prior art, for the record: this is a hand-rolled **repo map** — the same idea
   as Aider's tree-sitter repo map, LSP `documentSymbol`, and `ctags`. Exuberant
   Ctags 5.8 *is* installed on the box but produces junk on this file (it
   extracts object keys like `"3yr"` as symbols); Universal Ctags would be the
   thing to reach for if this ever outgrows the regex.

6. **⚠️ MANY SMALL READS ARE THE EXPENSIVE PATTERN, not one big one** — the
   S79 failure mode, and the thing rule 3 does *not* protect you from. That
   session read ~1,300 lines of `index.html` in **21 separate 30–60 line
   windows**, opening a new one each time a question came up. Every tool result
   persists and is re-sent on every later turn, so 21 small reads cost far more
   than 4 large ones covering the same ground — plus the overlap is paid twice.
   **Decide what you need up front (rule 5 makes this possible), then read it in
   a few large slices.** Batch independent reads into one turn.

7. **Run the verify suite through `tools/profiling/verify.js`.** It wraps the
   scripts (32 as of 2026-08-03, auto-discovered) and prints one line each plus
   any FAIL lines: a 3-script gate goes from ~110 lines to 4. It classifies on
   `/^FAIL/` **and the exit code**, never the `ALL CHECKS PASSED` banner (five
   scripts never print it — RUNBOOK quirk (u)).
   **Pass `--serve <root>` instead of a URL** (`--page <path>` for the full
   build) and it starts, md5-checks and kills its own server: no port to find,
   and no `pkill -f`.
   ⚠️ **It runs SERIALLY on this box, and that is deliberate — do not "speed it
   up" with `--jobs 3`.** The default is now `floor(cores / 3)`, which is 1 here:
   one script alone draws **~275% CPU** (headless Chromium on SwiftShader, so
   rasterisation and deck.gl picking are software), and 3-up pegged all four
   cores at load 8.2 and **failed 2 of 3 scripts** that pass alone. Concurrency
   bought only ~17% of wall time, because one script (`verify-peek`, then ~437s)
   dominated regardless — **that script is now 94s** (2026-08-04), so the serial
   default costs much less than it did. **Budget wall-clock accordingly** — the full suite is
   well past the 10-minute Bash cap (quirk (t)), so filter to the scripts you
   need or run it in the background. See `DECISIONS.md` 2026-08-03.

8. **Never let raw markup, SVG or JSON blobs into the transcript.** Dumping a
   tooltip's `innerHTML` prints full `<svg>` path coordinate strings; dumping a
   config object prints every key. Pipe through `sed 's/<svg.*//'`, `cut`, or a
   `page.evaluate` that returns only the fields being asserted. This is the same
   discipline as rule 1, one order of magnitude down.

9. **Batch slow runs — the prompt cache has a 5-minute TTL.** A Playwright or
   pytest invocation that runs longer than ~5 minutes means the next turn
   re-reads the whole accumulated context **uncached**, which on a long session
   is expensive. Run slow things together in one command (or in the background
   and do reads while they're in flight) rather than one at a time with the
   session idling between them.

## Files to watch

- `session-summary/` — growing every `/handoff`; archive policy above keeps it bounded.
- `docs/` — largest doc category; fine today, but if any single doc passes ~400 lines
  consider whether it should be sectioned or split.
- `web/index.html` (**8,849 lines** as of 2026-10-10, ~7,345 on 2026-09-03, markup + JS) + `web/styles.css`
  (~400 lines). The CSS was extracted 2026-07-29. Use `docs/CODEMAP.md` (rule 5).
  **The ES-module split was DECIDED AGAINST 2026-09-05** (`DECISIONS.md`;
  `docs/FINDINGS_frontend_architecture_verdict.md`) — do not re-propose it on
  size alone. ⚠️ **This paragraph's harness point was right, and is worse
  than the first measurement of it said.** S140 recorded "39 of 65 scripts, 337
  sites, and an eight-name `window.__app` shim covers them all"; that count came
  from grepping for a pre-chosen list of eight names, which can only confirm the
  list it is given. Re-measured S141 by intersecting all **377** top-level
  declarations against **free variables** inside `.evaluate`/`.waitForFunction`/
  `$eval` bodies: **122 distinct page globals across 48 of the 65 scripts**
  (`state` 172 bodies, `overlay` 93, `tooltipFor` 33, `map` 29, `applyMetric`
  27 …; `noHover`, one of the eight, appears in none). A shim that size
  re-exports a third of the file, so **`<script type="module">` was withdrawn
  and `"use strict";` shipped instead** (`DECISIONS.md` 2026-09-05, third row).
  (The old pointer here, *"RUNBOOK quirk (i)"*, was dangling — `RUNBOOK.md` has
  no such quirk list.)
  **⚠️ Splitting it further is NOT a token lever — this was measured, and the
  intuition here was wrong.** The whole file is ~57k tokens (⚠️ ~215k at 515 KB
and 2.4 chars/token on 2026-10-10; the largest single read in 43 days of
transcripts was 11.9k), but it is read in
  grep-located windows of 100–400 lines (~2–6k), not end-to-end, so a split saves
  almost nothing. Worse, the common change touches CSS + DOM node + JS handler
  *together* (see almost any `DECISIONS.md` row), which post-split is three **file**
  opens instead of three offsets into one file — marginally *more* expensive.
  The navigability/grep-precision/blast-radius case was then argued on its own
  merits and **lost** — see the findings doc §4. (`DECISIONS.md` 2026-07-29 and
  2026-09-05.)

## Disk

Projects on one host share one disk. On the owner's free-tier server that is
36 GB. On 2026-10-14 it reached 95%, mostly from build intermediates (tiles,
venvs, downloads) that ended sessions had left in their scratchpads, about
2.2 GB from one project. A scratchpad is not cleaned when its session ends.

- **Intermediates go in one work folder** in the session's scratchpad, never
  scattered, so one `rm -rf` clears them.
- **Before a build that writes more than ~500 MB, check `df -h /`.** If the
  build would leave under ~2 GB free, stop and tell Peter (size, free space,
  what could be cleared). It is his call: he can override and go ahead.
- **When the build finishes, delete its intermediates** without asking.
  Anything worth keeping moves to the repo's git-ignored `data/` or `output/`
  area, where it is visible and owned. Don't leave it in scratch.

## Going forward

When you learn a new efficiency lesson (a file that shouldn't be read raw, a
directory that's ballooning, a read pattern that wasted tokens), record it here.
