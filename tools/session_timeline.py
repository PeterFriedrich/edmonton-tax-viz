"""Where a Claude Code session's wall time went: waiting on the owner, slow
tool calls by kind, commits, and CI runs in the same window.

Reads the session transcript (JSONL), `git log` and, if `gh` works, `gh run
list`. Prints Markdown, for a handoff's "Time" section.

    .venv/bin/python tools/session_timeline.py              # newest session here
    .venv/bin/python tools/session_timeline.py --transcript <file.jsonl>

A background command is timed from its launch to its completion notice, not to
the instant it returned. Times are UTC.
"""
import argparse
import datetime as dt
import json
import pathlib
import re
import subprocess
from collections import defaultdict

# First match wins; order matters (a verify run that builds first is "verify").
KINDS = [
    ("CI wait", re.compile(r"gh (pr|run) (checks|watch)\b.*--watch|gh run watch")),
    ("verify (browser)", re.compile(r"verify[-.\w]*\.js|verify-url-state")),
    ("render-compare", re.compile(r"render-compare|render\.js")),
    ("probe (browser)", re.compile(r"\bnode\b.*scratchpad")),
    ("pytest", re.compile(r"pytest")),
    ("site build", re.compile(r"build_site\.py")),
]


def ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def kind_of(name, inp):
    if name == "Skill":
        return f"skill: {inp.get('skill', '?')}"
    if name in ("Agent", "Task"):
        return "subagent"
    if name != "Bash":
        return "other tools"
    text = inp.get("command", "")
    for label, rx in KINDS:
        if rx.search(text):
            return label
    return "other shell"


def is_prompt(entry):
    """A message the owner typed (not a tool result, notice or skill body)."""
    c = entry.get("message", {}).get("content")
    if isinstance(c, str):
        return not c.lstrip().startswith("<")
    if isinstance(c, list):
        texts = [b.get("text", "") for b in c if b.get("type") == "text"]
        has_result = any(b.get("type") == "tool_result" for b in c)
        return bool(texts) and not has_result and not any(
            t.lstrip().startswith(("<", "Base directory for this skill")) for t in texts)
    return False


def notice_ids(entry):
    c = entry.get("message", {}).get("content")
    blob = c if isinstance(c, str) else " ".join(
        b.get("text", "") for b in (c or []) if isinstance(b, dict))
    if "<task-notification>" not in blob:
        return []
    return re.findall(r"<tool-use-id>([^<]+)</tool-use-id>", blob)


def parse(path):
    entries = []
    for line in pathlib.Path(path).read_text().splitlines():
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("timestamp") and d.get("type") in ("user", "assistant"):
            entries.append(d)
    entries.sort(key=lambda d: d["timestamp"])
    calls, results, notices, prompts = {}, {}, {}, []
    last_assistant = None
    away = []  # (from, to): the owner had the turn
    for d in entries:
        t = ts(d["timestamp"])
        c = d.get("message", {}).get("content")
        if d["type"] == "assistant":
            last_assistant = t
            for b in c if isinstance(c, list) else []:
                if b.get("type") == "tool_use":
                    calls[b["id"]] = (t, b["name"], b.get("input") or {})
            continue
        for i in notice_ids(d):
            notices[i] = t
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_result":
                results.setdefault(b["tool_use_id"], t)
        if is_prompt(d):
            prompts.append(t)
            # Prompts with no reply between them (send, interrupt, re-send) all
            # start at the same reply: one turn, so extend it, not count it twice.
            if away and away[-1][0] == last_assistant:
                away[-1] = (last_assistant, t)
            elif last_assistant and t > last_assistant:
                away.append((last_assistant, t))
    timed = []
    for i, (start, name, inp) in calls.items():
        end = notices.get(i) if (inp.get("run_in_background") or i in notices) else None
        end = end or results.get(i)
        if end and end >= start:
            desc = inp.get("description") or inp.get("skill") or inp.get("command", "")[:60]
            timed.append((start, end, kind_of(name, inp), desc))
    return entries, prompts, away, timed


def overlap(a, b, spans):
    """Seconds of [a, b] covered by the union of spans."""
    cut = sorted((max(a, s), min(b, e)) for s, e in spans if s < b and e > a)
    total, cur = 0.0, None
    for s, e in cut:
        if cur and s <= cur[1]:
            cur = (cur[0], max(cur[1], e))
            continue
        if cur:
            total += (cur[1] - cur[0]).total_seconds()
        cur = (s, e)
    if cur:
        total += (cur[1] - cur[0]).total_seconds()
    return total


def clock(t):
    return t.astimezone(dt.timezone.utc).strftime("%H:%M")


def mins(seconds):
    return f"{seconds / 60:.0f} min" if seconds >= 90 else f"{seconds:.0f} s"


def git_commits(repo, start, end):
    out = subprocess.run(
        ["git", "-C", repo, "log", "--all", "--no-merges",
         f"--since={start.isoformat()}", f"--until={end.isoformat()}",
         "--format=%cI %h %s"], capture_output=True, text=True).stdout
    return [(ts(l.split(" ", 1)[0]), l.split(" ", 2)[1], l.split(" ", 2)[2])
            for l in out.splitlines() if l.strip()]


def ci_runs(repo, start, end):
    try:
        out = subprocess.run(
            ["gh", "run", "list", "--limit", "100", "--json",
             "workflowName,headBranch,conclusion,createdAt,updatedAt,startedAt"],
            cwd=repo, capture_output=True, text=True, timeout=60)
        runs = json.loads(out.stdout or "[]")
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError):
        return None
    keep = []
    for r in runs:
        a = ts(r.get("startedAt") or r["createdAt"])
        if start <= a <= end:
            keep.append((a, ts(r["updatedAt"]), r["workflowName"], r["headBranch"],
                         r.get("conclusion") or "running"))
    return sorted(keep)


def report(path, repo, slow, idle):
    entries, prompts, away, timed = parse(path)
    if not entries:
        return f"No timestamped entries in {path}."
    start, end = ts(entries[0]["timestamp"]), ts(entries[-1]["timestamp"])
    span = (end - start).total_seconds()
    waits = [(a, b) for a, b in away if (b - a).total_seconds() >= idle * 60]
    waited = sum((b - a).total_seconds() for a, b in waits)
    # A check still running while the owner had the turn was not time lost to
    # waiting on them: count that overlap separately.
    covered = sum(overlap(a, b, [(s, e) for s, e, _, _ in timed]) for a, b in waits)
    by_kind = defaultdict(float)
    for s, e, k, _ in timed:
        by_kind[k] += (e - s).total_seconds()
    lines = [
        f"**Session {clock(start)}–{clock(end)} UTC: {mins(span)}.** "
        f"Owner had the turn {mins(waited)} ({len(waits)} gaps ≥ {idle} min, "
        f"{mins(covered)} of it while a check still ran); "
        f"working {mins(span - waited + covered)}.", "",
        "| Kind | Total | Calls |", "|---|---:|---:|",
    ]
    counts = defaultdict(int)
    for _, _, k, _ in timed:
        counts[k] += 1
    for k, v in sorted(by_kind.items(), key=lambda kv: -kv[1]):
        if v >= 30:
            lines.append(f"| {k} | {mins(v)} | {counts[k]} |")
    lines += ["", "Totals overlap when a background run spans other calls.", "",
              f"**Calls over {slow} s:**", ""]
    for s, e, k, desc in sorted(timed):
        d = (e - s).total_seconds()
        if d >= slow:
            lines.append(f"- {clock(s)} {mins(d)}, {k}: {desc}")
    if waits:
        lines += ["", "**Owner had the turn:** " + ", ".join(
            f"{clock(a)}–{clock(b)} ({mins((b - a).total_seconds())})" for a, b in waits)]
    commits = git_commits(repo, start, end)
    if commits:
        lines += ["", "**Commits:**", ""] + [f"- {clock(t)} `{h}` {s}" for t, h, s in sorted(commits)]
    runs = ci_runs(repo, start, end)
    if runs is None:
        lines += ["", "CI runs: `gh` unavailable, not listed."]
    elif runs:
        lines += ["", "**CI runs:**", ""] + [
            f"- {clock(a)} {mins((b - a).total_seconds())}, {w} on `{br}`: {c}"
            for a, b, w, br, c in runs]
    return "\n".join(lines)


def newest_transcript(repo):
    key = re.sub(r"[^A-Za-z0-9]", "-", str(pathlib.Path(repo).resolve()))
    folder = pathlib.Path.home() / ".claude" / "projects" / key
    files = sorted(folder.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    if not files:
        raise SystemExit(f"no transcripts in {folder}")
    return files[-1]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--transcript", help="session JSONL (default: newest for --repo)")
    ap.add_argument("--repo", default=".", help="git checkout to read commits and CI from")
    ap.add_argument("--slow", type=int, default=60, help="list calls at least this many seconds")
    ap.add_argument("--idle", type=int, default=5, help="owner gaps of at least this many minutes")
    a = ap.parse_args()
    print(report(a.transcript or newest_transcript(a.repo), a.repo, a.slow, a.idle))


if __name__ == "__main__":
    main()
