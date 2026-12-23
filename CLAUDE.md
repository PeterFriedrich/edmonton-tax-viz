# Claude Instructions

## Project
Edmonton revenue-per-acre fiscal analysis. Python-only, no GIS software.

## Key Files
- `TODO.md` — living backlog and the source of truth for progress. Read it first; update it as items open and close. Never redo a closed item (`## Done`) without asking. When an item closes, run `python tools/todo_archive.py`, which moves its body to `docs/TODO_archive.md`. **Open items, findings, audits and handoffs were true when written:** reproduce the symptom, re-measure the stated cause, look for a later correction, and take a live number from the guard or notebook that produces it.
- `docs/SPEC_phase1.md` — what we're building and why.
- `docs/DECISIONS.md` — append-only index of locked decisions: one self-contained row plus a pointer to the doc with the reasoning (the pointer is the authority). **Add a row whenever a decision locks.** Check it before re-opening anything that feels settled.
- `docs/RUNBOOK.md` — live-site operations: the automated-report issues (§0–§0j), the January year-roll, weekly-workflow failures. **Read when the refresh fails, the site shows a banner, or a report issue is open.**
- `docs/SPEC_services.md` — services lens (cost side; roads first): metric, filters, locked decisions, build order.
- `docs/SPEC_temporal.md` — temporal lens (assessment over time, per neighbourhood; public). **Read §4 ("Phase 0", §0.1–§0.4) before touching anything that reads the historical assessment file:** 2024 and 2025 are omitted by decision (their slices are proven incomplete; the real 2025 is unrecoverable), so the published years are **2012–2023 + 2026**. The two-year gap is deliberate — don't "fix" it. **Read §2 before editing the chart or panel:** x is scaled from the year value, never the array index, and the y axis is not zero-based, so both endpoints stay labelled.
- `docs/ARCHITECTURE.md` — module interfaces, data flow, testing approach. **Read before writing any module.**
- `docs/STACK.md` — pinned versions, the two requirements files, the frameworkless front end, the CI workflows, and §9: what this project deliberately does NOT use. **Read before adding a dependency or proposing a tool or framework.**
- `data/DATA.md` — data sources, column names, known quirks. **Read before touching any data files. Update it when you discover something new.**
- `docs/TOKEN_EFFICIENCY.md` — what not to read raw, navigating the big front-end file, disk use (`df -h /` before a big build). **Read before bulk-reading data or summaries.**
- `docs/CODEMAP.md` — generated symbol and element-id index for `web/index.html` (a hook regenerates it after every `Edit`/`Write`; run `python tools/codemap.py` yourself after changing that file any other way, such as `sed`). **Look a symbol up here before scanning the file, then read one large slice rather than many small windows.** Never cite its line numbers; they drift.
- `docs/COPY_DECISIONS.md` — reader-facing wording, decided once per noun and applied to every surface that carries it. **Read the status column before rewording any title, legend, blurb, tooltip or panel string** — some rows are locked, and S9 exists because a locked row was re-proposed and approved without saying so. Add a `DECISIONS.md` line citing the row id when one locks.
- `docs/ANALYSIS_BACKLOG.md` — analytical questions to run later. Distinct from `TODO.md` (build work) and `FINDINGS_*.md` (conclusions).
- `docs/PARCEL_LEVEL_OPPORTUNITIES.md` — future work gated on parcel-level data.
- `docs/MOBILE_USABILITY.md` — the desktop↔mobile seam and confirmed vs unconfirmed phone problems. **Read before touching layout/CSS for small screens; keep the CONFIRMED/NEEDS-CONFIRMATION split honest.**
- `docs/CONTROLS_MATRIX.md` — every view × control combination and the flagged odd ones. **Read before regrouping controls or adding a view or sub-metric;** grouping is shared DOM, so it drives desktop AND mobile. (`docs/UI.md` is the build log.)
- `docs/DATA_INTEGRITY.md` — brief for a full pass on whether the numbers are *right*. The `edmonton-audit` skill goes deep on one target instead.
- `docs/ASSUMPTIONS.md` — every unproven premise a published number rests on, with status and size. **Add a row when you rest a number on one;** `tests/test_assumptions_index.py` fails when a sized row or a non-ESTABLISHED unit cost has none.
- `docs/AUDIT_LEDGER.md` — executed audits and what has never been audited. **Check before scoping an audit; add a row when one executes.**
- `docs/DATA_ISSUES.md` — defects in data we don't control, and **whether the publisher has been told**. **Add a row when an upstream defect is confirmed; mark it sent only when a report is actually sent.** A finding that never leaves the repo is this project's standing failure mode.
- `docs/EVIDENCE_NOTEBOOKS.md` — the standalone notebooks behind `DATA_ISSUES.md`, the datasets each stands on, and why their helper block is duplicated. Not `notebooks/verified/`, which gates the weekly publish (`docs/VERIFICATION.md`). **Read before adding a report or touching one's data sources.**
- `docs/REMOTE_VM.md` — **read FIRST in a Claude Code web/remote VM session** (repo at `/home/user/...`, empty `data/raw/`).
- `docs/CLAUDE_WEB.md` — **read before a Claude web research chat**: the generated brief (`scripts/make_brief.py` → `docs/BRIEF.md`, regenerated by `/handoff`), Project sync, the reply format, report rounds. `docs/SCOPE.md` is its one hand-kept input; add to it when an idea is turned down. **A PR that changes a synced file (`docs/BRIEF.md`, `docs/SPEC_*.md`, `docs/REPORT_CLAIMS.md`) opens its description with "After merge: press Sync in the claude.ai Project."** **`overrides core: self-merge`** (Peter, 2026-11-20): a PR whose only synced-file change is the regenerated `docs/BRIEF.md` may be self-merged under the core rule's other conditions, so the brief rides in the handoff PR. `SPEC_*.md` and `REPORT_CLAIMS.md` changes still wait for Peter.
- `docs/REPORT_CLAIMS.md` — claims register for the written report (a Google Doc, never copied here). **Check it before stating a figure in the report; add a row when a point is confirmed or withdrawn.**
- `docs/CHANGE_PIPELINE.md` — the path a change takes, before the PR through roll-back, and when to stop and ask. **Read before opening your first PR of a session.**
- `session-summary/` — handoffs. `git fetch` and fast-forward first, then read only the newest one for your role. Don't bulk-read `session-summary/archive/`.

## Token Efficiency
- **Never `Read` raw `.geojson`/`.csv` data files** — the zoning GeoJSON alone is ~2.3M tokens. Inspect with a small python summary. See `docs/TOKEN_EFFICIENCY.md`.
- Keep the 3 newest handoffs **per role** (main, `-report`, `-web`) at top level and archive that role's older ones; `tests/test_loaded_path.py` fails on a 4th, and on archiving the wrong end.

## Parallel sessions (trial from 2026-10-02)
- One session per set of files; a session that needs another's files asks its owner with `SendMessage`.
- **`edmonton-tax-viz`** (main checkout) owns the **pipeline and checks**: `src/`, `main.py`, `scripts/`, `tests/`, `.github/`, `data/`. **`edmonton-tax-viz-web`** (worktree at `~/edmonton-tax-viz-web`, 2026-12-23) owns **the app and its wording**: `web/index.html`, `web/styles.css`, `docs/COPY_DECISIONS.md`, `docs/CONTROLS_MATRIX.md`, plus the verify scripts and tests its own change needs. Only one session edits `web/index.html`. **`edmonton-tax-viz-report`** (worktree at `~/edmonton-tax-viz-report`) owns **Peter's questions, the report and the notebooks**; it shares `.venv`, `data/raw`, `notebooks/standalone/*_data` and auto-memory by symlink, so a raw-data write in one is seen by all. Web shares `.venv`, `data/raw`, `tools/profiling/node_modules` and auto-memory the same way.
- They coordinate through PRs to master; expect small conflicts in `TODO.md`, `docs/DECISIONS.md` and `session-summary/`, and rerun `python tools/codemap.py` rather than merging `docs/CODEMAP.md` by hand. Handoff names end `-report` or `-web`, and each worktree cuts a fresh branch for each PR.
- **Before adding a TODO item, `git fetch` and merge master, then `python tools/todo_ids.py --next`.** Two sessions can still pick the same ID; `tests/test_todo_ids.py` goes red on the second, which renumbers.
- **Browser verify scripts run one at a time across all sessions**: check `ps aux | grep -c "[c]hrome"` first.
- Known limitation: after the branches cross-merge, `scripts/handoff_gap.py` can name the other session's commits or let its newer handoff hide yours, and it doesn't check `notebooks/`.

## Session Management
- **At session start, run `gh issue list --state open`.** Automated reports are filed as issues that email only Peter; nothing shows them to a session. Read the newest comment, not only the title. Don't filter on "digest" — most titles lack it. "Could not run" means unchecked, not green. A failed evidence recheck usually means a publisher fixed a defect we documented, and our published page is now wrong. Close a green digest too. Titles and triage: `docs/RUNBOOK.md` §0–§0j. ⚠️ **A working guard on a channel nobody reads is this project's standing failure mode** — an unread report is a finding.
- Run `/handoff` before `/clear`. The `SessionStart` hook (`scripts/handoff_gap.py`) reports work that landed after the last handoff in your opening context, including after a `/clear` or compaction; its silence means no code moved (or that the script failed), not that the handoff is good.
- Commit each working unit and push it without asking, in every environment. In a cloud VM, push at every checkpoint; if budget runs low or a long task is half done, write the handoff, commit and push — the container is reclaimed without warning and unpushed work is lost (`docs/REMOTE_VM.md`).
- **No timed PR check-ins** (`/loop`, `CronCreate`, `ScheduleWakeup`, `send_later`, triggers): each wake re-sends the whole context. Check the PR at the next real turn.
- **⚠️ Peter merges PRs mid-session, often within minutes.** Before every push to an existing branch, check whether its PR merged; if it did, start a fresh branch. `.githooks/pre-push` blocks the bad push but lets it through when `gh` or the network fails, and a fresh clone must run `git config core.hooksPath .githooks`. After a merge, confirm with `git merge-base --is-ancestor <sha> origin/master`.
- When compacting, keep: the branch, open PRs and their state, files changed, commands run with their results, and messages awaiting a reply.

## Code Style
- **A decision that protects a number is a test first, prose second.** Write the guard, then the `DECISIONS.md` row cites its ID; a row with nothing to cite is tagged `[unverifiable]`. `scripts/check_decisions_log.py` gates new rows on the merge path.
- Keep processing steps as separate, independently runnable modules in `src/`.
- No silent data drops — flag unmatched or missing records explicitly.
- Always set CRS explicitly before any area calculation.

## Comments & Scope
- Make the **smallest change that satisfies the request**: no refactor, rename or reformat you weren't asked for, no new files unless required, and comments only for a non-obvious *why*. Delete obsolete code rather than leaving it.
- No abstractions for a single use case — inline until there are 3+ call sites. (The `src/` module split is deliberate architecture, not an abstraction to collapse.)
- **Propose the plan first** for: a new module, a change to a data contract or output schema, or anything that changes CI behaviour. Routine edits don't need a proposal.
- These are scope rules, not verification rules: they never relax `no silent data drops`, the guard scripts, or reproducing a bug before fixing it.
