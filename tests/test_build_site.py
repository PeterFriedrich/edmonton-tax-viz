"""Guards for the two-build Pages emit (scripts/build_site.py).

The one that matters for CI: if web/index.html's ``DEFAULT_BUILD`` literal ever
drifts (renamed/removed), the emit must FAIL loudly rather than silently ship a
single-mode site — so refresh.yml's pytest gate catches it before deploy.
"""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, "scripts")
import build_site  # noqa: E402

REPO = Path(__file__).resolve().parents[1]


def test_source_has_exactly_one_default_build_literal():
    """The real web/index.html must carry the literal the deploy step rewrites."""
    html = (REPO / "web" / "index.html").read_text()
    assert len(build_site.BUILD_RE.findall(html)) == 1


def test_set_default_build_flips_the_literal():
    src = 'x\nconst DEFAULT_BUILD = "full";\ny'
    assert 'const DEFAULT_BUILD = "public";' in build_site.set_default_build(src, "public")
    assert 'const DEFAULT_BUILD = "full";' in build_site.set_default_build(src, "full")


def test_set_default_build_fails_on_drift():
    with pytest.raises(SystemExit):
        build_site.set_default_build("no literal here", "public")


def test_source_has_exactly_one_bustable_stylesheet_link():
    """The real web/index.html must carry the link the deploy step stamps."""
    html = (REPO / "web" / "index.html").read_text()
    assert len(build_site.STYLES_RE.findall(html)) == 1


def test_cache_bust_fails_on_drift():
    with pytest.raises(SystemExit):
        build_site.cache_bust('<link href="other.css" rel="stylesheet" />', "abc12345")


def test_build_emits_both_copies(tmp_path):
    src = tmp_path / "web"
    (src / "data").mkdir(parents=True)
    (src / "vendor").mkdir()
    (src / "data" / "x.json").write_text("{}")
    (src / "styles.css").write_text("#map { color: red }")
    (src / "index.html").write_text(
        '<head>\n<script src="vendor/a.js"></script>\n'
        '<link href="styles.css" rel="stylesheet" />\n</head>\n'
        '<body><script>const DEFAULT_BUILD = "full";'
        'const BUILD_STAMP = "dev";</script></body>'
    )
    out = tmp_path / "_site"
    build_site.build(src, out)

    root = (out / "index.html").read_text()
    full = (out / build_site.FULL_DIR / "index.html").read_text()
    # Root = public, shares the tree; the specialist dir = base-href to root,
    # and NOT a duplicated data/ dir. BOTH builds carry a beta badge, and the
    # labels must differ — a public badge naming the specialist build would
    # tell every reader they are somewhere they are not.
    assert 'const DEFAULT_BUILD = "public";' in root
    assert (out / "data" / "x.json").is_file()
    assert 'const DEFAULT_BUILD = "full";' in full
    assert '<base href="../" />' in full
    assert not (out / build_site.FULL_DIR / "data").exists()

    assert build_site.BADGE_LABELS["public"] in root
    assert build_site.BADGE_LABELS["full"] in full
    assert build_site.BADGE_LABELS["full"] not in root
    assert build_site.BADGE_LABELS["public"] not in full
    for label in build_site.BADGE_LABELS.values():
        assert "beta" in label.lower()
    assert "work in progress" in root.lower()
    assert "work in progress" in full.lower()
    # Phones show a short label (T-24); it must name the build just as distinctly.
    # On the rendered span: "Beta build" is also a substring of the long label.
    assert f'<span class="wip-short">{build_site.BADGE_SHORT["public"]}</span>' in root
    assert f'<span class="wip-short">{build_site.BADGE_SHORT["full"]}</span>' in full
    assert build_site.BADGE_SHORT["full"] not in root
    assert build_site.BADGE_SHORT["public"] not in full

    # Both copies carry the SAME token, and it is the source CSS's own hash —
    # the specialist copy reads the root's styles.css through its <base>, so a divergent
    # token there would point at a file that never gets that name.
    token = build_site.css_token(src / "styles.css")
    assert f'href="styles.css?v={token}"' in root
    assert f'href="styles.css?v={token}"' in full

    # Both copies carry the SAME stamp: same commit, same run. Computing it per
    # copy could date them apart across midnight, reading as two deploys of one
    # artifact. And the placeholder must be GONE — a build that ships "dev" is
    # indistinguishable from an unbuilt checkout in exactly the bug report this
    # stamp exists to answer.
    stamps = build_site.STAMP_RE.findall(root)
    assert len(stamps) == 1
    assert stamps == build_site.STAMP_RE.findall(full)
    assert 'const BUILD_STAMP = "dev";' not in root
    assert 'const BUILD_STAMP = "dev";' not in full


def test_deploy_workflow_triggers_on_this_script():
    """This file shapes the artifact but does not live under web/ — pin the path.

    deploy.yml is path-filtered on ``web/**``, and build_site.py was NOT in that
    list until 2026-08-28. A badge change merged green, deployed nothing, and
    left the live site serving the old shaping until an unrelated web/** push:
    silent, green and stale, with no red anywhere to notice. The trigger rule is
    "what changes the served artifact", not "what lives in web/".
    """
    import yaml
    workflow = yaml.safe_load((REPO / ".github/workflows/deploy.yml").read_text())
    # `on` is the YAML 1.1 boolean True, not the string, once parsed.
    paths = workflow[True]["push"]["paths"]
    assert "scripts/build_site.py" in paths


def test_css_token_tracks_content_not_the_deploy(tmp_path):
    """Same bytes ⇒ same token, so an unrelated deploy keeps the cached CSS."""
    a, b = tmp_path / "a.css", tmp_path / "b.css"
    a.write_text("#map { color: red }")
    b.write_text("#map { color: red }")
    assert build_site.css_token(a) == build_site.css_token(b)
    b.write_text("#map { color: blue }")
    assert build_site.css_token(a) != build_site.css_token(b)


def test_build_rejects_source_with_existing_base(tmp_path):
    src = tmp_path / "web"
    src.mkdir()
    # styles.css must exist or this raises for the wrong reason and passes vacuously.
    (src / "styles.css").write_text("#map { color: red }")
    (src / "index.html").write_text(
        '<head><base href="/"><link href="styles.css" rel="stylesheet" /></head>'
        '<body><script>const DEFAULT_BUILD = "full";'
        'const BUILD_STAMP = "dev";</script></body>'
    )
    with pytest.raises(SystemExit):
        build_site.build(src, tmp_path / "_site")


def test_build_ignores_head_markup_quoted_below_the_head(tmp_path):
    """A COMMENT is not a tag. This shape failed a green deploy on PR #117.

    The guards above are about the <head> the injection targets, but they used
    to substring-search the whole 290KB file — where ~4,200 of 4,250 lines are
    script. A `<base ` or `</body>` mentioned in a comment or a JS string down
    there is not markup, and must not fail the build.
    """
    src = tmp_path / "web"
    src.mkdir()
    (src / "styles.css").write_text("#map { color: red }")
    (src / "index.html").write_text(
        '<head><link href="styles.css" rel="stylesheet" /></head>\n'
        '<body><script>const DEFAULT_BUILD = "full";\n'
        'const BUILD_STAMP = "dev";\n'
        '// the specialist copy gets a <base href="../"> injected after <head>\n'
        'const tpl = "</body>";\n'
        "</script></body>"
    )
    out = tmp_path / "_site"
    build_site.build(src, out)

    full = (out / build_site.FULL_DIR / "index.html").read_text()
    head, _, body = full.partition("</head>")
    # Injected into the real head, exactly once, and the prose left alone.
    assert '<base href="../" />' in head
    assert full.count('<base href="../" />') == 1
    assert '<base href="../">' in body
    # The badge goes before the document's own </body>, not the quoted one.
    assert body.index("work in progress") > body.index('const tpl = "</body>"')


def test_source_has_exactly_one_build_stamp_literal():
    """The real web/index.html must carry the literal the deploy step rewrites."""
    html = (REPO / "web" / "index.html").read_text()
    assert len(build_site.STAMP_RE.findall(html)) == 1


def test_set_build_stamp_fails_on_drift():
    with pytest.raises(SystemExit):
        build_site.set_build_stamp("no literal here", "abc1234")


def test_set_build_stamp_refuses_a_quote():
    """The stamp is injected into a JS string literal, so a quote would escape it."""
    src = 'const BUILD_STAMP = "dev";'
    with pytest.raises(SystemExit):
        build_site.set_build_stamp(src, 'a"; alert(1); //')


def test_build_stamp_prefers_the_ci_env_over_git(monkeypatch):
    """GITHUB_SHA is authoritative in CI; git may describe a different commit."""
    monkeypatch.setenv("GITHUB_SHA", "0123456789abcdef")
    assert build_site.build_stamp().startswith("0123456 ")


def test_build_stamp_falls_back_to_dev_without_env_or_git(monkeypatch):
    """Fail OPEN on the deploy path: no git is not a reason to refuse to publish."""
    monkeypatch.delenv("GITHUB_SHA", raising=False)

    def boom(*a, **k):
        raise OSError("no git")

    monkeypatch.setattr(build_site.subprocess, "run", boom)
    assert build_site.build_stamp() == "dev"


# --- FULL_DIR: the public URL segment -----------------------------------------


def test_full_dir_is_pinned_to_its_literal():
    """⚠️ A LITERAL PIN, not `== build_site.FULL_DIR`.

    Every other assertion in this file reads the constant, so all of them move
    silently with a rename — the `SQ_M_PER_ACRE` trap from the 2026-09-07
    vacuous-guard audit, where 784 tests stayed green while a published figure
    doubled. This is the one place the string is written out, so changing the
    public URL has to red a test that names it.

    The segment is reader-facing and was chosen by Peter (2026-09-21); it is NOT
    the build keyword "full", which stays internal.
    """
    assert build_site.FULL_DIR == "dev-build-full"


def test_full_dir_is_exactly_one_level_deep():
    """The injected `<base href="../">` resolves assets by going up ONE level.

    A nested segment would leave every data/ and vendor/ URL pointing at a
    directory that does not exist, and nothing else here would notice: the
    build succeeds, the page loads, and only the fetches 404.
    """
    assert "/" not in build_site.FULL_DIR
    assert build_site.FULL_DIR not in ("", ".", "..")


def test_full_dir_is_url_safe():
    """It becomes a path segment in a published URL."""
    assert build_site.FULL_DIR == build_site.FULL_DIR.strip()
    assert re.fullmatch(r"[a-z0-9][a-z0-9._-]*", build_site.FULL_DIR)


def test_the_specialist_build_is_not_emitted_at_the_old_path(tmp_path):
    """The 2026-09-21 rename is a CLEAN BREAK — /full/ must 404, not redirect.

    Peter's call. A redirect stub would advertise the new segment to anyone who
    tried the old one, which defeats the point of moving it.
    """
    src = tmp_path / "web"
    src.mkdir()
    (src / "styles.css").write_text("#map { color: red }")
    (src / "index.html").write_text(
        '<head><link href="styles.css" rel="stylesheet" /></head>'
        '<body><script>const DEFAULT_BUILD = "full";'
        'const BUILD_STAMP = "dev";</script></body>'
    )
    out = tmp_path / "_site"
    build_site.build(src, out)
    assert (out / build_site.FULL_DIR / "index.html").is_file()
    assert not (out / "full").exists()
