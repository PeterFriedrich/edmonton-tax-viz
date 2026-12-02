"""tools/session_timeline.py reads a transcript into the times a handoff quotes.
A background run is timed to its completion notice, not to its instant return,
and an owner gap that a running check covers is not counted as lost."""
import datetime as dt
import importlib.util
import json
import pathlib

spec = importlib.util.spec_from_file_location(
    "session_timeline", pathlib.Path(__file__).parent.parent / "tools" / "session_timeline.py")
st = importlib.util.module_from_spec(spec)
spec.loader.exec_module(st)

T0 = dt.datetime(2026, 12, 1, 19, 0, tzinfo=dt.timezone.utc)


def at(s):
    return (T0 + dt.timedelta(seconds=s)).isoformat().replace("+00:00", "Z")


def user(s, content):
    return {"type": "user", "timestamp": at(s), "message": {"content": content}}


def tool(s, i, name, inp):
    return {"type": "assistant", "timestamp": at(s),
            "message": {"content": [{"type": "tool_use", "id": i, "name": name, "input": inp}]}}


def result(s, i):
    return user(s, [{"type": "tool_result", "tool_use_id": i, "content": "ok"}])


def say(s):
    return {"type": "assistant", "timestamp": at(s), "message": {"content": [{"type": "text", "text": "done"}]}}


def notice(s, i):
    return user(s, f"<task-notification>\n<tool-use-id>{i}</tool-use-id>\n<status>completed</status>\n</task-notification>")


def write(tmp_path, rows):
    p = tmp_path / "s.jsonl"
    p.write_text("\n".join(json.dumps(r) for r in rows))
    return p


def test_background_run_is_timed_to_its_notice_and_owner_gaps_are_split(tmp_path):
    rows = [
        user(0, "go"),
        tool(10, "a", "Bash", {"command": "node tools/profiling/verify.js --serve x height",
                               "run_in_background": True, "description": "verify"}),
        result(11, "a"),          # returns at once; the run is not over
        say(12),                  # turn ends while the run goes on
        notice(300, "a"),         # the run finishes 290 s after launch
        say(301),
        user(1000, "next"),       # owner gap 301 → 1000, nothing running
        tool(1001, "b", "Bash", {"command": ".venv/bin/python -m pytest -q"}),
        result(1061, "b"),
        say(1062),
    ]
    _, prompts, away, timed = st.parse(write(tmp_path, rows))
    kinds = {k: (e - s).total_seconds() for s, e, k, _ in timed}
    assert kinds == {"verify (browser)": 290, "pytest": 60}
    # Two owner turns: 12 → 300 is NOT one (a notice is not a prompt), 301 → 1000 is.
    assert [((a - T0).total_seconds(), (b - T0).total_seconds()) for a, b in away] == [(301, 1000)]
    spans = [(s, e) for s, e, _, _ in timed]
    a, b = away[0]
    assert st.overlap(a, b, spans) == 0


def test_owner_gap_during_a_background_run_counts_as_covered(tmp_path):
    rows = [
        user(0, "go"),
        tool(10, "a", "Bash", {"command": "node tools/profiling/verify-url-state.js x",
                               "run_in_background": True}),
        result(11, "a"),
        say(12),
        user(200, "is it done?"),   # owner speaks while the run is still going
        say(201),
        notice(400, "a"),
        say(401),
    ]
    report = st.report(write(tmp_path, rows), str(tmp_path), slow=60, idle=1)
    # The gap 12 → 200 (188 s) lies wholly inside the run 10 → 400.
    assert "3 min of it while a check still ran" in report
    assert "verify (browser)" in report and "7 min" in report


def test_prompts_with_no_reply_between_are_one_owner_turn(tmp_path):
    # Send, interrupt, re-send: three prompts after the same reply. Counting each
    # from that reply tripled the gap and printed negative working time (S275).
    rows = [
        user(0, "go"),
        say(60),
        user(1000, "1. yes"),
        user(1002, [{"type": "text", "text": "[Request interrupted by user]"}]),
        user(1040, "1. yes\n2. no"),
        say(1050),
    ]
    _, _, away, _ = st.parse(write(tmp_path, rows))
    assert [((a - T0).total_seconds(), (b - T0).total_seconds()) for a, b in away] == [(60, 1040)]
    report = st.report(write(tmp_path, rows), str(tmp_path), slow=60, idle=1)
    assert "Owner had the turn 16 min (1 gaps" in report
    assert "working 70 s" in report
