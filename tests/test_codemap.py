"""Guards for the generated symbol index (tools/codemap.py -> docs/CODEMAP.md).

The map is not committed (2026-12-30, T-143): a session runs
`python tools/codemap.py` right before reading it. See `docs/TOKEN_EFFICIENCY.md`
rule 5. So these test the EXTRACTOR against the current source.

What IS worth guarding is the extractor going **blind**: it is a regex, not a JS
parser, and it currently catches 100% of function declarations only because the
file has a consistent house style. A function written in an unmatched shape
would vanish from the map with no warning. These tests convert "happens to catch
everything" into "required to catch everything".
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, "tools")
import codemap  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
SRC = REPO / "web" / "index.html"

FUNC_DECL = re.compile(r"^\s*(?:async\s+)?function (\w+)")


def test_extractor_indexes_every_function_declaration():
    """No function may be missing from a FRESHLY GENERATED map.

    This is the one that matters: it stops the regex silently going blind if the
    file's style drifts (a nested declaration, an unusual indent, a generator).
    If it fails, fix tools/codemap.py's SYMBOL pattern — do not delete the
    assertion, completeness is the map's whole value.
    """
    declared = {m.group(1) for m in
                (FUNC_DECL.match(l) for l in SRC.read_text(encoding="utf-8").splitlines())
                if m}
    indexed = set(re.findall(r"^\| `(\w+)`", codemap.render(), re.M))
    missing = sorted(declared - indexed)
    assert not missing, (
        f"{len(missing)} function(s) declared in web/index.html but NOT extracted "
        f"by tools/codemap.py: {missing[:10]} — its SYMBOL regex missed them."
    )


def test_extractor_line_ranges_are_ordered_and_in_bounds():
    """A range that runs backwards or past EOF means the parser lost its place."""
    n_lines = len(SRC.read_text(encoding="utf-8").splitlines())
    rows = re.findall(r"^\| `\w+` \| (\d+)–(\d+) \|", codemap.render(), re.M)
    assert rows, "tools/codemap.py extracted no symbols at all"
    for start, end in rows:
        start, end = int(start), int(end)
        assert start <= end, f"range runs backwards: {start}–{end}"
        assert end <= n_lines, f"range {start}–{end} runs past EOF ({n_lines})"


def test_reference_graph_ignores_property_access():
    """`foo.state` must NOT count as a reference to the symbol `state`.

    Without the no-dot lookbehind, every `props.state`-shaped access inflates
    the in-degree of a common name — and in-degree is the number the front-end
    refactor decision reads to find the shared kernel. A graph that silently
    counted property access would make an ordinary symbol look load-bearing.

    ⚠️ Asserted from CALLER's edges, not `state`'s own: `reference_graph`
    strips self-references, so a fixture where `state` is the only symbol
    cannot fail this no matter what the regex does.
    """
    def graph(body_line):
        hits = [{"name": "state", "line": 1, "section": "s", "why": "", "end": 1},
                {"name": "caller", "line": 2, "section": "s", "why": "", "end": 3}]
        lines = ["const state = {};", "const caller = () => {", body_line]
        return codemap.reference_graph(hits, lines)["caller"]

    assert graph("  return state.view;") == {"state"}, "a real reference was missed"
    assert graph("  return foo.state;") == set(), "property access counted as a reference"
    assert graph("  return [...state];") == {"state"}, "a spread reference was missed"


def test_reference_graph_is_not_degenerate_on_the_real_file():
    """A blind graph (all-empty, or everything referencing everything) is the
    failure this catches — it would look fine in the rendered table."""
    hits, lines = codemap.collect(SRC)
    edges = codemap.reference_graph(hits, lines)
    total = sum(len(v) for v in edges.values())
    assert total > 100, f"only {total} edges — the identifier regex went blind"
    assert total < len(hits) ** 2 / 4, f"{total} edges is implausibly dense"
    assert any(edges[h["name"]] for h in hits), "no symbol references any other"


FIXTURE = """<p>alpha in the markup</p>
<script>
    // --- one ----------
    const alpha = p => beta(p);
    let gamma = 1;
    function beta(p) {
      // alpha is only named here
      return `https://x.test/${gamma}`;  // and alpha here
    }
    alpha(gamma);
    // --- two ----------
    function delta() {
      return [...alpha(1)] + beta.alpha;
    }
</script>
"""


def use_fixture(monkeypatch, tmp_path):
    page = tmp_path / "index.html"
    page.write_text(FIXTURE, encoding="utf-8")
    monkeypatch.setattr(codemap, "SRC", page)
    monkeypatch.setattr(codemap, "OUT", tmp_path / "CODEMAP.md")
    return codemap.collect(page)


def test_a_symbol_ends_at_its_closing_bracket(monkeypatch, tmp_path):
    """The statement after `beta` belongs to no symbol: counting it as `beta`'s
    named the wrong caller."""
    hits, _ = use_fixture(monkeypatch, tmp_path)
    assert [(h["name"], h["line"], h["end"]) for h in hits] == [
        ("alpha", 4, 4), ("beta", 6, 9), ("delta", 12, 14)]


def test_a_wrapped_declaration_keeps_its_body(tmp_path):
    """`) {` at top-level indent closes the parameters, not the function, and a
    comment at that indent closes nothing."""
    page = tmp_path / "index.html"
    page.write_text("""<script>
    function wide(
      a, b
    ) {
      first(a);
    // out-dented note
      second(b);
    }
    after();
</script>
""", encoding="utf-8")
    hits, _ = codemap.collect(page)
    assert (hits[0]["line"], hits[0]["end"]) == (2, 8)


def test_no_symbol_in_the_real_file_is_cut_short():
    """Text at a lower indent inside a body (a template literal) would end the
    symbol early, and its callers would read as top-level code. So whatever
    follows a symbol must sit at top-level indent."""
    hits, lines = codemap.collect(SRC)
    cut = []
    for h in hits:
        after = next((l for l in lines[h["end"]:] if l.strip()), "")
        if after.strip() != "</script>" and len(after) - len(after.lstrip()) != 4:
            cut.append((h["name"], after.strip()[:60]))
    assert not cut, f"symbols that end too early: {cut[:5]}"


def test_used_by_names_every_caller_and_no_comment(monkeypatch, tmp_path):
    """Comments, markup and property access are not callers. Top-level code is,
    and so is the body of a one-line arrow."""
    hits, lines = use_fixture(monkeypatch, tmp_path)
    assert codemap.used_by("alpha", hits, lines) == {None: [10], "delta": [13]}
    assert codemap.used_by("beta", hits, lines) == {"alpha": [4], "delta": [13]}
    assert codemap.used_by("gamma", hits, lines) == {"beta": [8], None: [5, 10]}
    assert codemap.reference_graph(hits, lines)["alpha"] == {"beta"}


def test_lookup_prints_one_answer_and_writes_nothing(monkeypatch, tmp_path, capsys):
    use_fixture(monkeypatch, tmp_path)
    assert codemap.main(["alpha"]) == 0
    out = capsys.readouterr().out
    assert "alpha  lines 4–4  [one]" in out
    assert "uses 1: beta" in out
    assert "  delta  13" in out and "  top-level code  10" in out
    assert codemap.main(["--section", "TWO"]) == 0
    out = capsys.readouterr().out
    assert "`delta`" in out and "`alpha`" not in out
    assert not codemap.OUT.exists(), "a lookup must not write the map"


def test_lookup_fails_loudly_on_an_unknown_name(monkeypatch, tmp_path, capsys):
    """An empty answer would read as "nothing uses it"."""
    use_fixture(monkeypatch, tmp_path)
    assert codemap.main(["alpa"]) == 1
    assert "Close: alpha" in capsys.readouterr().out
    assert codemap.main(["--section", "nope"]) == 1
    assert "one" in capsys.readouterr().out
