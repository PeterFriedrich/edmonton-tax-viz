"""The verified notebooks block the weekly publish; prove they can.

`refresh.yml` runs `tools/run_verified_notebooks.py` before the data commit, and
the only thing that stops a wrong number there is a failed check turning into a
non-zero exit. Until 2026-12-22 the runner could return 0 on a failure, and a
notebook could ignore its own failed checks, with the whole suite green.
"""
import ast
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import run_verified_notebooks as runner  # noqa: E402

NOTEBOOKS = sorted(runner.SOURCE_DIR.glob("*.py"))


def _check_and_verdict(path):
    """The notebook's own CHECKS, check() and last cell, without the pipeline run."""
    src = path.read_text()
    last_cell = src[:src.rindex("\n# %%")].count("\n") + 1
    body = [n for n in ast.parse(src).body
            if n.lineno > last_cell
            or (isinstance(n, ast.AnnAssign) and n.target.id == "CHECKS")
            or (isinstance(n, ast.FunctionDef) and n.name == "check")]
    setup = [n for n in body if n.lineno <= last_cell]
    assert len(setup) == 2, f"{path.name}: expected CHECKS and check(), found {len(setup)} definitions"
    return tuple(compile(ast.Module(part, []), str(path), "exec")
                 for part in (setup, body[len(setup):]))


def test_there_are_notebooks_to_check():
    assert NOTEBOOKS


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.stem)
def test_a_failed_check_makes_the_notebook_raise(path):
    setup, verdict = _check_and_verdict(path)
    ns = {}
    exec(setup, ns)
    ns["check"](True, "holds")
    exec(verdict, ns)  # control: nothing failed, so nothing raises
    ns["check"](False, "planted failure")
    ns["check"](True, "a later pass must not hide it")
    with pytest.raises(AssertionError, match="planted failure"):
        exec(verdict, ns)


@pytest.mark.parametrize("holds", [True, False])
def test_the_runner_fails_when_a_notebook_raises(tmp_path, monkeypatch, capsys, holds):
    """Real jupytext and nbconvert: the exit code has to survive both."""
    src, out = tmp_path / "src", tmp_path / "out"
    src.mkdir()
    (src / "01_fake.py").write_text(f"# %%\nif not {holds}:\n    raise AssertionError('planted failure')\n")
    monkeypatch.setattr(runner, "SOURCE_DIR", src)

    assert runner.main(["--out-dir", str(out), "--only", "01_fake"]) == (0 if holds else 1)
    assert (out / "01_fake.html").exists() == holds
    assert ("planted failure" in capsys.readouterr().out) == (not holds)
