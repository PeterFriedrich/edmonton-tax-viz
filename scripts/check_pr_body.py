"""PR-description guard: a high-risk PR says which `/code-review` ran and what it found.

``docs/CHANGE_PIPELINE.md`` steps 1.7 and 2.2 require a review on a high-risk PR.
As a written rule it gets skipped, mostly openly ("Code review: not run"), and
nothing stopped the merge. On a pull request this fails when:

  1. **NO TIER.** A file other than ``.md`` changed and no line starts with
     ``Risk: low``, ``Risk: medium`` or ``Risk: high``. A docs-only PR needs nothing.
  2. **HIGH RISK, NO REVIEW.** The stated tier is high and no ``Code review:`` line
     gives a level and then a finding count ("medium, 4 findings: ..."). "Not
     run" fails whatever the reason.

Skipped: a ``bot/`` branch, which the weekly refresh opens and merges itself.

Ported by hand from ``cc-data-project-template`` PR #165, without its opt-outs
(the fit-table answer and the ``copier update`` exception), which don't apply here.

⚠️ It reads what the description CLAIMS. It can't tell that a review ran, that a
later commit was reviewed, or that the tier is right: it computes no tier from
the paths (``docs/CHANGE_PIPELINE.md`` step 2.2 is still the author's to follow).

A red run is fixed by editing the description, which starts a new run. GitHub's
"Re-run jobs" replays the old text.

Exit codes: 0 ok; 10 a line is missing or a review is owed; 2 the check couldn't
read its input (also argparse's).

Usage:
    python scripts/check_pr_body.py --base origin/master --body-file body.md
    PR_BODY=... HEAD_REF=... python scripts/check_pr_body.py --base HEAD^1   # CI
"""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXIT_OK = 0
EXIT_UNREADABLE = 2
EXIT_FAIL = 10

PIPELINE = "docs/CHANGE_PIPELINE.md"
BOT_BRANCH = "bot/"

TIERS = ("low", "medium", "high")
LEVEL = r"(?:low|medium|xhigh|high|max|ultra)"
# Code fences and HTML comments hold examples, not claims.
NOT_PROSE = re.compile(r"<!--.*?-->|^[ \t]*(```|~~~).*?^[ \t]*\1", re.S | re.M)
RISK = re.compile(r"^[\s>\-+]*risk\s*:\s*((?:low|medium|high)\b.*)", re.I | re.M)
# A line may name a tier per path: "low (docs), high (tests.yml)". The reasons in
# brackets and a later sentence don't state one.
ASIDE = re.compile(r"\([^)]*\)|\.\s.*")
TIER = re.compile(r"\b(low|medium|high)\b(?!-)", re.I)
# "Code review: ...", "Code review (medium): ...", "/code-review low: ...".
REVIEW = re.compile(
    rf"(?:^[\s>\-+]*|[.;]\s+)/?code[ -]review(?P<level>\s*\([^)\n]*\)|\s+{LEVEL})?\s*:"
    r"(?P<text>.*(?:\n(?!\s*$|[\s>\-+]*[A-Z][\w ]{0,20}:).*)*)", re.I | re.M)
# The security review's own result, up to the end of its clause; "3 security findings" stays.
SECURITY = re.compile(r"/?\bsecurity\b(?!\s+(?:finding|nit|issue))(?:[^;,.)]|\.(?!\s|$))*", re.I)
# The level opens the line or follows `/code-review`; elsewhere "high" is just a word.
RAN_AT = re.compile(rf"(?:^\W*|code-review\s+){LEVEL}\b(?![ -](?:risk|tier))", re.I)
COUNT = re.compile(r"\b(?:\d+|no|zero|one|two|three|four|five|six|seven|eight|nine|ten)\s+"
                   r"(?:[\w-]+\s+)?(?:findings?|nits?|issues?|important)\b", re.I)
NOT_RUN = r"not (?:yet )?(?:been )?run|none run|no review|pending|will run|to run"
DECLINED = re.compile(rf"\b(?:{NOT_RUN}|none|skipped)\b", re.I)
# After the level, "skipped" is about files or findings: "low. It skipped `tests/`".
DECLINED_AFTER_LEVEL = re.compile(rf"\b(?:{NOT_RUN})\b", re.I)

EXPECTED = "`Code review: medium, 4 findings: 3 fixed, 1 intended`"


def prose(body: str) -> str:
    """The description without examples, bold marks or backticks."""
    return re.sub(r"[*`]", "", NOT_PROSE.sub("", body))


def stated_tier(body: str) -> str | None:
    """The highest tier any `Risk:` line states."""
    stated = (t.lower() for line in RISK.findall(prose(body)) for t in TIER.findall(ASIDE.sub("", line)))
    return max(stated, key=TIERS.index, default=None)


def review_lines(body: str) -> list[str]:
    """The text of each review line, its level first."""
    return [f"{m['level'] or ''} {m['text']}".strip() for m in REVIEW.finditer(prose(body))]


def reports_review(line: str) -> bool:
    """A level, then a finding count, and no "not run" before the count. A
    security review's result doesn't count."""
    line = SECURITY.sub("", line)
    level = RAN_AT.search(line)
    count = level and COUNT.search(line, level.end())
    return bool(count and not DECLINED.search(line[:level.start()])
                and not DECLINED_AFTER_LEVEL.search(line[level.end():count.start()]))


def check(body: str, files: list[str]) -> list[str]:
    """Failures for a PR with this description and these changed files."""
    if all(f.endswith(".md") for f in files):
        return []
    tier = stated_tier(body)
    if tier is None:
        return ["no risk tier. Start a line with `Risk: low`, `Risk: medium` or `Risk: high` "
                f"and name the path that sets it ({PIPELINE} step 2.2)"]
    if tier != "high":
        return []
    lines = review_lines(body)
    if any(reports_review(l) for l in lines):
        return []
    said = f"the review line says \"{' '.join(lines[0].split())[:80]}\"" if lines else "there is no `Code review:` line"
    return [f"high risk, and {said}. Run `/code-review` and give its level, then its finding count: {EXPECTED}"]


def changed_files(root: Path, base: str) -> list[str]:
    """Paths changed since ``base``. A rename lists both names, so code moved to
    a ``.md`` still counts as code."""
    out = subprocess.run(["git", "-C", str(root), "diff", "--name-only", "--no-renames", "-z", f"{base}...HEAD"],
                         capture_output=True, text=True, check=True).stdout
    return [f for f in out.split("\0") if f]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--base", required=True, help="git ref the PR merges into")
    p.add_argument("--body-file", type=Path, help="the description (default: $PR_BODY)")
    args = p.parse_args(argv)

    branch = os.environ.get("HEAD_REF", "")
    if branch.startswith(BOT_BRANCH):
        print(f"OK  `{branch}` is a scheduled job's branch; not checked")
        return EXIT_OK

    body = args.body_file.read_text() if args.body_file else os.environ.get("PR_BODY")
    if body is None:
        print("ERROR  no description: pass --body-file or set PR_BODY")
        return EXIT_UNREADABLE
    try:
        files = changed_files(args.root, args.base)
    except subprocess.CalledProcessError as e:
        print(f"ERROR  can't diff against `{args.base}`: {e.stderr.strip()}")
        return EXIT_UNREADABLE
    if not files:
        print(f"ERROR  no changed files against `{args.base}`")
        return EXIT_UNREADABLE

    failures = check(body, files)
    for f in failures:
        print(f"FAIL  {f}")
    if failures:
        print("\nEdit the PR description; that starts a new run. \"Re-run jobs\" replays the old text.")
        return EXIT_FAIL
    print(f"OK  {len(files)} changed file(s); stated risk: {stated_tier(body) or 'none'}")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
