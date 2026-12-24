"""Tests for scripts/check_pr_body.py: a high-risk PR can't merge silent about its review.

The review lines are copied from merged PRs (2026-11 and 2026-12): the wording
varies, and a pattern written from the documented form alone misses real ones."""

import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_pr_body as cb  # noqa: E402

CODE = ["src/a.py", "docs/X.md"]

RAN = [
    "Code review: medium, 9 findings: 8 fixed with a test each, 1 left on purpose",
    "Code review: low, 0 findings; security: 0 findings",
    "- `Code review:` low, 1 finding: 1 fixed (the rename hid a lost answer).",
    "**Code review:** low. It skipped `tests/` under its rules and gave 1 nit: the entry format.",
    "Code review (medium): 7 findings.",
    "- Code review (medium): 10 findings.\n  - Fixed: the cache key",
    "- `/code-review low`: no findings.",
    "Code review: `/code-review low` (tooling), one round, no findings.",
    "Code review: `/code-review medium` on the branch found 2 important, 6 nits and 1 pre-existing. Fixed:",
    "Code review: `/code-review medium` ran on the branch and gave 1 important + 4 nits.",
    "Code review: medium (src/, CI). One important finding fixed: a stalled host",
    "Code review: medium, 6 findings; 4 fixed, 2 skipped.",
    "Code review: security: 0 findings; medium, 4 findings: fixed",
    "Code review: medium (security-sensitive paths), 3 security findings, all fixed",
    "Code review: the page (#122) had `/code-review medium`, 0 important findings.",
    "Code review: medium on the whole diff, run twice after a rebase,\n12 findings: all fixed",
]

DID_NOT_RUN = [
    "Code review: not run.",
    "Code review: `/code-review` not run",
    "Code review: not run yet. Run `/code-review medium` before merge.",
    "Code review: not run (medium tier; required only on high), 0 findings",
    "Code review: not run (trial off here); security: 0 findings, reviewed inline",
    "Code review: none run; self-read of the diff, no findings",
    "Code review: self-review of the diff only (no /code-review run), 1 finding, kept as intended",
    "Code review: skipped. The diff is copy only plus two guard regexes.",
    "Code review: `/code-review low` returned nothing, because that level skips test files",
    "Code review: medium",
    "Code review: medium. Security: 0 findings",
    "Code review: medium, security 0 findings",
    "Code review (medium): not run, 0 findings",
    "Code review: medium, not run yet; security 0 findings",
    "Code review: medium; /security-review found 0 findings",
    "Code review: medium pending, no findings yet",
    "Code review: will run `/code-review medium` before merge, no findings yet",
    "Code review: skipped `/code-review medium`, no findings",
    "Code review: read by hand, confidence high, no issues",
    "Code review: high risk but tiny, no issues",
    "Code review: small change to a high-risk file, no issues",
    "Code review: 1 finding by reading it through; medium felt like too much",
    "Code review: 3 issues fixed by hand; `/code-review medium` returned nothing",
    "Code review: medium\nTested: by hand, 2 issues found",
    "Code review:\nTested: medium suite, 0 issues",
    "We should run `/code-review medium` here; it usually has 5 findings.",
]


@pytest.mark.parametrize("line", RAN)
def test_a_reported_review_passes(line):
    assert cb.check(f"Risk: high (`src/a.py`)\n{line}\n", CODE) == []


@pytest.mark.parametrize("line", DID_NOT_RUN)
def test_high_risk_without_a_review_fails(line):
    failures = cb.check(f"Risk: high (`src/a.py`)\n{line}\n", CODE)
    assert len(failures) == 1 and failures[0].startswith("high risk")


@pytest.mark.parametrize("tier", ["low", "medium"])
def test_lower_tiers_need_no_review_line(tier):
    assert cb.check(f"Risk: {tier} (`scripts/`)", CODE) == []


@pytest.mark.parametrize("body", ["", "Risk: CI only; a wrong `pages.yml` leaves the last site live.",
                                  "The risk: high winds", "```\nRisk: low\n```", "<!-- Risk: low -->"])
def test_code_without_a_tier_fails(body):
    failures = cb.check(body, CODE)
    assert len(failures) == 1 and failures[0].startswith("no risk tier")


@pytest.mark.parametrize("line", ["Risk: high (`x`)", "**Risk:** high (`x`).", "- Risk: high (web/)",
                                  "- `Risk:` high", "Risk: high by path (`src/x.py`)", "Sync.\r\n\r\nRisk: high\r\n"])
def test_tier_forms_seen_in_merged_prs(line):
    assert cb.stated_tier(line) == "high"


def test_the_highest_stated_tier_counts():
    assert cb.stated_tier("Risk: low (docs)\nRisk: high (`src/`)\nRisk: medium") == "high"


@pytest.mark.parametrize("line, tier", [
    ("Risk: low (docs), high (`tests.yml`)", "high"),
    ("Risk: medium/high (`src/`)", "high"),
    ("Risk: medium (`scripts/`, no high path)", "medium"),
    ("Risk: low. Nothing high here.", "low"),
    ("Risk: low, a high-traffic page", "low"),
])
def test_a_line_naming_several_tiers_counts_as_the_highest(line, tier):
    assert cb.stated_tier(line) == tier


def test_an_example_in_a_code_fence_is_not_a_review():
    assert cb.check("Risk: high\n```\nCode review: medium, 4 findings\n```\n", CODE)


def test_docs_only_needs_nothing():
    assert cb.check("", ["docs/X.md", "TODO.md"]) == []


# --- the command, on a real repo ---

def _git(root, *args):
    who = ["-c", "user.name=t", "-c", "user.email=t@t"]
    subprocess.run(["git", "-C", str(root), *who, *args], check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A `work` branch off `master` that changes one code file."""
    monkeypatch.delenv("PR_BODY", raising=False)
    monkeypatch.delenv("HEAD_REF", raising=False)
    (tmp_path / "docs").mkdir()
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "a.py").write_text("x = 1\n" * 20)
    (tmp_path / "src" / "b.py").write_text("y = 2\n" * 20)
    _git(tmp_path, "init", "-q", "-b", "master")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-qm", "base")
    _git(tmp_path, "checkout", "-qb", "work")
    (tmp_path / "src" / "a.py").write_text("x = 2\n")
    _git(tmp_path, "commit", "-qam", "code")
    return tmp_path


def _run(repo, base="master"):
    return cb.main(["--root", str(repo), "--base", base])


def test_command_reads_the_body_from_the_environment(repo, monkeypatch):
    monkeypatch.setenv("PR_BODY", "Risk: high\nCode review: not run")
    assert _run(repo) == cb.EXIT_FAIL
    monkeypatch.setenv("PR_BODY", "Risk: high\nCode review: low, 0 findings")
    assert _run(repo) == cb.EXIT_OK


def test_an_empty_description_fails_as_a_missing_line(repo, monkeypatch):
    """GitHub sends a null body, which the workflow passes as an empty string."""
    monkeypatch.setenv("PR_BODY", "")
    assert _run(repo) == cb.EXIT_FAIL


def test_unreadable_input_is_not_a_pass(repo, monkeypatch):
    assert _run(repo) == cb.EXIT_UNREADABLE, "no body given"
    monkeypatch.setenv("PR_BODY", "Risk: low")
    assert _run(repo, "no-such-ref") == cb.EXIT_UNREADABLE
    assert _run(repo, "work") == cb.EXIT_UNREADABLE, "an empty diff must not read as docs-only"


def test_code_renamed_to_md_is_not_docs_only(repo, monkeypatch):
    _git(repo, "checkout", "-q", "-B", "move", "master")
    _git(repo, "mv", "src/b.py", "docs/b.md")
    _git(repo, "commit", "-qm", "move")
    assert sorted(cb.changed_files(repo, "master")) == ["docs/b.md", "src/b.py"]


def test_a_bot_branch_is_skipped(repo, monkeypatch):
    """refresh.yml lands its data through a PR it merges itself."""
    monkeypatch.setenv("PR_BODY", "Weekly data refresh. Merged by the run.")
    monkeypatch.setenv("HEAD_REF", "bot/refresh-2026-12-21-50859157787")
    assert _run(repo) == cb.EXIT_OK
    monkeypatch.setenv("HEAD_REF", "fix/bot/refresh")
    assert _run(repo) == cb.EXIT_FAIL


def test_the_refresh_opens_its_pr_from_a_skipped_branch():
    """Its description has no `Risk:` line, so another prefix would block the data."""
    refresh = (ROOT / ".github" / "workflows" / "refresh.yml").read_text()
    assert f'branch="{cb.BOT_BRANCH}refresh-' in refresh


def test_the_workflow_runs_it_and_reruns_on_an_edited_description():
    """Without `edited`, a corrected description leaves the red check standing."""
    wf = yaml.safe_load((ROOT / ".github" / "workflows" / "pr-body.yml").read_text())
    assert set(wf[True]["pull_request"]["types"]) == {"opened", "synchronize", "reopened", "edited"}
    job = wf["jobs"]["pr-body"]
    assert not job.get("continue-on-error")
    step = job["steps"][-1]
    assert step["run"] == "python3 scripts/check_pr_body.py --base HEAD^1"
    assert not step.get("if") and not step.get("continue-on-error")
    assert step["env"] == {"PR_BODY": "${{ github.event.pull_request.body }}", "HEAD_REF": "${{ github.head_ref }}"}
    assert job["steps"][0]["with"]["fetch-depth"] == 2, "HEAD^1 needs the merge commit's parent"
