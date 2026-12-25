# CLAUDE_WEB — giving a Claude web chat the project, and getting rows back

**Read when:** starting a research chat in claude.ai about this project, or
setting up its claude.ai Project.

Claude web sees only what it is given. The brief, `scripts/make_brief.py`, is
built from `CLAUDE.md`, `docs/SCOPE.md`, `docs/DECISIONS.md`, `TODO.md`,
`docs/DATA_ISSUES.md` and `requirements-ci.txt`, so the "my situation" block
is never re-typed by hand. It ends with a required reply format whose tables
map onto `TODO.md` / `DECISIONS.md` rows.

Ported by hand from `cc-data-project-template` (copier never runs on this repo).
Differences from the template, each deliberate (2026-09-30):

- **No merge-gate staleness test; `/handoff` regenerates the brief.** TODO.md
  and DECISIONS.md change in most PRs here, so a gate would put a `BRIEF.md`
  diff in nearly every PR. Master's copy is at most one session stale.
- **The synced set is the brief and the specs only** — not `ARCHITECTURE.md`
  (84 KB) or `data/DATA.md` (165 KB). With them the set is ~620 KB and the
  Project falls back to retrieval.
- The generator reads this repo's shapes: `requirements-ci.txt` for the stack,
  DATA_ISSUES's "Status at a glance" table, and each decision row's first
  sentence **plus its first rejected-alternative sentence**.

## Sync the brief into a claude.ai Project

1. The brief is committed as `docs/BRIEF.md`; `/handoff` re-runs
   `.venv/bin/python scripts/make_brief.py --write` and commits it with the
   handoff. `--check` exits 6 if it is stale.
2. In claude.ai, use a **private** Project (the GitHub integration is not
   offered on a shared one) and add the repo from GitHub. Select the
   **synced set** below. Add `CLAUDE.md` or `TODO.md` in full only if the
   project's capacity allows — the brief already summarises both.
3. ⚠️ **The sync is manual.** claude.ai fetches the files when you press
   **Sync now**, not on push. A green merge gate means the *repo's* files are
   current, not the Project's copy. §"When to mention Sync" says when it matters.

### The synced set

The brief is a generated summary; it does not carry the spec itself. The spec
docs sync as they are — they are the real thing, not a summary:

- `docs/BRIEF.md` — generated, always
- `docs/SPEC_*.md` — each one (ten as of 2026-11-16, ~298 KB)
- `docs/REPORT_CLAIMS.md` — the claims register for the written report
  (added 2026-10-03; see "Report rounds" below)
- `web/verified/REPORT_FIGURES.md` — this week's value for every register row
  marked live, written by the weekly refresh from the verified notebooks
  (added 2026-11-02; ~2 KB). ⚠️ It changes every Monday with no PR, so the
  Project's copy is as old as the last Sync; its header carries the date.
  Never confirmed as selected in the Project (as of 2026-12-24): ask Peter to
  check when a round comes up.

To sync another file, add it here and in the claude.ai Project.

### When to mention Sync

Only when Peter raises a Claude web research or report round, or asks about
Sync. Then, before the chat starts:

1. Regenerate the brief (`.venv/bin/python scripts/make_brief.py --write`) and
   get it onto `master`.
2. List the synced paths, one per line, flagging any not on `master` yet.
3. Tell Peter to press **Sync now**.

At any other time say nothing about it: no line in a PR description, no handoff
step, no `Owner runs:` line in `TODO.md` (`DECISIONS.md` 2026-12-24). The
Project's copy is expected to be stale between rounds.

The integration reads file contents only — no history, PRs or issues. A
research chat that needs one of those gets it pasted.

## Before each research round

- Update `docs/SCOPE.md` if an idea was turned down since the last round.
- Keep the brief's reply-format section in the prompt (it is in the brief;
  if the prompt is written separately, say "end with the brief's reply format").
- File the reply outside the repo first (on the owner's server,
  `/home/opc/research/<repo>/`), then triage its
  tables into `TODO.md` / `docs/DECISIONS.md` by hand. A parser for them
  (`ingest_reply.py`) is deferred until three rounds have used the format —
  `docs/FINDINGS_harvest.md` §"D (spec sheet): recommendation".

## Report rounds

The written report is a Google Doc in Peter's Drive. Peter owns its prose.
Claude web (through claude.ai's Google Drive integration) and Claude Code
(through its Drive connector, which acts as Peter) read it and check it
against `docs/REPORT_CLAIMS.md`. No report text is copied into the repo.

- **Changes to the doc are proposals**, as comments or a clearly marked block
  Peter accepts. Never rewrite his prose wholesale. Don't route edits through
  the server session's `gdocs.py`: it writes whole tabs as a service account.
- **When Peter raises a report round, follow §"When to mention Sync" first**,
  so Claude web checks against the current register.
- **The round's instructions and reply format are in `docs/REPORT_CLAIMS.md`
  "Running a check round"** (moved there 2026-11-02, so they sync with the
  register and the prompt is one line: "run a check round on <Doc link>").
- File the reply in `/home/opc/research/edmonton-tax-viz/` as for any round,
  log it in that folder's `report_docs.md` (which also holds the Doc links,
  kept out of this public repo), then triage: register rows into
  `docs/REPORT_CLAIMS.md`, doc fixes into comments on the doc.
