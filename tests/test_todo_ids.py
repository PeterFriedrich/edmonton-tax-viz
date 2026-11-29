"""Stable item IDs in TODO.md (tools/todo_ids.py).

The first test is the guard: it runs the check on this repo's own TODO.md, so
a project fails CI once it has adopted IDs and an open item lacks one or reuses
one. The rest pin the parts that could pass vacuously: the off-until-adopted
switch, reuse of a closed ID, the Owner runs exemption, and that an ID survives
`todo_archive.py`'s Done stub.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import todo_archive  # noqa: E402
import todo_ids as ti  # noqa: E402


def _repo(tmp_path, work, done="", archive=None):
    (tmp_path / "TODO.md").write_text(
        f"# TODO\n\n## Open work\n\n{work}\n## Done\n\n{done}\n", encoding="utf-8")
    if archive is not None:
        (tmp_path / "docs").mkdir()
        (tmp_path / "docs" / "TODO_archive.md").write_text(archive, encoding="utf-8")
    return tmp_path


def test_this_repo_todo_ids_hold():
    assert ti.check(ROOT) == []


def test_off_until_the_first_id(tmp_path):
    r = _repo(tmp_path, "- [ ] **Fix the loader.** body\n")
    assert ti.check(r) == []


def test_an_item_without_an_id_fails_once_adopted(tmp_path):
    r = _repo(tmp_path, "- [ ] **T-1. One.**\n- [ ] **Two.** no id\n")
    (p,) = ti.check(r)
    assert "TODO.md:6: item has no ID" in p


def test_a_duplicate_open_id_fails(tmp_path):
    r = _repo(tmp_path, "- [ ] **T-1. One.**\n- [ ] **T-1. Two.**\n")
    (p,) = ti.check(r)
    assert "T-1 is already used at line 5" in p


def test_reusing_an_archived_id_fails(tmp_path):
    r = _repo(tmp_path, "- [ ] **T-3. New.**\n",
              archive="# TODO — archive\n\n---\n\n- [x] **T-3. Old.** body\n")
    (p,) = ti.check(r)
    assert "T-3 is reused" in p


def test_reusing_a_done_id_fails(tmp_path):
    r = _repo(tmp_path, "- [ ] **T-2. New.**\n",
              done="- [x] **T-2. Old.** — DONE 2026-11-01 · `docs/TODO_archive.md`\n")
    (p,) = ti.check(r)
    assert "T-2 is reused" in p


def test_owner_runs_lines_need_no_id(tmp_path):
    r = _repo(tmp_path, "- [ ] **T-1. One.**\n\n### Waiting on the owner\n\n"
                        "- [ ] **Owner runs:** `press Sync` — why · confirm: x\n")
    assert ti.check(r) == []


def test_a_todo_without_the_headings_still_checks(tmp_path):
    (tmp_path / "TODO.md").write_text("# TODO\n\n- [ ] **T-1. One.**\n- [ ] **Two.**\n",
                                      encoding="utf-8")
    (p,) = ti.check(tmp_path)
    assert "TODO.md:4: item has no ID" in p


def test_next_counts_done_and_archive(tmp_path):
    r = _repo(tmp_path, "- [ ] **T-2. Open.**\n",
              done="- [x] **T-7. Done.** — DONE 2026-11-01\n",
              archive="---\n\n- [x] **T-9. Archived.** body\n")
    assert ti.next_id(r) == 10


def test_assign_numbers_in_order_and_keeps_letters_as_aliases(tmp_path, capsys):
    r = _repo(tmp_path,
              "- [ ] **AF. Lettered.** body\n  - [ ] child stays\n"
              "- [ ] **Plain bold** text\n- [ ] no bold at all\n"
              "- [ ] **Owner runs:** `x` — why · confirm: y\n",
              done="- [x] **T-4. Done.** — DONE 2026-11-01\n")
    assert ti.assign(r) == 3
    assert "TODO.md:5: T-5 keeps 'AF' as an alias" in capsys.readouterr().out
    text = (r / "TODO.md").read_text(encoding="utf-8")
    assert "- [ ] **T-5 (AF). Lettered.** body\n  - [ ] child stays\n" in text
    assert "- [ ] **T-6. Plain bold** text\n" in text
    assert "- [ ] **T-7.** no bold at all\n" in text
    assert "- [ ] **Owner runs:** `x`" in text
    assert ti.check(r) == []
    assert ti.assign(r) == 0


def test_the_id_survives_the_done_stub():
    block = ["- [x] **T-12 (J). A `/code-review` gate.** (opened 2026-10-19) DONE 2026-11-30."]
    assert todo_archive.title_of(block).startswith("T-12 (J). A `/code-review` gate.")
