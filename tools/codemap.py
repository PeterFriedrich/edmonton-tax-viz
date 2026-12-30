#!/usr/bin/env python3
"""Emit docs/CODEMAP.md — a symbol index for the big single-file front end.

Why this exists: `web/index.html` is ~7,300 lines holding the whole app, so a
session that needs `refreshLegend` has no way to find it except scanning. That
scanning is the dominant context cost of a front-end session (S79). This gives
every symbol a line range and a one-line purpose, so you can jump straight to a
40-line slice instead of paging through 60-line windows hunting for it.

The output is not committed: run this right before reading it. Line numbers go
stale on the next edit, so regenerate, don't cite.
The handoff convention (symbols, not line numbers) still holds for prose; this
file is the lookup table that makes it navigable.

    python tools/codemap.py applyView        # one symbol: range, uses, used by
    python tools/codemap.py --section uses   # the symbols in matching sections
    python tools/codemap.py                  # write the whole docs/CODEMAP.md
    python tools/codemap.py --check          # exit 1 if the local copy is stale
"""
import argparse
import collections
import difflib
import itertools
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "CODEMAP.md"
SRC = ROOT / "web" / "index.html"

# A symbol worth indexing: a function declaration, or a top-level const that
# holds an arrow function or a config object. Plain scalar consts are noise.
SYMBOL = re.compile(
    r"^(?P<indent>\s*)(?:async\s+)?(?:function\s+(?P<fn>\w+)"
    r"|const\s+(?P<const>[A-Za-z_]\w*)\s*=\s*(?P<rhs>.*))"
)
ID_ATTR = re.compile(r'\bid="([\w-]+)"')
# The file's own section banners: `// --- title -------`. Grouping by them beats
# one flat 250-row table — you usually know the AREA before the symbol.
BANNER = re.compile(r"^\s*//\s*-{2,}\s*(?P<title>.+?)\s*-{3,}\s*$")
# Identifiers NOT preceded by a dot — i.e. references to a symbol, not property
# access on some object that happens to share the name. Matches the whole body
# in one pass (see reference_graph).
# A spread (`...name()`) IS a reference, so three dots are let through.
IDENT = re.compile(r"(?:(?<![\w$.])|(?<=\.\.\.))([A-Za-z_$][\w$]*)")
# A `//` comment (whole line, or after whitespace, so `https://` survives) or a
# one-line `/* */`.
COMMENT = re.compile(r"(?:^|(?<=\s))//.*$|/\*.*?\*/")


def code_idents(line):
    """Names a line of code refers to, comments left out."""
    return set(IDENT.findall(COMMENT.sub("", line)))


def leading_comment(lines, i):
    """First line of the comment block directly above line i, if any."""
    j = i - 1
    block = []
    while j >= 0:
        s = lines[j].strip()
        if s.startswith("//"):
            block.append(s[2:].strip())
            j -= 1
        elif not s and block:
            break
        else:
            break
    if not block:
        return ""
    # block is bottom-up; the FIRST line of the comment is the topic sentence.
    text = block[-1]
    text = re.sub(r"\s+", " ", text).strip(" -—*")
    return text[:120]


def interesting_const(rhs):
    """Keep arrow functions and structured config; drop scalar constants."""
    rhs = rhs.strip()
    if "=>" in rhs:
        return True
    return rhs.startswith("{") or rhs.startswith("[")


def collect(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    hits = []
    section = "(top)"
    for i, line in enumerate(lines):
        b = BANNER.match(line)
        if b:
            section = b.group("title").strip()
            continue
        m = SYMBOL.match(line)
        if not m:
            continue
        # TOP LEVEL ONLY (indent 4 in this file). Indexing body-level `const`s
        # does not merely add noise — it TRUNCATES the enclosing symbol's range,
        # because a range runs to the next indexed line. changeFor read as
        # "1697-1699" until this was tightened.
        if len(m.group("indent")) > 4:
            continue
        name = m.group("fn")
        if not name:
            name = m.group("const")
            if not interesting_const(m.group("rhs") or ""):
                continue
        hits.append({"name": name, "line": i + 1, "section": section,
                     "why": leading_comment(lines, i)})
    # A symbol ends at its closing bracket: the first later line back at
    # top-level indent. Statements after that belong to no symbol.
    for h, limit in zip(hits, [b["line"] - 1 for b in hits[1:]] + [len(lines)]):
        h["end"] = h["line"]
        for n in range(h["line"] + 1, limit + 1):
            text = COMMENT.sub("", lines[n - 1]).rstrip()
            if not text:
                continue
            if len(text) - len(text.lstrip()) <= 4:
                if text.lstrip()[0] not in "})]`":
                    break
                h["end"] = n
                if text[-1] not in "{([":   # `) {` closes the parameters only
                    break
            h["end"] = n
    return hits, lines


def reference_graph(hits, lines):
    """Who references whom: symbol -> set of other indexed symbols in its body.

    ⚠️ A REGEX COUNT, NOT A CALL GRAPH. It matches an identifier anywhere in a
    symbol's line range, so a name inside a string, or a local variable with the
    same name, counts as an edge. Checked once against a JavaScript parser
    (2026-12-30): 1,114 true edges, none missed, 1 false.

    Exists because the symbol index gives NODES and the questions that actually
    come up about this file ("what breaks if I move this?") are about EDGES.
    """
    names = {h["name"] for h in hits}
    edges = {}
    for h in hits:
        # One pass per line, intersected with the names: one regex per name
        # took 3.3s here, too slow for the hook that runs this on every edit.
        # The declaration line is included: a one-line arrow is all there.
        body = lines[h["line"] - 1:h["end"]]
        edges[h["name"]] = (set().union(*map(code_idents, body)) & names) - {h["name"]}
    return edges


def used_by(name, hits, lines):
    """Lines that refer to `name`, by the symbol they sit in.

    Top-level statements sit in no symbol, so they go under `None`: dropping
    them would hide a real caller.
    """
    owner = {n: h["name"] for h in hits for n in range(h["line"], h["end"] + 1)}
    declared = {h["line"] for h in hits if h["name"] == name}
    out = {}
    # The app is the last script; the markup above it is prose, not references.
    start = max((n for n, l in enumerate(lines, 1) if l.strip() == "<script>"), default=0)
    for n in range(start + 1, len(lines) + 1):
        if n not in declared and name in code_idents(lines[n - 1]):
            out.setdefault(owner.get(n), []).append(n)
    return out


def describe(name, hits, lines):
    """The answer to "where is this, what does it use, what uses it?"."""
    users = used_by(name, hits, lines)
    L = []
    for h in (h for h in hits if h["name"] == name):
        L.append("{}  lines {}–{}  [{}]".format(name, h["line"], h["end"], h["section"]))
        if h["why"]:
            L.append("  " + h["why"])
        uses = sorted(reference_graph(hits, lines)[name])
        L.append("uses {}: {}".format(len(uses), ", ".join(uses) or "nothing indexed"))
    if not L:
        if not users:
            return None
        L.append("{}  not an indexed symbol (a `let`, a scalar or a local)".format(name))
    own = users.pop(name, [])
    top = users.pop(None, [])
    L.append("used by {}:".format(len(users)))
    L += ["  {}  {}".format(who, ", ".join(map(str, at))) for who, at in users.items()]
    if top:
        L.append("  top-level code  " + ", ".join(map(str, top)))
    if own:
        L.append("  itself  " + ", ".join(map(str, own)))
    return "\n".join(L)


def symbol_table(rows):
    L = ["| symbol | lines | what it does |", "|---|---|---|"]
    return L + ["| `{}` | {}–{} | {} |".format(
        h["name"], h["line"], h["end"], h["why"].replace("|", "\\|")) for h in rows]


def element_ids(lines):
    """Element ids in markup order — the control surface, by name."""
    out = []
    seen = set()
    for i, line in enumerate(lines):
        if line.lstrip().startswith("//"):
            continue
        for m in ID_ATTR.finditer(line):
            if m.group(1) not in seen:
                seen.add(m.group(1))
                out.append((m.group(1), i + 1))
    return out


def render():
    hits, lines = collect(SRC)
    ids = element_ids(lines)
    L = [
        "# CODEMAP — `web/index.html`",
        "",
        "**Generated — do not hand-edit.** `python tools/codemap.py`",
        "",
        "`web/index.html` is a single ~{:,}-line file holding the whole front end. "
        "This is the lookup table for it: jump to a symbol's range instead of "
        "scanning. **Line numbers go stale on the next edit — regenerate rather "
        "than citing them.** Prose should still name symbols, not lines.".format(len(lines)),
        "",
        "## Symbols ({} indexed)".format(len(hits)),
        "",
        "Grouped by the file's own `// --- section ---` banners, in file order.",
    ]
    for title, rows in itertools.groupby(hits, key=lambda h: h["section"]):
        L += ["", "### {}".format(title), ""] + symbol_table(rows)
    # --- dependency graph ---------------------------------------------------
    edges = reference_graph(hits, lines)
    sec = {h["name"]: h["section"] for h in hits}
    indeg = collections.Counter()
    for src_name, dsts in edges.items():
        for d in dsts:
            indeg[d] += 1
    total = collections.Counter()
    internal = collections.Counter()
    for src_name, dsts in edges.items():
        for d in dsts:
            total[sec[src_name]] += 1
            if sec[d] == sec[src_name]:
                internal[sec[src_name]] += 1

    L += [
        "",
        "## Dependency graph ({} edges)".format(sum(len(v) for v in edges.values())),
        "",
        "⚠️ **A regex reference count, not a call graph** — a name in a string "
        "counts, and so does a local variable with the same name. For one symbol's "
        "callers, run `python tools/codemap.py NAME`. "
        "Use it for *what is central* and *would this seam hold*, never as ground "
        "truth for a final module boundary.",
        "",
        "**Most depended-on** — moving one of these touches everything below it.",
        "",
        "| symbol | referenced by | section |",
        "|---|---|---|",
    ]
    for name, count in indeg.most_common(15):
        L.append("| `{}` | {} | {} |".format(name, count, sec[name]))
    L += [
        "",
        "**Section self-containment** — share of each section's outgoing edges that "
        "stay inside it. Low means a module cut on this banner would mostly import "
        "its neighbours.",
        "",
        "| section | edges | self-contained |",
        "|---|---|---|",
    ]
    for s in sorted(total, key=lambda s: -(internal[s] / total[s])):
        L.append("| {} | {} | {:.0f}% |".format(s, total[s],
                                                100 * internal[s] / total[s]))
    L += [
        "",
        "## Element ids ({}) — the control surface".format(len(ids)),
        "",
        "| id | line |",
        "|---|---|",
    ]
    L += ["| `#{}` | {} |".format(i, n) for i, n in ids]
    L.append("")
    return "\n".join(L)


def lookup(args):
    hits, lines = collect(SRC)
    missing = 0
    for name in args.name:
        found = describe(name, hits, lines)
        if found is None:
            missing = 1
            near = difflib.get_close_matches(name, [h["name"] for h in hits])
            found = "{}: not in the script. Close: {}".format(name, ", ".join(near) or "none")
        print(found + "\n")
    if args.section:
        titles = list(dict.fromkeys(h["section"] for h in hits))
        picked = [t for t in titles if args.section.lower() in t.lower()]
        for t in picked:
            print("### {}\n".format(t))
            print("\n".join(symbol_table(h for h in hits if h["section"] == t)) + "\n")
        if not picked:
            missing = 1
            print("No section matches. Sections:\n  " + "\n  ".join(titles))
    return missing


def main(argv=None):
    ap = argparse.ArgumentParser(description="Symbol lookup for web/index.html.")
    ap.add_argument("name", nargs="*", help="print these symbols instead of writing the map")
    ap.add_argument("--section", help="print the sections whose title contains this")
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if CODEMAP.md is out of date")
    args = ap.parse_args(argv)
    if args.name or args.section:
        return lookup(args)
    new = render()
    if args.check:
        cur = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if cur != new:
            print("codemap: docs/CODEMAP.md is STALE — run python tools/codemap.py")
            return 1
        print("codemap: up to date")
        return 0
    OUT.write_text(new, encoding="utf-8")
    print("codemap: wrote {}".format(OUT.relative_to(ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
