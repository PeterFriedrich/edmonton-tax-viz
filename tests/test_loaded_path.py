"""Guards on the LOADED PATH — what every session is told to read before it works.

`CLAUDE.md` names the files a session must open: itself, `TODO.md`, the latest
handoff, the auto-memory index. Measured 2026-09-16 that is **292 KB**, and the
handoff pile is 4% of it — the number the decision to keep one file per session
rests on (`DECISIONS.md` 2026-09-16, rec #4 of the doc-apparatus review).

⚠️ **That 4% is true only while the archive discipline holds, and until this file
nothing enforced it.** `CLAUDE.md` says *"keep the 3 most recent at top level,
archive older"* — a rule with a reader and no check, which is this project's
standing failure mode (`_classify` warned into a log for ~70 days). A lapse is
silent and compounding: nobody notices the 4th file, and the decision stops being
the decision in effect.

Lives in `tests/` rather than as a `scripts/check_*.py` because it needs no CLI,
no report and no exit code of its own — it is a repo invariant, and pytest
already runs on the merge gate. Same shape as `test_ci_workflows.py`.
"""
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SUMMARIES = REPO / "session-summary"

sys.path.insert(0, str(REPO / "scripts"))
# ROLES and the suffix rule live in the SessionStart hook, which reads them too
# and may run on Python 3.6, so it can't import this file.
from handoff_gap import ROLES, role_of  # noqa: E402

# CLAUDE.md, "Token Efficiency": read only the latest, keep the 3 most recent
# PER ROLE. A repo with a second session on a worktree (`<repo>-<role>`) has
# that session end its handoff names with `-<role>` and lists the role in
# `ROLES` in scripts/handoff_gap.py.
# Counted across roles, the keep-3 rule archived the second session's only
# handoff (tax-viz S251), and its next session read the main session's as its
# own. Roles are listed, not parsed: the text after a session number is often a
# topic slug (`_S12_pages-deploy-split`), and a slug read as a role would never
# be archived.
MAX_LIVE = 3


def _role(name: str, roles=ROLES) -> str:
    return role_of(name, roles)


def _by_role(names, roles=ROLES) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    for n in sorted(names):
        groups.setdefault(_role(n, roles), []).append(n)
    return groups


def _live() -> list[str]:
    return sorted(p.name for p in SUMMARIES.glob("*.md"))


def _archived() -> list[str]:
    return sorted(p.name for p in (SUMMARIES / "archive").glob("*.md"))


def role_problems(live, archived, roles=ROLES) -> list[str]:
    """Per role: at most MAX_LIVE live, every archived name sorts before every
    live one, and the role's newest handoff is live. Filenames are
    date-prefixed, so name order is time order within a role."""
    out = []
    lv, ar = _by_role(live, roles), _by_role(archived, roles)
    for role in sorted(set(lv) | set(ar)):
        l, a = lv.get(role, []), ar.get(role, [])
        if len(l) > MAX_LIVE:
            out.append(
                f"{len(l)} {role} handoffs at session-summary/ top level, max "
                f"{MAX_LIVE} per role (CLAUDE.md). Move the oldest into "
                f"session-summary/archive/ in this same PR — `git mv "
                f"session-summary/{l[0]} session-summary/archive/`. Archiving is "
                f"not deletion: the files stay, out of the loaded path.")
        if a and not l:
            out.append(
                f"every {role} handoff is archived; the newest, {a[-1]}, belongs "
                f"at session-summary/ top level — a fresh {role} session would "
                f"otherwise read another role's handoff as its own.")
        elif a and l and a[-1] > l[0]:
            out.append(
                f"session-summary/archive/{a[-1]} is newer than the live {l[0]} "
                f"— the wrong end of the {role} handoffs was archived. The "
                f"top-level files must be each role's {MAX_LIVE} most recent.")
    return out


def test_each_role_keeps_its_newest_handoffs_live():
    """Not just at most three — each role's NEWEST ones. Catches archiving the
    wrong end, and archiving a second session's handoffs to make room for the
    main session's, both of which pass a plain count."""
    problems = role_problems(_live(), _archived())
    assert not problems, "\n".join(problems)


def test_a_role_needs_listing_to_be_counted_apart():
    # tax-viz on 2026-11-30: s239-report archived, main s265-s267 live.
    live = ["2026-11-30-s265.md", "2026-11-30-s266.md", "2026-11-30-s267.md"]
    archived = ["2026-11-26-s263.md", "2026-11-27-s239-report.md", "2026-11-27-s264.md"]
    assert role_problems(live, archived, roles=("report",))
    assert role_problems(live + ["2026-11-27-s239-report.md"], archived[::2],
                         roles=("report",)) == []
    # Unlisted, a topic slug is just a main-session handoff.
    assert _role("2026-11-01_S12_pages-deploy-split.md") == "main"
    assert role_problems(["a.md", "b.md", "c.md", "d.md"], []) != []
    # Archiving the wrong end: a newer file archived, an older one left live.
    assert role_problems(["2026-01-01.md"], ["2026-02-01.md"]) != []


def test_archive_is_where_the_history_actually_is():
    """A floor under the role test above: if the archive were empty, it would
    pass over a repo that had DELETED its history instead of moving it. Coarse —
    only a wholesale wipe trips it — but it needs no git, so it still holds on a
    shallow checkout where the test below fails open."""
    assert len(_archived()) > len(_live())


def archive_deletions(repo) -> list[str] | None:
    """Files ever deleted from `session-summary/archive/`, or None without git.
    The pathspec is all of `session-summary/`, filtered after: on the archive
    alone, git can't see where a moved-out file went, so restoring a role's
    newest handoff (the move the per-role test asks for) read as a deletion
    (tax-viz #893, 2026-12-01)."""
    try:
        out = subprocess.run(
            ["git", "log", "-M", "--diff-filter=D", "--name-only", "--format=",
             "--", "session-summary/"],
            cwd=repo, capture_output=True, text=True, timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if out.returncode != 0:
        return None  # not a git checkout: nothing to check
    return [ln for ln in out.stdout.splitlines()
            if ln.startswith("session-summary/archive/")]


def test_archive_is_never_deleted_from():
    """A floor under the tests above: they pass over a repo that DELETED its
    history instead of moving it. A young repo (no archive yet) and a repo that
    emptied its archive look identical on disk, so ask git: no file under
    `session-summary/archive/` may ever have been deleted. `-M` so a rename
    (re-dating a file, or restoring one to the top level) is not read as a
    deletion. Fails open without git or history (a shallow CI checkout sees
    nothing — tests.yml uses fetch-depth 0 for this reason)."""
    deleted = archive_deletions(REPO)
    if deleted is None:
        return
    assert not deleted, (
        f"{len(deleted)} file(s) were DELETED from session-summary/archive/ "
        f"(e.g. {deleted[0]}). The archive is append-only: it is the only copy "
        f"of what earlier sessions did. Restore them."
    )


def test_restoring_a_handoff_is_not_a_deletion(tmp_path):
    def git(*a):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a],
                       cwd=tmp_path, check=True, capture_output=True)
    (tmp_path / "session-summary" / "archive").mkdir(parents=True)
    for n in ("2026-01-01-s1-report.md", "2026-01-02-s2.md"):
        (tmp_path / "session-summary" / "archive" / n).write_text(n + " body\n")
    git("init", "-q")
    git("add", "-A")
    git("commit", "-qm", "init")
    git("mv", "session-summary/archive/2026-01-01-s1-report.md", "session-summary/")
    git("commit", "-qm", "restore")
    assert archive_deletions(tmp_path) == []
    # A top-level handoff deleted is not the archive's loss: never was counted.
    git("rm", "-q", "session-summary/2026-01-01-s1-report.md")
    git("commit", "-qm", "drop live")
    assert archive_deletions(tmp_path) == []
    git("rm", "-q", "session-summary/archive/2026-01-02-s2.md")
    git("commit", "-qm", "delete")
    assert archive_deletions(tmp_path) == ["session-summary/archive/2026-01-02-s2.md"]
