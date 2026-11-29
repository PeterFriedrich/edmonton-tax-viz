#!/usr/bin/env python3
"""Stable item IDs in TODO.md: `- [ ] **T-12. Title.**`.

A session (or another project) can then point at one item by ID, and the ID
outlives the item: `todo_archive.py` keeps the bold title, ID included, in the
`## Done` stub, and the body moves to `docs/TODO_archive.md` verbatim.

    python tools/todo_ids.py           check (exit 1 on a problem)
    python tools/todo_ids.py --next    print the next free ID
    python tools/todo_ids.py --assign  give every open item without an ID one, in file order

The check is off until the repo has at least one `T-` ID, so a `copier update`
that brings this file can't turn a project red before it has run `--assign`.
Once on: every open item has an ID; no ID appears twice in open work; and no
open item reuses an ID already in `## Done` or the archive. A Done stub and its
archived body share an ID by design. `**Owner runs:**` lines are exempt:
`server` collates them with an anchored grep on that exact prefix.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

ITEM = re.compile(r"^- \[[ x]\] ")
ID = re.compile(r"^- \[[ x]\] (?:~~)?\*\*T-(\d+)\b")
OWNER_RUNS = re.compile(r"^- \[[ x]\] \*\*Owner runs:")
# An old letter ID such as `**AF. ` becomes an alias: `**T-32 (AF). `.
ALIAS = re.compile(r"^(- \[[ x]\] (?:~~)?\*\*)([A-Z]{1,3}\d{0,2})\. ")
BOLD = re.compile(r"^(- \[[ x]\] (?:~~)?\*\*)")


def _sections(root):
    """(open-work lines with their line numbers, done lines, archive lines)."""
    lines = (root / "TODO.md").read_text(encoding="utf-8").splitlines()
    # A TODO.md from before the template's headings has neither: treat the whole
    # file as open work rather than crash every test run in that repo.
    open_ix = lines.index("## Open work") if "## Open work" in lines else -1
    done_ix = lines.index("## Done") if "## Done" in lines else len(lines)
    work = [(i + 1, l) for i, l in enumerate(lines) if open_ix < i < done_ix]
    done = lines[done_ix + 1:]
    arch = root / "docs" / "TODO_archive.md"
    archived = arch.read_text(encoding="utf-8").splitlines() if arch.exists() else []
    return lines, work, done, archived


def _ids(lines):
    return [int(m.group(1)) for l in lines if (m := ID.match(l))]


def next_id(root=ROOT):
    _, work, done, archived = _sections(root)
    return max(_ids([l for _, l in work] + done + archived), default=0) + 1


def check(root=ROOT):
    """Return a list of problems; empty when fine or not yet adopted."""
    _, work, done, archived = _sections(root)
    if not _ids([l for _, l in work] + done + archived):
        return []
    problems, seen = [], {}
    closed = set(_ids(done)) | set(_ids(archived))
    for n, l in work:
        if not ITEM.match(l) or OWNER_RUNS.match(l):
            continue
        m = ID.match(l)
        if not m:
            problems.append(f"TODO.md:{n}: item has no ID: {l[:70]}")
            continue
        i = int(m.group(1))
        if i in seen:
            problems.append(f"TODO.md:{n}: T-{i} is already used at line {seen[i]}")
        elif i in closed:
            problems.append(f"TODO.md:{n}: T-{i} is reused; a closed item has it")
        seen.setdefault(i, n)
    return problems


def assign(root=ROOT):
    """Give every open item without an ID the next free one. Returns the count."""
    lines, work, _, _ = _sections(root)
    nxt, count = next_id(root), 0
    for n, l in work:
        if not ITEM.match(l) or OWNER_RUNS.match(l) or ID.match(l):
            continue
        if m := ALIAS.match(l):
            new = f"{m.group(1)}T-{nxt} ({m.group(2)}). {l[m.end():]}"
            # A short capitalised first word (`**API. Rate limits.**`) also
            # matches; name each alias so the diff reader can catch that.
            print(f"todo_ids: TODO.md:{n}: T-{nxt} keeps {m.group(2)!r} as an alias")
        elif m := BOLD.match(l):
            new = f"{m.group(1)}T-{nxt}. {l[m.end():]}"
        else:
            new = ITEM.sub(lambda x: f"{x.group(0)}**T-{nxt}.** ", l, count=1)
        lines[n - 1] = new
        nxt, count = nxt + 1, count + 1
    if count:
        (root / "TODO.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return count


def main(argv):
    if "--next" in argv:
        print(f"T-{next_id()}")
        return 0
    if "--assign" in argv:
        print(f"todo_ids: assigned {assign()} ID(s); next is T-{next_id()}")
    problems = check()
    for p in problems:
        print(p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
