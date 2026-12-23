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
uncommitted work in those paths. Commits already on the trunk when the handoff
merged and older than its commit count as recorded (`_unrecorded_since`, F18). When nothing is owed it prints NOTHING, which is
what makes the message worth reading when it appears.

⚠️ **Silence here is not "the handoff is complete", only "no code has moved since
it was last committed."** A handoff can be present and wrong, and no diff can see
that. It answers *is there unrecorded work*, not *is the record good*.

⚠️ **Fails silent, always.** It runs at session end and at session start, where
anything it prints competes with the user's own output and a traceback would be
noise at the worst moment. No git, no repo, a shallow clone with no history for
the handoff file — every one of them exits 0 saying nothing. (A detached HEAD
reports normally, as it should.) It
can never be the reason a session ends badly.

⚠️ **THE CHANNEL IS THE HALF THAT WAS WRONG, and no test caught it** (audited
2026-09-16, `docs/FINDINGS_guard_burst.md` §2). The first wiring emitted JSON on
`SessionEnd` and `PreCompact`. Per the hooks reference, both throw it away:

  - `SessionEnd` — *"Claude Code discards their JSON output fields, such as
    `systemMessage`."* Its one candidate surface is **stderr**, and the hook
    was piping stderr to `/dev/null`. ⚠️ The reference's "Shows stderr to user
    only" is its **exit 2** row; on exit 0 stderr goes to the debug log, so
    whether the notice is ever seen there is unverified (F6, T-19 step 2).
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
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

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
ROLES = ("report", "web")  # type: Tuple[str, ...]


def _git(*args):
    """stdout, or None on any failure at all. See the module docstring."""
    r = _git_rc(*args)
    return r[1] if r is not None and r[0] == 0 else None


def _git_rc(*args):
    # type: (*str) -> Optional[Tuple[int, str]]
    """(exit code, stdout), or None when git couldn't run or timed out."""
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
    return proc.returncode, proc.stdout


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


DATED = re.compile(r"^\d{4}-\d{2}-\d{2}")


def handoffs(role="main"):
    # type: (str) -> Optional[Tuple[Optional[Path], List[str]]]
    """(newest committed handoff or None, names of uncommitted ones), or None
    when git can't say.

    Only top-level `.md` files named from a date count: a tracked README
    became the baseline for good (F3). Newest is by when git added the file,
    not by name: `S10` sorts before `S8` (F15), and an edit to an older
    handoff doesn't make it the newest. A handoff written but not committed is
    not the baseline; it is named, since it silenced everything before (F2)."""
    try:
        on_disk = [f.name for f in SUMMARIES.glob("*.md")]
    except OSError:
        return None
    rel = SUMMARIES.relative_to(ROOT).as_posix()
    # Committed means in HEAD's tree, not on disk: a handoff deleted locally is
    # still the record. quotePath off and newline splits keep a name with a
    # space or an accent whole; --relative keys `added` like `rel` when the
    # project is a subfolder of a bigger repo (ls-tree is cwd-relative already).
    q = ("-c", "core.quotePath=false")
    tree = _git(*q, "ls-tree", "--name-only", "HEAD", rel + "/")
    log = _git(*q, "log", "--relative", "--no-renames", "--diff-filter=A",
               "--format=%x00%ct", "--name-only", "--", rel)
    if tree is None or log is None:
        return None
    added = {}  # type: Dict[str, int]
    for chunk in log.split("\x00")[1:]:
        lines = chunk.strip().split("\n")
        for path in lines[1:]:
            if path:
                added.setdefault(path, int(lines[0]))  # newest add first

    def mine(n):
        # type: (str) -> bool
        return bool(n.endswith(".md") and DATED.match(n) and role_of(n) == role)

    committed = [p[len(rel) + 1:] for p in tree.split("\n")
                 if p.startswith(rel + "/") and "/" not in p[len(rel) + 1:]
                 and mine(p[len(rel) + 1:])]
    uncommitted = sorted(n for n in on_disk if mine(n) and n not in committed)
    if not committed:
        return None, uncommitted
    newest = max(committed, key=lambda n: (added.get(rel + "/" + n, 0), n))
    return SUMMARIES / newest, uncommitted


def own_commits_since(since):
    # type: (int) -> Optional[List[str]]
    """Commits made in THIS checkout from `since` (epoch seconds), from its own
    HEAD reflog (each worktree keeps one), touching SUBSTANTIVE paths.

    With two sessions on one repo, `sha..HEAD` holds the other session's merged
    work too, and the notice would fire on it nearly every session. The reflog
    holds only what was committed here, and counting commits made rather than
    what's on HEAD keeps a squash merge from hiding them. Only `commit…`
    entries count: a rebase or cherry-pick copies a commit whose original
    `commit:` entry is already here, and `merge`/`pull` bring in others' work.
    Limit: a fresh clone has an empty reflog, so it stays silent there."""
    refl = _git("reflog", "--format=%H %ct %gs")
    if refl is None:
        return None
    shas = []  # type: List[str]
    for ln in refl.split("\n"):
        parts = ln.split(" ", 2)
        if (len(parts) == 3 and parts[2].startswith("commit")
                and int(parts[1]) >= since and parts[0] not in shas):
            shas.append(parts[0])
    if not shas:
        return []
    # --ignore-missing: an abandoned commit may have been garbage-collected.
    # --min-parents=1: a scaffold's root commit is not work owing a handoff.
    out = _git("log", "--no-walk", "--ignore-missing", "--no-merges",
               "--min-parents=1", "--format=%h %s", *shas, "--", *SUBSTANTIVE)
    if out is None:
        return None
    return [ln for ln in out.strip().split("\n") if ln]


def _unrecorded_since(last):
    # type: (str) -> Optional[List[str]]
    """Substantive commits in `last..HEAD`, less those already on the trunk
    when the handoff merged that are older than the handoff commit.

    A handoff PR cut before the last work PR merged leaves that work outside
    its ancestry, so `..HEAD` alone reported it (F18). Time alone isn't the
    test: a commit's time is its machine's clock, and a branch made before the
    handoff but merged after it is unrecorded work. So the time cutoff applies
    only to what had already landed when the handoff merged. Left open: work
    from another clone that merged between the handoff's commit and its merge.
    `>=` keeps a commit made in the handoff's own second."""
    t = _git("log", "-1", "--format=%ct", last)
    # --no-merges: a merge commit restates its branch's changes, and counting
    # both reports every PR twice.
    out = _git("log", "--no-merges", "--format=%H %ct %h %s",
               f"{last}..HEAD", "--", *SUBSTANTIVE)
    # The oldest first-parent descendant of `last` is the commit that landed
    # it; its first parent is the trunk just before.
    path = _git("rev-list", "--first-parent", "--ancestry-path",
                f"{last}..HEAD")
    if out is None or path is None or not t or not t.strip():
        return None
    since = int(t.strip())
    landed = set()  # type: Set[str]
    if path.strip():
        pre = _git("rev-list", f"{last}..{path.split()[-1]}^1")
        if pre is None:
            return None
        landed = set(pre.split())
    commits = []  # type: List[str]
    for ln in out.strip().split("\n"):
        parts = ln.split(" ", 2)
        if len(parts) == 3 and (parts[0] not in landed
                                or int(parts[1]) >= since):
            commits.append(parts[2])
    return commits


def gap():
    # type: () -> Optional[Dict[str, object]]
    """``{handoff, commits, dirty, own, uncommitted}`` when something is
    unrecorded, else None. ``handoff`` is None when none is committed yet
    (F1); ``uncommitted`` names handoffs written but not committed (F2).

    ⚠️ Comment-style type hints and `typing` imports, not `str | None`: this
    runs from a hook whose fallback interpreter is the system `python3`, which
    can be as old as **3.6** (Oracle Linux 8). A report can demand an
    interpreter; a hook cannot."""
    if not SUMMARIES.is_dir():
        return None
    found = handoffs(session_role())
    if found is None:
        return None
    handoff, uncommitted = found

    if handoff is None:
        # No handoff committed yet (F1): everything after the first commit.
        if ROLES:
            commits = own_commits_since(0)
        else:
            out = _git("log", "--no-merges", "--min-parents=1", "--format=%h %s",
                       "HEAD", "--", *SUBSTANTIVE)
            commits = None if out is None else [
                ln for ln in out.strip().split("\n") if ln]
    else:
        rel = handoff.relative_to(ROOT).as_posix()
        last = _git("log", "-1", "--format=%H %ct", "--", rel)
        if not last or not last.strip():
            return None  # no history for it (shallow clone)
        sha, t = last.split()
        commits = (own_commits_since(int(t)) if ROLES
                   else _unrecorded_since(sha))
    if commits is None:
        return None

    status = _git("status", "--porcelain", "--", *SUBSTANTIVE)
    dirty = len([ln for ln in (status or "").strip().split("\n") if ln])

    if not commits and not dirty and not uncommitted:
        return None
    return {"handoff": handoff.name if handoff else None, "commits": commits,
            "dirty": dirty, "own": bool(ROLES), "uncommitted": uncommitted}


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
    it. A hook without its executable bit is skipped too, with only a hint
    (F12). Offline: one `git config` read and a file-mode check, no network.
    Only `git config`'s exit 1 means unset: git missing, a timeout or a broken
    config is a failed check, not "hooks off" (F14), and stays silent."""
    hooks = ROOT / ".githooks"
    if not (hooks / "pre-push").is_file():
        return None
    r = _git_rc("config", "--path", "--get", "core.hooksPath")
    if r is None or r[0] not in (0, 1):
        return None
    fixes = []
    p = Path(r[1].strip())
    if r[0] == 1 or (p if p.is_absolute() else ROOT / p).resolve() != hooks.resolve():
        fixes.append("`core.hooksPath` isn't `.githooks`: run "
                     "`git config core.hooksPath .githooks` (CLAUDE.md)")
    if not os.access(str(hooks / "pre-push"), os.X_OK):
        fixes.append("`.githooks/pre-push` isn't executable: run `chmod +x "
                     ".githooks/pre-push`, and with `core.fileMode=false` also "
                     "`git update-index --chmod=+x .githooks/pre-push`")
    if not fixes:
        return None
    return ("⚠️ The repo's git hooks are off, so `.githooks/pre-push` won't stop "
            "a push to a branch whose PR already merged. " + "; ".join(fixes) + ".")


def message(g, at_start=False):
    bits = []
    if g["commits"]:
        bits.append(f"{len(g['commits'])} commit(s) touching "
                    f"{'/'.join(SUBSTANTIVE[:4])}/…")
    if g["dirty"]:
        bits.append(f"{g['dirty']} uncommitted file(s) in those paths")
    what = " and ".join(bits)
    made = "were made in this checkout" if g.get("own") else "landed"
    lines = []
    if what and g["handoff"] is None:
        lines.append(f"⚠️ No handoff in `session-summary/` has been committed "
                     f"yet, and {what} {made} since the first commit.")
    elif what:
        lines.append(f"⚠️ {what} {made} after `session-summary/{g['handoff']}` "
                     f"was last committed — that handoff records none of it.")
    for c in g["commits"][:5]:
        lines.append(f"    {c}")
    if len(g["commits"]) > 5:
        lines.append(f"    …+{len(g['commits']) - 5} more")
    for name in g.get("uncommitted", []):
        lines.append(f"⚠️ `session-summary/{name}` isn't committed, so this "
                     f"check can't count from it. If it records the work, "
                     f"commit it.")
    if not what or g.get("uncommitted"):
        pass  # the uncommitted line already says what to do
    elif g["handoff"] is None:
        lines.append(("Whatever produced it is out of context now. Read those "
                      "commits and write" if at_start else "Write") +
                     " a handoff with /handoff before " +
                     ("starting new work" if at_start else
                      "the context is gone") + " (CLAUDE.md).")
    elif at_start:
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
