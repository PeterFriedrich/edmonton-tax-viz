"""Tests for scripts/handoff_gap.py (the session-end handoff-gap measurement).

⚠️ Two tests carry the design, and both are about NOT firing:
``test_docs_only_commits_do_not_fire`` and ``test_nothing_owed_prints_nothing``.
The thing this replaces was a hook that printed the same sentence every session
whether work had landed or not; if this fires unconditionally too, it is the same
nag with extra machinery. Silence is the feature.

The rest drive the fail-silent contract — a hook that raises at session end is
noise at the worst possible moment.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import handoff_gap as hg  # noqa: E402


def _run(repo, *args):
    subprocess.run(["git", *args], cwd=repo, check=True,
                   capture_output=True, text=True)


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A real git repo — the script shells out, so a fake would test nothing."""
    _run(tmp_path, "init", "-q", "-b", "main")
    _run(tmp_path, "config", "user.email", "t@example.com")
    _run(tmp_path, "config", "user.name", "T")
    (tmp_path / "session-summary").mkdir()
    (tmp_path / "src").mkdir()
    (tmp_path / "docs").mkdir()
    (tmp_path / "session-summary" / "2026-09-16-s1.md").write_text("# handoff\n")
    _run(tmp_path, "add", "-A")
    _run(tmp_path, "commit", "-qm", "handoff")
    monkeypatch.setattr(hg, "ROOT", tmp_path)
    monkeypatch.setattr(hg, "SUMMARIES", tmp_path / "session-summary")
    # One session: this repo lists the report role, which the role tests below
    # set up themselves.
    monkeypatch.setattr(hg, "ROLES", ())
    return tmp_path


def _commit(repo, path, text="x", msg="work"):
    p = repo / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    _run(repo, "add", "-A")
    _run(repo, "commit", "-qm", msg)


# --- the two that carry the design -------------------------------------------

def test_nothing_owed_prints_nothing(repo, capsys):
    """The handoff is the newest thing: silence, exit 0."""
    assert hg.gap() is None
    assert hg.main([]) == 0
    assert capsys.readouterr().out == ""


def test_docs_only_commits_do_not_fire(repo):
    """A DECISIONS row or a doc edit is already its own record. Counting docs/
    would make this fire after nearly every commit — the always-on nag again."""
    _commit(repo, "docs/DECISIONS.md", msg="docs: a row")
    assert hg.gap() is None


# --- it fires when work is genuinely unrecorded --------------------------------

def test_fires_on_a_substantive_commit(repo):
    _commit(repo, "src/load_x.py", msg="feat: a lens")
    g = hg.gap()
    assert g is not None and len(g["commits"]) == 1
    assert "feat: a lens" in g["commits"][0]
    assert "records none of it" in hg.message(g)


def test_fires_on_uncommitted_work_alone(repo):
    """Unrecorded and unpushed is the worse case, not a lesser one."""
    (repo / "src" / "wip.py").write_text("x")
    g = hg.gap()
    assert g is not None and g["dirty"] == 1 and g["commits"] == []
    assert "uncommitted" in hg.message(g)


def test_counts_only_commits_after_the_handoff(repo):
    """Work recorded by the handoff must not be re-reported forever."""
    _commit(repo, "src/a.py", msg="before")
    (repo / "session-summary" / "2026-09-17-s2.md").write_text("# newer\n")
    _run(repo, "add", "-A")
    _run(repo, "commit", "-qm", "handoff 2")
    assert hg.gap() is None
    _commit(repo, "src/b.py", msg="after")
    g = hg.gap()
    assert len(g["commits"]) == 1 and "after" in g["commits"][0]
    assert g["handoff"] == "2026-09-17-s2.md"


def test_merge_commits_are_not_double_counted(repo):
    """A merge restates its branch's changes; counting both reports every PR twice.

    Both sides change a substantive path: a merge that matches one parent there
    is hidden by `git log`'s path simplification even without `--no-merges`, so
    a one-sided fixture stays green with the flag deleted (T-19 step 1)."""
    _run(repo, "checkout", "-q", "-b", "feat")
    _commit(repo, "src/f.py", msg="feat: thing")
    _run(repo, "checkout", "-q", "main")
    _commit(repo, "src/m.py", msg="main: other")
    _run(repo, "merge", "-q", "--no-ff", "feat", "-m", "Merge pull request #1")
    g = hg.gap()
    assert len(g["commits"]) == 2, g["commits"]


@pytest.mark.parametrize("work_at", [0, 60])
def test_work_merged_beside_the_handoff_branch_is_not_reported(
        repo, monkeypatch, work_at):
    """The handoff PR branches off before the last work PR merges, so the work
    commit is older than the handoff but not its ancestor: `handoff..HEAD`
    alone reported it (S21, 2026-12-04, commit 5209d0c). Made in the
    handoff's own second (60), the order can't be told, so it is reported."""
    t0 = int(subprocess.run(["git", "log", "-1", "--format=%ct"], cwd=repo,
                            capture_output=True, text=True).stdout) + 1000

    def at(dt):
        monkeypatch.setenv("GIT_COMMITTER_DATE", f"@{t0 + dt} +0000")

    _run(repo, "checkout", "-q", "-b", "work")
    at(work_at)
    _commit(repo, "src/a.py", msg="feat: recorded")
    _run(repo, "checkout", "-q", "main")
    _run(repo, "checkout", "-q", "-b", "handoff")
    at(60)
    _commit(repo, "session-summary/2026-09-17-s2.md", msg="handoff 2")
    _run(repo, "checkout", "-q", "main")
    at(70)
    _run(repo, "merge", "-q", "--no-ff", "work", "-m", "Merge work")
    at(80)
    _run(repo, "merge", "-q", "--no-ff", "handoff", "-m", "Merge handoff")
    same_second = ["feat: recorded"] if work_at == 60 else []
    g = hg.gap()
    assert [c.split(" ", 1)[1] for c in (g or {}).get("commits", [])] == same_second
    at(90)
    _commit(repo, "src/b.py", msg="feat: after")
    g = hg.gap()
    assert [c.split(" ", 1)[1] for c in g["commits"]] == ["feat: after"] + same_second


def test_work_dated_before_the_handoff_but_merged_after_it_is_reported(
        repo, monkeypatch):
    """A commit's time is its machine's clock, and a branch made before the
    handoff but merged after it is unrecorded work: the time cutoff covers only
    what was already on the trunk when the handoff merged."""
    t0 = int(subprocess.run(["git", "log", "-1", "--format=%ct"], cwd=repo,
                            capture_output=True, text=True).stdout) + 1000

    def at(dt):
        monkeypatch.setenv("GIT_COMMITTER_DATE", f"@{t0 + dt} +0000")

    _run(repo, "checkout", "-q", "-b", "late")
    at(0)
    _commit(repo, "src/late.py", msg="feat: slow clock or old branch")
    _run(repo, "checkout", "-q", "main")
    _run(repo, "checkout", "-q", "-b", "handoff")
    at(60)
    _commit(repo, "session-summary/2026-09-17-s2.md", msg="handoff 2")
    _run(repo, "checkout", "-q", "main")
    at(70)
    _run(repo, "merge", "-q", "--no-ff", "handoff", "-m", "Merge handoff")
    at(80)
    _run(repo, "merge", "-q", "--no-ff", "late", "-m", "Merge late")
    g = hg.gap()
    assert g is not None
    assert [c.split(" ", 1)[1] for c in g["commits"]] == [
        "feat: slow clock or old branch"]


@pytest.mark.parametrize("roles", [(), ("report",)])
def test_a_commit_in_the_handoffs_second_is_reported(repo, monkeypatch, roles):
    """Both paths compare commit times in whole seconds; `>` dropped work made
    in the handoff commit's second on the ROLES path (tax-viz #942)."""
    monkeypatch.setattr(hg, "ROLES", roles)
    monkeypatch.setenv("GIT_COMMITTER_DATE", "@2000000000 +0000")
    _commit(repo, "session-summary/2026-09-17-s2.md", msg="handoff 2")
    _commit(repo, "src/a.py", msg="feat: same second")
    g = hg.gap()
    assert g is not None and len(g["commits"]) == 1, g


# --- fail-silent contract -----------------------------------------------------

def test_no_handoff_files_is_silent(repo):
    for p in (repo / "session-summary").glob("*.md"):
        p.unlink()
    assert hg.gap() is None


def test_uncommitted_handoff_is_named_and_the_committed_one_is_the_baseline(repo):
    """A written but uncommitted handoff silenced everything (F2). The footing
    is the newest committed handoff; the uncommitted one is named."""
    (repo / "session-summary" / "2026-12-31-s9.md").write_text("# new\n")
    (repo / "src" / "a.py").write_text("x")
    _run(repo, "add", "src/a.py")  # not `add -A`: the handoff stays untracked
    _run(repo, "commit", "-qm", "work")
    g = hg.gap()
    assert g is not None and g["handoff"] == "2026-09-16-s1.md"
    assert len(g["commits"]) == 1 and g["uncommitted"] == ["2026-12-31-s9.md"]
    assert "`session-summary/2026-12-31-s9.md` isn't committed" in hg.message(g)


def test_an_uncommitted_handoff_alone_is_named(repo):
    """Written, not committed, no other work: the state a session-end check
    exists to name. Staged counts as uncommitted too."""
    (repo / "session-summary" / "2026-12-31-s9.md").write_text("# new\n")
    _run(repo, "add", "-A")
    g = hg.gap()
    assert g is not None and g["commits"] == [] and g["dirty"] == 0
    assert "`session-summary/2026-12-31-s9.md` isn't committed" in hg.message(g)


def test_no_committed_handoff_reports_work_after_the_first_commit(repo):
    """Until a first handoff was committed the check said nothing at all (F1).
    A copier project ships `session-summary/.gitkeep`, so the folder stays."""
    (repo / "session-summary" / ".gitkeep").write_text("")
    _run(repo, "add", "-A")
    _run(repo, "rm", "-q", "session-summary/2026-09-16-s1.md")
    _run(repo, "commit", "-qm", "drop the handoff")
    _commit(repo, "src/a.py", msg="feat: early work")
    g = hg.gap()
    assert g is not None and g["handoff"] is None
    assert [c.split(" ", 1)[1] for c in g["commits"]] == ["feat: early work"]
    assert "No handoff in `session-summary/` has been committed" in hg.message(g)
    assert "write a handoff" in hg.message(g, at_start=True)
    # The first handoff written but not committed: still no footing, so both.
    (repo / "session-summary" / "2026-12-31-s9.md").write_text("# new\n")
    g = hg.gap()
    assert g is not None and g["handoff"] is None and len(g["commits"]) == 1
    assert g["uncommitted"] == ["2026-12-31-s9.md"]
    assert "/handoff" not in hg.message(g)  # commit it, don't write another


def test_no_committed_handoff_and_only_the_first_commit_is_silent(
        tmp_path, monkeypatch):
    """A fresh copier project: the scaffold commit is not work owing a handoff."""
    _run(tmp_path, "init", "-q", "-b", "main")
    _run(tmp_path, "config", "user.email", "t@example.com")
    _run(tmp_path, "config", "user.name", "T")
    _commit(tmp_path, "src/a.py", msg="initial")
    (tmp_path / "session-summary").mkdir()
    monkeypatch.setattr(hg, "ROOT", tmp_path)
    monkeypatch.setattr(hg, "SUMMARIES", tmp_path / "session-summary")
    assert hg.gap() is None


@pytest.mark.parametrize("name", ["2026-09-17 s2.md", "2026-09-17-é.md"])
def test_a_committed_handoff_with_a_space_or_accent_is_committed(repo, name):
    """ls-tree quotes non-ASCII paths, and a whitespace split cut the spaced
    name: both read as "isn't committed" and "no handoff committed"."""
    _commit(repo, "session-summary/" + name, msg="handoff 2")
    _commit(repo, "src/a.py", msg="feat: after")
    g = hg.gap()
    assert g["handoff"] == name and g["uncommitted"] == []


def test_a_handoff_deleted_on_disk_is_still_the_baseline(repo):
    """Committed means in HEAD: a local delete must not turn the check into
    "no handoff committed" with the whole history listed."""
    _commit(repo, "src/a.py", msg="feat: before")
    _commit(repo, "session-summary/2026-09-17-s2.md", msg="handoff 2")
    _commit(repo, "src/b.py", msg="feat: after")
    (repo / "session-summary" / "2026-09-17-s2.md").unlink()
    g = hg.gap()
    assert g["handoff"] == "2026-09-17-s2.md"
    assert [c.split(" ", 1)[1] for c in g["commits"]] == ["feat: after"]


def test_add_time_order_holds_in_a_subfolder_project(repo, monkeypatch):
    """`git log --name-only` prints top-level paths; without --relative every
    add time missed and S8 won by name again (F15)."""
    proj = repo / "proj"
    (proj / "session-summary").mkdir(parents=True)
    monkeypatch.setattr(hg, "ROOT", proj)
    monkeypatch.setattr(hg, "SUMMARIES", proj / "session-summary")
    t0 = int(subprocess.run(["git", "log", "-1", "--format=%ct"], cwd=repo,
                            capture_output=True, text=True).stdout) + 1000

    def at(dt):
        monkeypatch.setenv("GIT_COMMITTER_DATE", f"@{t0 + dt} +0000")

    at(0)
    _commit(repo, "proj/session-summary/2026-09-17_S8.md", msg="handoff S8")
    at(5)
    _commit(repo, "proj/src/a.py", msg="feat: recorded by S10")
    at(10)
    _commit(repo, "proj/session-summary/2026-09-17_S10.md", msg="handoff S10")
    at(20)
    _commit(repo, "proj/src/b.py", msg="feat: after")
    g = hg.gap()
    assert g["handoff"] == "2026-09-17_S10.md"
    assert [c.split(" ", 1)[1] for c in g["commits"]] == ["feat: after"]


def test_an_undated_md_is_not_a_handoff(repo):
    """A tracked README.md sorted after every dated name and became the
    baseline for good; an untracked notes.md silenced the check (F3)."""
    _commit(repo, "src/a.py", msg="feat: owed")
    _commit(repo, "session-summary/README.md", msg="docs: readme")
    (repo / "session-summary" / "notes.md").write_text("x")
    g = hg.gap()
    assert g is not None and g["handoff"] == "2026-09-16-s1.md"
    assert len(g["commits"]) == 1 and g["uncommitted"] == []


def test_newest_handoff_is_by_commit_time_not_name(repo, monkeypatch):
    """`S10` sorts before `S8` as text (F15). An edit to an older handoff
    doesn't make it the newest: the time is when the file was added."""
    t0 = int(subprocess.run(["git", "log", "-1", "--format=%ct"], cwd=repo,
                            capture_output=True, text=True).stdout) + 1000

    def at(dt):
        monkeypatch.setenv("GIT_COMMITTER_DATE", f"@{t0 + dt} +0000")

    at(0)
    _commit(repo, "session-summary/2026-09-17_S8.md", msg="handoff S8")
    at(5)
    _commit(repo, "src/a.py", msg="feat: recorded by S10")
    at(10)
    _commit(repo, "session-summary/2026-09-17_S10.md", msg="handoff S10")
    assert hg.gap() is None
    at(20)
    _commit(repo, "session-summary/2026-09-17_S8.md", "typo", msg="fix S8")
    at(30)
    _commit(repo, "src/b.py", msg="feat: after")
    g = hg.gap()
    assert g["handoff"] == "2026-09-17_S10.md"
    assert [c.split(" ", 1)[1] for c in g["commits"]] == ["feat: after"]


def test_not_a_git_repo_is_silent(tmp_path, monkeypatch):
    (tmp_path / "session-summary").mkdir()
    (tmp_path / "session-summary" / "h.md").write_text("x")
    monkeypatch.setattr(hg, "ROOT", tmp_path)
    monkeypatch.setattr(hg, "SUMMARIES", tmp_path / "session-summary")
    assert hg.gap() is None
    assert hg.main([]) == 0


def test_git_missing_is_silent(repo, monkeypatch):
    def boom(*a, **k):
        raise FileNotFoundError("git")
    monkeypatch.setattr(hg.subprocess, "run", boom)
    assert hg.gap() is None
    assert hg.main([]) == 0


def test_main_never_raises_even_if_gap_explodes(repo, monkeypatch, capsys):
    monkeypatch.setattr(hg, "gap", lambda: (_ for _ in ()).throw(RuntimeError("boom")))
    assert hg.main([]) == 0
    assert capsys.readouterr().out == ""


# --- hook output CHANNELS ------------------------------------------------------
#
# ⚠️ These replace two tests that pinned the JSON *shape* on SessionEnd and
# PreCompact — both shapes were well-formed and both events throw the JSON away
# (`docs/FINDINGS_guard_burst.md` §2). A shape test cannot see that. What each
# event actually reads, per the hooks reference:
#
#   SessionEnd    JSON discarded; "Shows stderr to user only"  -> stderr, no JSON
#   SessionStart  additionalContext reaches Claude, systemMessage the user
#   PreCompact    JSON discarded; only surface is exit 2, which BLOCKS -> unusable

def test_session_end_writes_to_stderr_and_emits_no_json(repo, capsys):
    _commit(repo, "src/a.py", msg="work")
    hg.main(["--session-end"])
    captured = capsys.readouterr()
    assert "records none of it" in captured.err
    assert captured.out == "", (
        "SessionEnd discards JSON output fields; anything on stdout is thrown "
        "away. stderr is the only surface that event has."
    )


def test_session_start_carries_the_gap_in_additional_context(repo, capsys):
    import json
    _commit(repo, "src/a.py", msg="work")
    hg.main(["--session-start"])
    payload = json.loads(capsys.readouterr().out)
    assert payload["hookSpecificOutput"]["hookEventName"] == "SessionStart"
    assert "records none of it" in payload["hookSpecificOutput"]["additionalContext"]
    assert "records none of it" in payload["systemMessage"]


def test_session_start_message_does_not_claim_the_same_session(repo, capsys):
    """At SessionStart the gap belongs to a context that is already gone, so the
    end-of-session wording ("append to that file (same session)") is wrong.

    ⚠️ Asserts on what `main(["--session-start"])` actually EMITS, not on
    `message(g, at_start=True)`. The first cut called the helper directly and
    stayed green when the mutation flipped `main`'s call site back to the
    end-of-session wording — `check-where-the-value-can-be-wrong`, committed
    inside the fix for exactly that class, and caught only by mutating it."""
    import json
    _commit(repo, "src/a.py", msg="work")
    hg.main(["--session-start"])
    emitted = json.loads(capsys.readouterr().out)["hookSpecificOutput"]["additionalContext"]
    assert "same session" not in emitted, emitted
    assert "out of context now" in emitted

    hg.main(["--session-end"])
    assert "same session" in capsys.readouterr().err


def test_no_hook_can_block_compaction_or_a_session(repo, capsys):
    """Every mode exits 0. PreCompact's only surface was exit 2, which blocks
    compaction — and on an auto-compact recovering from a context-limit error a
    block fails the request. This script promises it can never end a session
    badly, so it must never hand any event a blocking exit code."""
    _commit(repo, "src/a.py", msg="work")
    for argv in ([], ["--session-start"], ["--session-end"]):
        assert hg.main(argv) == 0, argv
        capsys.readouterr()


def test_long_commit_lists_are_truncated(repo):
    for i in range(9):
        _commit(repo, f"src/f{i}.py", msg=f"work {i}")
    msg = hg.message(hg.gap())
    assert "+4 more" in msg


# --- the fallback interpreter must actually work ------------------------------
#
# The hook prefers `.venv/bin/python` and falls back to the system `python3`,
# which is **3.6.8** on this box. `capture_output=`/`text=` are 3.7+ and raise
# TypeError, which this module's fail-silent handler swallows — so the fallback
# printed NOTHING for ever while looking healthy. A vacuous fallback is worse
# than none, because it reads as working.

def test_source_uses_no_python37_only_subprocess_kwargs():
    # Comment lines are skipped: the fix's own comment NAMES the banned kwargs to
    # explain why they are banned. Mention vs use — the same distinction
    # check_doc_citations.py draws for quoted citations.
    src = "\n".join(
        ln for ln in Path(hg.__file__).read_text().split("\n")
        if not ln.strip().startswith("#")
    )
    for kw in ("capture_output=", "text=True"):
        assert kw not in src, (
            f"{kw} is Python 3.7+; the hook's fallback interpreter is 3.6.8 and "
            f"the failure is SILENT. Use stdout=/stderr=PIPE + universal_newlines."
        )


def test_it_runs_under_the_system_python3(repo, monkeypatch):
    """Not just importable — actually produces the report under the fallback.

    The subprocess keeps this repo's ROLES, so it runs `own_commits_since`, the
    path this repo's hook takes. That path counts only commits made in a LATER
    second than the handoff's, hence the committer date."""
    py3 = "/usr/bin/python3"
    if not Path(py3).exists():
        pytest.skip("no system python3 to check the fallback against")
    monkeypatch.setenv("GIT_COMMITTER_DATE", "2030-01-01T00:00:00")
    _commit(repo, "src/a.py", msg="feat: work")
    out = subprocess.run(
        [py3, "-c",
         "import sys;sys.path.insert(0,%r);import handoff_gap as h;"
         "h.ROOT=__import__('pathlib').Path(%r);h.SUMMARIES=h.ROOT/'session-summary';"
         "sys.exit(h.main([]))" % (str(Path(hg.__file__).parent), str(repo))],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True,
    )
    assert out.returncode == 0, out.stderr
    assert "records none of it" in out.stdout, out.stderr


# --- the wiring IS the feature -------------------------------------------------
#
# Same reasoning as test_ci_workflows.py: a measurement nothing invokes is a
# script, not a guard. settings.json is hand-edited, and a dropped hook is
# invisible — the session simply ends quietly, which is what it does when nothing
# is owed.

def _hook_commands(event):
    import json
    settings = json.loads((Path(hg.__file__).parents[1] / ".claude" / "settings.json").read_text())
    return " ".join(h["command"] for entry in settings["hooks"].get(event, [])
                    for h in entry["hooks"])


def test_both_hooks_invoke_the_gap_script():
    for event, flag in (("SessionStart", "--session-start"), ("SessionEnd", "--session-end")):
        joined = _hook_commands(event)
        assert "handoff_gap.py" in joined, f"{event} no longer runs the gap script"
        assert flag in joined, f"{event} must pass {flag}"
        # The bare `python3` fallback for handoff_gap.py itself: `python3.12`,
        # or template_drift.py's own fallback, must not satisfy it.
        assert re.search(r"(?<![\w.])python3 scripts/handoff_gap\.py", joined), \
            f"{event} needs the no-venv fallback"


def test_the_session_end_hook_does_not_discard_its_own_channel():
    """⚠️ The defect this whole rewiring came from. SessionEnd shows stderr and
    discards everything else, so `2>/dev/null` on that hook silences the guard
    completely — while the hook, the script and every shape test stay green."""
    # Everything after the `cd … || exit 0;` guard, every interpreter branch,
    # any spelling of a stderr redirect.
    joined = _hook_commands("SessionEnd").split("|| exit 0;", 1)[-1]
    assert not re.search(r"(2|&)>\s*/dev/null|2>&1", joined), (
        "the SessionEnd hook is redirecting stderr away, which is the only "
        "surface that event has — the guard would reach nobody"
    )


def test_no_precompact_hook_runs_the_gap_script():
    """PreCompact discards systemMessage/continue, has no additionalContext, and
    sends exit-0 stdout to the debug log. Its only surface is exit 2 = block
    compaction, which this script may never use. Wiring it there is vacuous."""
    assert "handoff_gap.py" not in _hook_commands("PreCompact"), (
        "PreCompact cannot surface an informational message; SessionStart "
        "(source 'compact') is where that signal lands now"
    )


def test_hooks_do_not_reintroduce_the_unconditional_nag():
    """The old hooks echoed a fixed sentence every session. If that string comes
    back, the measurement has been bypassed and the nag is live again."""
    import json
    settings = (Path(hg.__file__).parents[1] / ".claude" / "settings.json").read_text()
    assert "if you did substantive work" not in settings


# --- merged-branch reminder -------------------------------------------------

def _origin(repo, merged=0, unmerged=0):
    """Fake remote-tracking refs: no remote is needed, only the refs."""
    _run(repo, "update-ref", "refs/remotes/origin/master", "HEAD")
    for i in range(merged):
        _run(repo, "update-ref", f"refs/remotes/origin/docs/m{i}", "HEAD")
    if unmerged:
        _run(repo, "checkout", "-q", "-b", "side")
        (repo / "docs" / "side.md").write_text("x")
        _run(repo, "add", "-A")
        _run(repo, "commit", "-qm", "side")
        for i in range(unmerged):
            _run(repo, "update-ref", f"refs/remotes/origin/docs/u{i}", "HEAD")
        _run(repo, "checkout", "-q", "main")


def test_branch_reminder_is_silent_one_below_the_threshold(repo, capsys):
    _origin(repo, merged=hg.BRANCH_REMINDER_AT - 1)
    assert hg.merged_branch_reminder() is None
    assert hg.main(["--session-start"]) == 0
    assert capsys.readouterr().out == ""


def test_branch_reminder_fires_at_the_threshold_with_the_count(repo, capsys):
    _origin(repo, merged=hg.BRANCH_REMINDER_AT)
    assert f"{hg.BRANCH_REMINDER_AT} merged branches" in hg.merged_branch_reminder()
    hg.main(["--session-start"])
    out = json.loads(capsys.readouterr().out)
    assert "merged branches" in out["hookSpecificOutput"]["additionalContext"]
    # no handoff gap exists here, so the handoff sentence must not appear
    assert "handoff" not in out["hookSpecificOutput"]["additionalContext"]


def test_branch_reminder_does_not_count_unmerged_branches(repo):
    _origin(repo, merged=hg.BRANCH_REMINDER_AT - 1, unmerged=5)
    assert hg.merged_branch_reminder() is None


def test_branch_reminder_without_origin_master_is_silent(repo):
    assert hg.merged_branch_reminder() is None


def test_branch_reminder_stays_out_of_session_end(repo, capsys):
    _origin(repo, merged=hg.BRANCH_REMINDER_AT)
    assert hg.main(["--session-end"]) == 0
    io = capsys.readouterr()
    assert io.out == "" and io.err == ""


def test_branch_reminder_and_handoff_gap_are_both_reported(repo, capsys):
    _origin(repo, merged=hg.BRANCH_REMINDER_AT)
    _commit(repo, "src/a.py")
    hg.main(["--session-start"])
    text = json.loads(capsys.readouterr().out)["systemMessage"]
    assert "merged branches" in text and "that handoff records none of it" in text


# --- the hooks-path reminder -------------------------------------------------


def _ship_hooks(repo):
    (repo / ".githooks").mkdir()
    (repo / ".githooks" / "pre-push").write_text("#!/bin/sh\n")
    (repo / ".githooks" / "pre-push").chmod(0o755)


def test_hooks_reminder_fires_when_hooks_path_unset(repo, capsys):
    _ship_hooks(repo)
    hg.main(["--session-start"])
    text = json.loads(capsys.readouterr().out)["systemMessage"]
    assert "git config core.hooksPath .githooks" in text


def test_hooks_reminder_silent_when_hooks_path_set(repo, capsys):
    _ship_hooks(repo)
    _run(repo, "config", "core.hooksPath", ".githooks")
    assert hg.main(["--session-start"]) == 0
    assert capsys.readouterr().out == ""


def test_hooks_reminder_accepts_an_absolute_path(repo):
    _ship_hooks(repo)
    _run(repo, "config", "core.hooksPath", str(repo / ".githooks"))
    assert hg.hooks_reminder() is None


def test_hooks_reminder_fires_on_a_wrong_path(repo):
    _ship_hooks(repo)
    _run(repo, "config", "core.hooksPath", ".git/hooks")
    assert hg.hooks_reminder() is not None


def test_hooks_reminder_fires_when_the_hook_is_not_executable(repo):
    """git skips a hook without its executable bit, with only a hint (F12)."""
    _ship_hooks(repo)
    _run(repo, "config", "core.hooksPath", ".githooks")
    (repo / ".githooks" / "pre-push").chmod(0o644)
    assert "chmod +x .githooks/pre-push" in (hg.hooks_reminder() or "")


@pytest.mark.parametrize("result", [None, (3, ""), (128, "")])
def test_hooks_reminder_silent_when_git_fails(repo, monkeypatch, result):
    """A failed git call is not "hooks off" (F14): git off the PATH or timed
    out (None), a broken config (3), any other error (128). Only exit 1 is
    "unset"."""
    _ship_hooks(repo)
    monkeypatch.setattr(hg, "_git_rc", lambda *a: result)
    assert hg.hooks_reminder() is None


def test_hooks_reminder_names_both_problems_at_once(repo):
    """Unset and not executable: one reminder names both, not one per session."""
    _ship_hooks(repo)
    (repo / ".githooks" / "pre-push").chmod(0o644)
    text = hg.hooks_reminder() or ""
    assert "git config core.hooksPath .githooks" in text
    assert "chmod +x .githooks/pre-push" in text


def test_hooks_reminder_silent_without_githooks(repo):
    assert hg.hooks_reminder() is None


def test_hooks_reminder_stays_out_of_session_end(repo, capsys):
    _ship_hooks(repo)
    assert hg.main(["--session-end"]) == 0
    io = capsys.readouterr()
    assert io.out == "" and io.err == ""


def test_hooks_reminder_expands_a_home_relative_path(repo, monkeypatch):
    _ship_hooks(repo)
    monkeypatch.setenv("HOME", str(repo))
    _run(repo, "config", "core.hooksPath", "~/.githooks")
    assert hg.hooks_reminder() is None


# --- roles: two sessions on one repo, one per worktree (T-27) ---------------

_T = [1_800_000_000]


def _at(repo, *args):
    """git with a committer date one minute after the last one: commit times
    are whole seconds, and own_commits_since compares them."""
    _T[0] += 60
    env = {**__import__("os").environ,
           "GIT_COMMITTER_DATE": f"{_T[0]} +0000", "GIT_AUTHOR_DATE": f"{_T[0]} +0000"}
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True,
                   text=True, env=env)


def _commit_at(repo, path, msg):
    p = repo / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(msg)
    _run(repo, "add", "-A")
    _at(repo, "commit", "-qm", msg)


@pytest.fixture
def two(tmp_path, monkeypatch):
    """A main clone `proj` and a worktree `proj-report`, laid out as on the box.
    The report session's work and handoff were merged into main; then main did
    work."""
    main, wt = tmp_path / "proj", tmp_path / "proj-report"
    main.mkdir()
    _run(main, "init", "-q", "-b", "main")
    _run(main, "config", "user.email", "t@example.com")
    _run(main, "config", "user.name", "T")
    _commit_at(main, "session-summary/2026-09-16-s1.md", "main handoff")
    _run(main, "worktree", "add", "-q", "-b", "r", str(wt))
    _commit_at(wt, "src/old.py", "report work the handoff records")
    _commit_at(wt, "session-summary/2026-09-17-s2-report.md", "report handoff")
    _at(main, "merge", "-q", "--no-ff", "-m", "merge r", "r")
    _commit_at(main, "src/a.py", "main work")
    _run(wt, "checkout", "-q", "--detach", "main")  # as the real report worktree
    monkeypatch.setattr(hg, "ROLES", ("report",))

    def at(root):
        monkeypatch.setattr(hg, "ROOT", root)
        monkeypatch.setattr(hg, "SUMMARIES", root / "session-summary")
    return main, wt, at


def test_session_role_comes_from_the_worktree_name(two, monkeypatch):
    main, wt, at = two
    at(main)
    assert hg.session_role() == "main"
    at(wt)
    assert hg.session_role() == "report"
    monkeypatch.setattr(hg, "ROLES", ())
    assert hg.session_role() == "main"


def test_another_roles_handoff_does_not_silence_this_sessions_gap(two):
    # Main's work came after the merged report handoff, the newest file overall.
    main, wt, at = two
    at(main)
    g = hg.gap()
    assert g is not None and g["handoff"] == "2026-09-16-s1.md"
    assert [c.split(" ", 1)[1] for c in g["commits"]] == ["main work"]


def test_another_sessions_commits_are_not_this_sessions_gap(two):
    main, wt, at = two
    at(wt)
    # Main's work is on HEAD but wasn't made here; the report work was made
    # here, but before the handoff that records it.
    assert hg.gap() is None
    _run(wt, "checkout", "-q", "-b", "r2")
    _commit_at(wt, "src/b.py", "report work")
    g = hg.gap()
    assert g["handoff"] == "2026-09-17-s2-report.md"
    assert [c.split(" ", 1)[1] for c in g["commits"]] == ["report work"]
    assert "made in this checkout" in hg.message(g)


def test_without_roles_the_gap_is_every_commit_since_the_newest_handoff(two, monkeypatch):
    main, wt, at = two
    monkeypatch.setattr(hg, "ROLES", ())
    at(wt)
    g = hg.gap()
    assert g["handoff"] == "2026-09-17-s2-report.md"
    assert [c.split(" ", 1)[1] for c in g["commits"]] == ["main work"]
    assert "landed after" in hg.message(g)
