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

    python tools/codemap.py            # write docs/CODEMAP.md
    python tools/codemap.py --check    # exit 1 if the local copy is stale
"""
import argparse
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "CODEMAP.md"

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
    # End of each symbol = the line before the next one starts.
    for a, b in zip(hits, hits[1:]):
        a["end"] = b["line"] - 1
    if hits:
        hits[-1]["end"] = len(lines)
    return hits, lines


def reference_graph(hits, lines):
    """Who references whom: symbol -> set of other indexed symbols in its body.

    ⚠️ A REGEX COUNT, NOT A CALL GRAPH. It matches an identifier anywhere in a
    symbol's line range, so a name inside a comment or string counts as an edge,
    and a symbol nested in another is attributed to the enclosing range. It is
    good enough to answer "what is central" and "would this seam hold"; it is
    not ground truth for drawing a final module boundary.

    Exists because the symbol index gives NODES and the questions that actually
    come up about this file ("what breaks if I move this?") are about EDGES.
    """
    names = {h["name"] for h in hits}
    edges = {}
    for h in hits:
        body = "\n".join(lines[h["line"]:h["end"]])   # skip the declaration line
        # Tokenize the body ONCE and intersect, rather than running one regex
        # per indexed name over it: the per-name loop is O(symbols x lines) and
        # took 3.3s here against 40ms for the rest of the tool — too slow for a
        # PostToolUse hook that fires on every edit to the file.
        edges[h["name"]] = (set(IDENT.findall(body)) & names) - {h["name"]}
    return edges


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
    src = ROOT / "web" / "index.html"
    hits, lines = collect(src)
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
    last = None
    for h in hits:
        if h["section"] != last:
            last = h["section"]
            L += ["", "### {}".format(last), "",
                  "| symbol | lines | what it does |", "|---|---|---|"]
        why = h["why"].replace("|", "\\|")
        L.append("| `{}` | {}–{} | {} |".format(h["name"], h["line"], h["end"], why))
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
        "⚠️ **A regex reference count, not a call graph** — a name in a comment or "
        "string counts, and a nested symbol is attributed to its enclosing range. "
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if CODEMAP.md is out of date")
    args = ap.parse_args()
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
