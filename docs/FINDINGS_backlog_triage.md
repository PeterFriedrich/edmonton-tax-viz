# FINDINGS: backlog triage, 2026-12-30 (S331)

Every open item in `TODO.md` at `e3f8997`: 125 numbered items and 2 "Owner runs"
lines. **Approved by Peter and applied to `TODO.md` the same day.** The tables describe the list as it stood before.

**Method.** All 127 were read in full, except closed sub-items. Claims that would
justify a close or merge were then tested against the repo where a command could
settle them. "Checked" below means tested on 2026-12-30; "by reading" means the
item's own text says so and nothing was re-run. *Release* and *later* are
judgements about priority, not measurements. No external source was called.

## 1. Close (15)

| Item | Why | Basis |
|---|---|---|
| T-44 | The per-cut exempt share it asks for shipped (#803, #846, #847) | checked: PRs merged; `DECISIONS.md` 2026-11-20 |
| T-75 | The refresh now fails loudly when `HEARTBEAT_TOKEN` is unset | checked: `refresh.yml` prints an error and exits 1. The ~2027-09-01 token expiry must stay in `RUNBOOK.md` §3 |
| T-117 | The audit it was waiting on ran twice | checked: `AUDIT_LEDGER.md` 2026-09-07 and 2026-09-08 |
| T-118 | All five findings and both leftovers are marked done | by reading |
| T-80 | Every bullet ends in PASS, documented or closed | by reading |
| T-129 | Fixes merged; Peter: "I like it for now" (2026-12-11) | by reading |
| T-41 | Title struck through, decision made 2026-09-21; only a readout due 2026-10-05 is left | by reading |
| T-32 | Its first step relied on the code map hook, removed 2026-12-30; audits now default to Opus | judgement |
| T-74 | Shelved by Peter 2026-09-02 | judgement: archive the numbers |
| T-81 | Parked by Peter 2026-09-17: "do not re-raise", no code owed | judgement |
| T-91 | A caution, not a task; the one-at-a-time rule is in `CLAUDE.md` | judgement |
| T-105 | Moved to a sibling repo. The St. Albert licensing warning must move to `DECISIONS.md` first | judgement |
| T-30 | Tooling for an audit that found no process lever over about 3% | judgement |
| T-31 | Second read of the same audit | judgement |
| T-68 | The staleness audit; this pass finishes it | closes when this list is applied |

## 2. Merge or split (27 items fold into others)

| Keep | Fold in | Note |
|---|---|---|
| T-1 | T-77, T-100, T-101 | All ask how to notice property missing from the roll. Carry over the 2026-10-10 baseline CSV, "don't widen the tolerance" and the #818 re-check |
| T-76 | T-23, T-36, T-85, T-98 | One send list. Its table omits issue 6, which its own text calls ready, and still lists issue 5, which must not be sent |
| T-79 | T-18 | Same decision: keep 50 years |
| T-71 | T-22 | Same permit names. The totals disagree (537 units / 14 names against 565 / 11): re-measure |
| T-136 | T-47 | T-136 measured what T-47 asked |
| T-133 | T-97 | Only T-97 (3) is open, and it is T-133's question |
| T-93 | T-96 | Same hazard: a local `main.py` overwrites `web/data/`. Checked: the output paths are still fixed constants |
| T-109 | T-108 | T-108's build is ticket D2 |
| T-12 | T-20, T-99 | One PR on `03_assumptions.py`. T-99's "not audited" is out of date: `FINDINGS_levy_as_revenue.md` audited it |
| T-58 | T-35, T-59, T-69 | One small tools PR. Checked: the T-59 and T-69 texts are still wrong in the files |
| T-121 | T-61, T-62, T-63 | One port from the template. A crude scan found no empty pointer cell, so re-check T-62 |
| T-140 | T-64 | One reading list |
| T-51 | T-119 | T-119 says the scripts "gate nothing". Checked: smoke gates `deploy.yml`, `url-state` gates PRs, and the sweep exists but is manual. Left: sweep stage 2, and whether smoke gates PRs |
| T-104 | T-50, T-86 | One real-phone checklist |
| split | T-107, T-111 | Finished parents hiding live children (§5) |

## 3. Release (13), in suggested order

| Item | Why now |
|---|---|
| T-133 | Changes a public number: we model $15.6M of levy for Rogers Place and the City states a $250,000 cap |
| T-1 | A roll with missing accounts still publishes. #818 is a live case |
| T-5 | Hide Change over time for the first release. Checked: still public |
| T-6 | Virginia Park note. Checked: not built |
| T-138 | (b) A public sentence is false for Mill Woods Park |
| T-137 | July Downtown figures filed under the wrong year |
| T-76 | Nothing has been sent; issues 1, 3, 6 and 9 are ready, 4 after a re-read |
| T-8 | A dropped development-grid column would hide a layer and still publish |
| T-46 | The Methods page leaves out the public Development lens (and Change, if T-5 is not done) |
| T-3 | A correct page could be blocked from publishing; latent |
| T-122 | Part (a) only: a pasted link shows no preview. Checked: no preview tags |
| T-25 | Notice on the specialist build. Checked: not built |
| T-131 | Case study; waits for the report |

## 4. Later (70)

- **One-word answers from Peter, each "accept as is?":** T-4, T-9, T-17, T-19, T-79, T-102.
- **Needs a decision before any work:** T-34, T-38, T-39, T-40, T-43, T-67, T-71, T-72, T-78, T-82, T-83, T-87, T-88, T-90, T-116, T-127, T-136, T-141.
- **Small and ready, or propose-first:** T-11, T-12, T-13, T-16, T-28 (checked: the template has not landed it), T-51, T-55, T-56, T-57 (checked: the PR it was to ride in merged without it), T-58, T-60, T-93, T-120, T-121, T-128, T-142.
- **Waiting on a fact or a document:** T-33, T-37, T-65, T-66, T-73, T-92, T-140.
- **Needs a real screen or phone:** T-49, T-52, T-53, T-94, T-95 (re-measure: blurbs are capped at 400 characters now), T-104.
- **Features and larger ideas:** T-26, T-48, T-84, T-89, T-103, T-106, T-109, T-110, T-112, T-114, T-115, T-123.
- **Checks and audits still owed:** T-27, T-42, T-54, T-70 (checked: still no `verify-devhistory.js`), T-113.

## 5. Work the list was hiding

1. **The January activity-window roll (fire and permit years) sat three levels inside T-111**, whose title says its asks are done. Now T-145; steps in `RUNBOOK.md` §1 step 4. The assessment-roll half of §1 is not due: it waits for the City's new roll and rates.
2. T-111 also holds the utility cost lenses and the deferred Rider T question; T-107 holds the July doc-drift list (P2.5). Now T-146 and T-147.
3. **Open asks with no ID**, so no tool lists them: the GTFS fallback, the "$0" water panel for 43 neighbourhoods (specialist build), the licence gap for `web/notebooks/`, `web/verified/` and `output/historical_roll_gaps.json`, the README school bullet, and the notebook-recheck retry. Now T-148 to T-152, in that order except that the licence gap is T-150 and the school bullet T-151. The licence gap joins the release items.
4. The 12 "Last reconciled" paragraphs were history, not backlog, and are now in `docs/TODO_archive.md`.

## 6. Result

125 numbered items became 83, plus the 8 new IDs in §5: 91 open.
