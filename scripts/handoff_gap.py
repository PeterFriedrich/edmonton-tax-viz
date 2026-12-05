"""What has landed since the newest handoff — the evidence a session-end nag lacks.

`CLAUDE.md` requires a written record in `session-summary/` before context is
lost, and six places say so: three `CLAUDE.md` lines, the `PreCompact` hook, the
`SessionEnd` hook, and the audit skill's Step 5. **The rule was never
under-supplied.** What was missing is that the two hooks fired the same sentence
whether eight PRs had landed or none — *"if you did substantive work, reconcile
TODO.md and run /handoff"* — so they could not distinguish a session that owed a
handoff from one that did not, and a warning that always fires is one you learn
to skim. That is this project's named failure mode (`_classify`, ~70 days into a
log nobody read), applied to its own session ritual.

So this replaces the instruction with the measurement: **commits touching
substantive paths that landed after the newest handoff's own last commit**, plus
uncommitted work in those paths. When nothing is owed it prints NOTHING, which is
what makes the message worth reading when it appears.

⚠️ **Silence here is not "the handoff is complete", only "no code has moved since
it was last committed."** A handoff can be present and wrong, and no diff can see
that. It answers *is there unrecorded work*, not *is the record good*.

⚠️ **Fails silent, always.** It runs at session end and at session start, where
anything it prints competes with the user's own output and a traceback would be
noise at the worst moment. No git, no repo, a detached HEAD, a shallow clone with
no history for the handoff file — every one of them exits 0 saying nothing. It
can never be the reason a session ends badly.

⚠️ **THE CHANNEL IS THE HALF THAT WAS WRONG, and no test caught it** (audited
2026-09-16, `docs/FINDINGS_guard_burst.md` §2). The first wiring emitted JSON on
`SessionEnd` and `PreCompact`. Per the hooks reference, both throw it away:

  - `SessionEnd` — *"Claude Code discards their JSON output fields, such as
    `systemMessage`."* Its one documented surface is **stderr** ("Shows stderr
    to user only"), and the hook was piping stderr to `/dev/null`.
  - `PreCompact` — *"Claude Code discards a PreCompact hook's `systemMessage`
    and `continue` fields."* `additionalContext` is not one of its fields
    (it sits in the top-level-`decision` group), and exit-0 stdout goes to the
    debug log. **Its only surface is exit 2, which BLOCKS compaction** — and on
    an auto-compact recovering from a context-limit error, blocking fails the
    request outright. A guard that swears it can never end a session badly may
    not use that. So the PreCompact hook is gone, not rewired.
  - `SessionStart` is the channel that works, and it covers what PreCompact was
    reaching for: it fires with `source: "compact"` **after** a compaction and
    `source: "clear"` **after** `/clear` — the two moments `CLAUDE.md` names —
    and its `additionalContext` is documented to reach Claude, with
    `systemMessage` shown to the user.

18 tests pinned the JSON *shape* and none asked whether anything reads it
(`check-where-the-value-can-be-wrong`). The tests below now pin the channel.

Usage:
    python scripts/handoff_gap.py                  # plain text, or nothing
    python scripts/handoff_gap.py --session-start  # SessionStart hook shape
    python scripts/handoff_gap.py --session-end    # SessionEnd: stderr, no JSON
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
SUMMARIES = ROOT / "session-summary"

# Work that belongs in a handoff. `docs/` is deliberately OUT: a docs-only change
# is usually the handoff itself, or a DECISIONS row that is already its own
# record, and counting it would make the message fire after every commit — which
# is the always-on nag this replaces.
SUBSTANTIVE = ("src", "tests", "tools", "scripts", "web", ".github", "main.py")

# Merged branches left on origin. `delete_branch_on_merge` is off by Peter's
# choice (2026-10-12): he approves each prune, and asked to be told at 90. The
# first prune of this kind removed 225 that nobody had counted.
BRANCH_REMINDER_AT = 90

# A repo with a second Claude session on a worktree (`~/<repo>-<role>`, see the
# server CLAUDE.md) lists the role here, and that session ends its handoff
# names with `-<role>`. tests/test_loaded_path.py reads this same tuple to keep
# 3 handoffs per role (DECISIONS 2026-11-30). Roles are listed, not parsed: the
# text after a session number is often a topic slug (`_S12_pages-deploy-split`).
# It lives here, not in the test, because this hook may run on Python 3.6 and
# can't import a test module.
ROLES = ("report",)  # type: Tuple[str, ...]


def _git(*args):
    """stdout, or None on any failure at all. See the module docstring."""
    try:
        # NOT capture_output=/text=: both are Python 3.7+, and the fallback
        # interpreter here is 3.6.8. They raise TypeError, which the handler
        # below swallows — so the hook would print NOTHING, for ever, while
        # looking healthy. Caught only by running it under python3 (2026-09-16).
        proc = subprocess.run(
            ["git"] + list(args), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            universal_newlines=True, cwd=str(ROOT), timeout=15,
        )
    except Exception:  # noqa: BLE001 — a hook must never raise
        return None
    return proc.stdout if proc.returncode == 0 else None


def role_of(name, roles=None):
    # type: (str, Optional[Tuple[str, ...]]) -> str
    """A handoff's role: a listed `-<role>` or `_<role>` suffix, else "main"."""
    stem = name[:-3]
    for r in ROLES if roles is None else roles:
        if stem.endswith(("-" + r, "_" + r)):
            return r
    return "main"


def session_role():
    # type: () -> str
    """This checkout's role: a worktree named `<main clone>-<role>` for a
    listed role, else "main". Offline: one `git rev-parse`."""
    if not ROLES:
        return "main"
    out = _git("rev-parse", "--git-common-dir")
    if not out or not out.strip():
        return "main"
    common = Path(out.strip())
    main = (common if common.is_absolute() else ROOT / common).resolve().parent.name
    for r in ROLES:
        if ROOT.name == main + "-" + r:
            return r
    return "main"


def newest_handoff(role="main"):
    try:
        files = sorted(f for f in SUMMARIES.glob("*.md") if role_of(f.name) == role)
    except OSError:
        return None
    return files[-1] if files else None


def own_commits_since(sha):
    # type: (str) -> Optional[List[str]]
    """Commits made in THIS checkout after `sha`'s commit time, from its own
    HEAD reflog (each worktree keeps one), touching SUBSTANTIVE paths.

    With two sessions on one repo, `sha..HEAD` holds the other session's merged
    work too, and the notice would fire on it nearly every session. The reflog
    holds only what was committed here, and counting commits made rather than
    what's on HEAD keeps a squash merge from hiding them. Only `commit…`
    entries count: a rebase or cherry-pick copies a commit whose original
    `commit:` entry is already here, and `merge`/`pull` bring in others' work.
    Limit: a fresh clone has an empty reflog, so it stays silent there."""
    t = _git("log", "-1", "--format=%ct", sha)
    refl = _git("reflog", "--format=%H %ct %gs")
    if not t or not t.strip() or refl is None:
        return None
    since = int(t.strip())
    shas = []  # type: List[str]
    for ln in refl.split("\n"):
        parts = ln.split(" ", 2)
        if (len(parts) == 3 and parts[2].startswith("commit")
                and int(parts[1]) > since and parts[0] not in shas):
            shas.append(parts[0])
    if not shas:
        return []
    # --ignore-missing: an abandoned commit may have been garbage-collected.
    out = _git("log", "--no-walk", "--ignore-missing", "--no-merges",
               "--format=%h %s", *shas, "--", *SUBSTANTIVE)
    if out is None:
        return None
    return [ln for ln in out.strip().split("\n") if ln]


def gap():
    # type: () -> Optional[Dict[str, object]]
    """``{handoff, commits, dirty}`` when something is unrecorded, else None.

    ⚠️ Comment-style type hints and `typing` imports, not `str | None`: this
    runs from a hook whose fallback interpreter is the system `python3`, which
    can be as old as **3.6** (Oracle Linux 8). A report can demand an
    interpreter; a hook cannot."""
    handoff = newest_handoff(session_role())
    if handoff is None:
        return None

    rel = handoff.relative_to(ROOT).as_posix()
    last = _git("log", "-1", "--format=%H", "--", rel)
    if not last or not last.strip():
        return None  # never committed, or no history for it (shallow clone)

    if ROLES:
        commits = own_commits_since(last.strip())
        if commits is None:
            return None
    else:
        # --no-merges: a merge commit restates its branch's changes, and
        # counting both reports every PR twice.
        out = _git("log", "--no-merges", "--format=%h %s",
                   f"{last.strip()}..HEAD", "--", *SUBSTANTIVE)
        if out is None:
            return None
        commits = [ln for ln in out.strip().split("\n") if ln]

    status = _git("status", "--porcelain", "--", *SUBSTANTIVE)
    dirty = len([ln for ln in (status or "").strip().split("\n") if ln])

    if not commits and not dirty:
        return None
    return {"handoff": handoff.name, "commits": commits, "dirty": dirty,
            "own": bool(ROLES)}


def merged_branch_reminder():
    # type: () -> Optional[str]
    """A reminder when origin holds BRANCH_REMINDER_AT merged branches, else None.

    Reads the remote-tracking refs as of the last fetch: a session-start hook
    cannot wait on the network. So the count can run high after someone else
    pruned, and the message says to re-count before acting on it."""
    out = _git("branch", "-r", "--merged", "origin/master",
               "--format=%(refname:short)")
    if out is None:
        return None
    n = len([b for b in out.split("\n")
             if b and b not in ("origin", "origin/HEAD", "origin/master")])
    if n < BRANCH_REMINDER_AT:
        return None
    return (f"⚠️ {n} merged branches are sitting on origin (reminder threshold "
            f"{BRANCH_REMINDER_AT}). Tell Peter and ask whether to prune them; "
            f"run `git fetch --prune` and re-count first, and delete nothing "
            f"without his go-ahead (TODO.md \"Branch cleanup\").")


def hooks_reminder():
    # type: () -> Optional[str]
    """A reminder when the repo ships `.githooks/` but git isn't using it, else None.

    `.githooks/pre-push` is what stopped work stranding on merged branches (9
    times in edmonton-tax-viz before it, none since), but git only runs it once
    `core.hooksPath` is set, and a fresh clone or a new cloud VM starts without
    it. Offline: one `git config` read, no network."""
    hooks = ROOT / ".githooks"
    if not (hooks / "pre-push").is_file():
        return None
    out = _git("config", "--path", "--get", "core.hooksPath")
    if out is not None:
        p = Path(out.strip())
        if (p if p.is_absolute() else ROOT / p).resolve() == hooks.resolve():
            return None
    return ("⚠️ The repo's git hooks are off: `core.hooksPath` isn't `.githooks`, so "
            "`.githooks/pre-push` won't stop a push to a branch whose PR already "
            "merged. Run `git config core.hooksPath .githooks` (CLAUDE.md).")


def message(g, at_start=False):
    bits = []
    if g["commits"]:
        bits.append(f"{len(g['commits'])} commit(s) touching "
                    f"{'/'.join(SUBSTANTIVE[:4])}/…")
    if g["dirty"]:
        bits.append(f"{g['dirty']} uncommitted file(s) in those paths")
    what = " and ".join(bits)
    lines = [
        f"⚠️ {what} {'were made in this checkout' if g.get('own') else 'landed'}"
        f" after `session-summary/{g['handoff']}` was last "
        f"committed — that handoff records none of it.",
    ]
    for c in g["commits"][:5]:
        lines.append(f"    {c}")
    if len(g["commits"]) > 5:
        lines.append(f"    …+{len(g['commits']) - 5} more")
    if at_start:
        # At SessionStart the gap belongs to whatever ran before this context —
        # the previous session, or the one this compaction replaced.
        lines.append("Whatever produced it is out of context now. Read those "
                     "commits and either append to that handoff or write a new "
                     "one before starting new work (CLAUDE.md).")
    else:
        lines.append("Append to that file (same session) or write a new one, then "
                     "reconcile TODO.md. CLAUDE.md requires the record before the "
                     "context is gone.")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--session-start", action="store_true",
                    help="SessionStart hook shape (additionalContext + systemMessage)")
    ap.add_argument("--session-end", action="store_true",
                    help="SessionEnd: plain text on stderr, the only surface that event has")
    args = ap.parse_args(argv)

    try:
        g = gap()
        # Not at SessionEnd: a prune or a config fix is not something to start
        # on the way out.
        branches = None if args.session_end else merged_branch_reminder()
        hooks = None if args.session_end else hooks_reminder()
    except Exception:  # noqa: BLE001 — belt and braces; a hook must never raise
        return 0
    if g is None and branches is None and hooks is None:
        return 0  # nothing owed: say nothing, so the message means something

    if args.session_start:
        text = "\n\n".join(
            t for t in (g and message(g, at_start=True), branches, hooks) if t)
        print(json.dumps({
            "systemMessage": text,
            "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": text,
            },
        }))
    elif args.session_end:
        # NOT stdout, and NOT JSON: SessionEnd discards JSON output fields and
        # shows stderr to the user. The hook must not redirect stderr away.
        sys.stderr.write(message(g) + "\n")
    else:
        print("\n\n".join(t for t in (g and message(g), branches, hooks) if t))
    return 0


if __name__ == "__main__":
    sys.exit(main())
