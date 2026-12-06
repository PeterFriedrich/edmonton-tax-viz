"""The light chrome tokens (docs/UI.md → Light mode, phase 4).

styles.css declares the light values twice — under the OS media query and under
[data-theme="light"] — because CSS cannot share one block between the two. The
failure modes are silent: the copies drift, a new :root token gets no light
value (so a dark colour shows in light), or a light ink is too faint to read.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "web" / "styles.css").read_text(encoding="utf-8")
HTML = (ROOT / "web" / "index.html").read_text(encoding="utf-8")


def _decls(body):
    body = re.sub(r"/\*.*?\*/", "", body, flags=re.S)   # comments name tokens too
    return dict(re.findall(r"(--[\w-]+):\s*([^;]+);", body))


def _rule(selector):
    i = CSS.index(selector + " {")
    return CSS[i:CSS.index("}", i)]


ROOT_TOKENS = _decls(_rule("\n:root"))
MEDIA = _decls(_rule('@media (prefers-color-scheme: light) {\n  :root:not([data-theme="dark"])'))
LIGHT = _decls(_rule(':root[data-theme="light"]'))


def _rgba(v):
    if v.startswith("#"):
        return tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) + (1.0,)
    r, g, b, a = (float(x) for x in re.match(r"rgba\(([^)]*)\)", v).group(1).split(","))
    return (r, g, b, a)


def _over(fg, bg):
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3)) + (1.0,)


def _lum(c):
    ch = [v / 255 for v in c[:3]]
    ch = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in ch]
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]


def _contrast(a, b):
    hi, lo = sorted((_lum(a), _lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def test_both_light_blocks_are_identical():
    assert MEDIA == LIGHT


def test_every_root_token_has_a_light_value():
    assert set(LIGHT) == set(ROOT_TOKENS)


def test_every_referenced_token_is_defined():
    used = set(re.findall(r"var\((--[\w-]+)\)", CSS + HTML))
    assert used - set(ROOT_TOKENS) == set()


def test_light_inks_are_legible():
    bg = _rgba(LIGHT["--bg"])
    surfaces = {
        "map": bg,
        "pod": _over(_rgba(LIGHT["--pod-bg"]), bg),
        "read": _over(_rgba(LIGHT["--read-bg"]), bg),
        "sheet": _over(_rgba(LIGHT["--sheet-bg"]), bg),
    }
    # Text: WCAG 1.4.3. --ink-off / --ink-disabled are dim on purpose.
    text = ["--ink", "--ink-2", "--ink-3", "--ink-2-bright", "--ink-toast", "--ink-tip",
            "--ink-revcut", "--ink-faint", "--ink-caret-mobile", "--accent-ink"]
    # Marks: WCAG 1.4.11 graphical objects.
    marks = ["--mark", "--mark-2", "--spinner"]
    low = []
    for name, s in surfaces.items():
        for t in text:
            if _contrast(_rgba(LIGHT[t]), s) < 4.5:
                low.append((t, name))
        for t in marks:
            if _contrast(_rgba(LIGHT[t]), s) < 3.0:
                low.append((t, name))
    banner = _over(_rgba(LIGHT["--banner-bg"]), bg)
    if _contrast(_rgba(LIGHT["--banner-ink"]), banner) < 4.5:
        low.append(("--banner-ink", "banner"))
    if _contrast(_rgba(LIGHT["--ink-on-accent"]), _rgba(LIGHT["--accent"])) < 4.5:
        low.append(("--ink-on-accent", "accent"))
    assert low == []


def test_light_ink_keeps_the_dark_order():
    # The ink steps are a hierarchy; a light value must not swap two of them.
    bg = _rgba(LIGHT["--bg"])
    dark_bg = _rgba(ROOT_TOKENS["--bg"])
    steps = ["--ink-tip", "--ink", "--ink-toast", "--ink-2-bright", "--ink-2", "--ink-off"]
    dark = [_contrast(_rgba(ROOT_TOKENS[t]), dark_bg) for t in steps]
    light = [_contrast(_rgba(LIGHT[t]), bg) for t in steps]
    assert dark == sorted(dark, reverse=True)
    assert light == sorted(light, reverse=True)


def test_dark_reader_is_locked_out():
    """Dark Reader darkens the light theme's chrome and inverts its text over a
    map it cannot touch (Peter, 2026-10-09). Its documented opt-out is this tag
    in <head> (darkreader/darkreader CONTRIBUTING.md)."""
    head = HTML[:HTML.index("</head>")]
    assert re.search(r'<meta name="darkreader-lock"\s*/?>', head)


def _themed_calls():
    """The argument text of every themed(...) call in index.html."""
    out = []
    for m in re.finditer(r"\bthemed\((?!\))", HTML):   # not the error text's "themed():"
        if HTML[m.start() - 6:m.start()] == "const ":
            continue   # the definition
        depth, i = 1, m.end()
        while depth:
            depth += {"(": 1, ")": -1}.get(HTML[i], 0)
            i += 1
        out.append(HTML[m.end():i - 1])
    return out


def test_every_themed_colour_has_a_light_value():
    # A themed(dark) with no light value draws `undefined` in light mode. When
    # deck tolerates it nothing crashes, and a HOVER_COLOR mutant passed every
    # CI gate (FINDINGS_light_mode.md F4). Each call must carry two numeric
    # arrays of the same length.
    calls = _themed_calls()
    assert len(calls) >= 40, f"found only {len(calls)} themed() calls; has the helper been renamed?"
    arr = r"\[\s*\d+(?:\s*,\s*\d+){2,3}\s*\]"
    bad = [c for c in calls if not re.fullmatch(rf"\s*({arr})\s*,\s*({arr})\s*", c)
           or len(re.findall(r"\d+", c.split("]")[0])) != len(re.findall(r"\d+", c.split("]")[1]))]
    assert not bad, f"themed() calls without two same-length colour arrays: {bad}"


def test_bottom_right_pods_and_desktop_legend_are_backed():
    """T-129 (Peter, 2026-12-05): rings and cells read through the bottom-right
    pods at 0.7 and the bare legend vanished over cells on desktop."""
    for name, block in (("dark", ROOT_TOKENS), ("light", LIGHT)):
        assert _rgba(block["--pod-bg-dense"])[3] >= 0.9, name
    rule = re.search(r"\n#share, #about, #a11y \{([^}]*)\}", CSS)
    assert rule and "var(--pod-bg-dense)" in rule.group(1)
    desk = re.search(r"@media \(min-width: 641px\) \{\s*#legend \{([^}]*)\}", CSS)
    assert desk and "background: var(--pod-bg)" in desk.group(1)
    # The swatch outline skips the ring and line keys, which it would repaint.
    outline = re.search(r"\n  (#legend \.sw[^{]*)\{ box-shadow", CSS)
    assert outline and ":not(.ring)" in outline.group(1) and ":not(.line)" in outline.group(1)
    assert 'class="sw ring" style="background:none' in HTML
    assert 'class="sw line" style="background:rgb(${tc(TRANSIT_LINE_COLOR)' in HTML
    # Phones stay bare: outside the desktop block, no rule whose subject is the
    # legend itself may paint a background, at any nesting or selector spelling.
    start = desk.start()
    depth, end = 0, CSS.index("{", start)
    for i in range(end, len(CSS)):
        depth += {"{": 1, "}": -1}.get(CSS[i], 0)
        if depth == 0:
            end = i + 1
            break
    rest = re.sub(r"/\*.*?\*/", "", CSS[:start] + CSS[end:], flags=re.S)
    for sels, body in re.findall(r"([^{}]+)\{([^{}]*)\}", rest):
        subjects = [re.split(r"[\s>+~]+", sel.strip())[-1] for sel in sels.split(",")]
        if any(re.search(r"#legend(?![\w-])", subj) for subj in subjects):
            assert "background" not in body, sels.strip()
