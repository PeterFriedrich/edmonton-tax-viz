"""Guards on CI wiring itself — membership IS the wiring, so pin the membership.

Audit 2026-08-28 F3 (`docs/FINDINGS_proxy_guards.md`): `pytest` used to exist in
exactly one place, a weekly cron, with no `pull_request` workflow and no branch
protection — so nothing measured the merged state and a green suite in a PR body
was a claim about the author's laptop. These tests fail if that state returns.
"""
import importlib
import re
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[1]
WORKFLOWS = REPO / ".github" / "workflows"


def _load(name):
    return yaml.safe_load((WORKFLOWS / name).read_text())


def _triggers(workflow):
    """`on:` parses as the YAML 1.1 boolean True, not the string."""
    return workflow.get(True) or workflow.get("on") or {}


def _run_steps(workflow):
    return [s.get("run", "") for job in workflow["jobs"].values() for s in job["steps"]]


def test_the_merge_gate_runs_the_suite_on_pull_requests_and_master():
    """A gate that only runs on one of the two lets the other in unmeasured."""
    wf = _load("tests.yml")
    triggers = _triggers(wf)
    assert "pull_request" in triggers
    assert "master" in triggers["push"]["branches"]
    assert any("pytest" in r for r in _run_steps(wf))


def test_the_merge_gate_needs_no_secrets_or_network():
    """It must not be able to go red for reasons unrelated to the change.

    A merge gate that flakes on an upstream outage is one people learn to
    ignore, which is worse than no gate. Both commands read committed files
    only, so nothing here may reference a secret.
    """
    raw = (WORKFLOWS / "tests.yml").read_text()
    assert "secrets." not in raw


def test_the_weekly_refresh_still_runs_the_suite_itself():
    """The merge gate does NOT replace it — they gate different things.

    tests.yml gates the CHANGE. refresh.yml's own step gates the weekly DATA
    PUBLISH, running before download + regeneration so a broken suite holds the
    data path rather than corrupting it. Deleting either re-opens a hole, and
    the tempting cleanup after adding tests.yml is to drop the "duplicate".
    """
    assert any("pytest" in r for r in _run_steps(_load("refresh.yml")))


# --- every guard step, not just pytest ---------------------------------------
# docs/FINDINGS_vacuous_guards_r2.md R2. The tests above pin pytest's membership
# in two workflows — 2 of the ~14 guard steps across the three. Deleting the
# cost-copy step from the merge gate left all 800 tests green, and "membership
# IS the wiring" applies to every one of them.

def _runs(name):
    return "\n".join(_run_steps(_load(name)))


HOLD = "steps.yearcheck.outputs.result != 'hold' && steps.rollyear.outputs.result != 'hold'"
EXIT_MAPPED = ("check_year_alignment.py", "check_roll_year_against_fir.py")


def _assert_gates(workflow, job, commands, before=None):
    """Each command is a whole line of a step whose failure fails the job.

    Whole line, not substring: `cmd || true`, `cmd | tee log` and `# cmd` all
    contain the command and none of them gates anything. `before` names the step
    the gate has to precede to stop what that step publishes.
    """
    j = _load(workflow)["jobs"][job]
    assert not j.get("continue-on-error"), f"{workflow} {job} can't fail"
    steps = j["steps"]
    end = len(steps) if before is None else next(
        i for i, s in enumerate(steps) if before in s.get("name", ""))
    for cmd in commands:
        step = next((s for s in steps[:end]
                     if cmd in [ln.strip() for ln in s.get("run", "").splitlines()]), None)
        assert step, f"{workflow}: no step before {before or 'the end'} runs exactly `{cmd}`"
        assert not step.get("continue-on-error"), f"{workflow}: `{cmd}` can fail without failing the run"
        assert step.get("if") in (None, HOLD), f"{workflow}: `{cmd}` is skipped when {step['if']!r} is false"
        if any(g in cmd for g in EXIT_MAPPED):
            # These two map exit codes themselves; anything unmapped must still fail.
            assert "*) exit $code ;;" in step["run"], f"{workflow}: `{cmd}` drops an unmapped exit code"
        else:
            assert "set +e" not in step["run"], f"{workflow}: `{cmd}` runs with failures ignored"


def test_the_merge_gate_runs_both_offline_guards():
    """A rate change is a code edit: refresh.yml would only catch it days later,
    on a site already serving the stale caption."""
    _assert_gates("tests.yml", "test", [
        "python -m pytest tests/ -q",
        "python scripts/check_doc_citations.py",
        "python scripts/check_colour_clamps.py --legend-only",
        "python scripts/check_decisions_log.py",
        "python scripts/check_cost_copy.py",
    ])


def test_the_weekly_refresh_runs_every_data_guard():
    """Each of these gates a different failure the refresh can publish silently;
    the list is the one refresh.yml's own step names describe. The warn-only
    ones are here too: they exit 0 on a finding, but unwired they file nothing."""
    _assert_gates("refresh.yml", "build", [
        "python -m pytest tests/ -q",
        "python scripts/download_data.py --report deprecation.md",     # a truncated download
        "python scripts/check_unmatched_names.py",                     # a broken join drops dollars
        "python scripts/check_permit_names.py --report permit-names.md",
        "python scripts/check_source_codes.py --report source-codes.md",
        "python scripts/check_future_lrt.py --report future-lrt.md",
        "python scripts/check_year_alignment.py",                      # roll/rate vintage
        "python scripts/check_roll_year_against_fir.py",
        "python main.py --skip-png",
        "python scripts/check_value_anchors.py",                       # cardinality regime
        "python scripts/check_suite_share.py",                         # the Infill blurb's figure
        "python scripts/check_served_columns.py",                      # a dropped column
        "python scripts/check_colour_clamps.py --report clamp-drift.md",
        "python scripts/check_revenue_deltas.py --report revenue-delta.md",  # one hood moving hard
        "python scripts/check_temporal_years.py --write-archive",      # a year failing its control
        "python tools/run_verified_notebooks.py --out-dir web/verified",
    ], before="Commit regenerated data")


@pytest.mark.parametrize("workflow,py", [("refresh.yml", "python"), ("deploy.yml", "python3")])
def test_the_publish_runs_every_render_gate(workflow, py):
    sys.path.insert(0, "scripts")
    import build_site

    root = "http://localhost:8931/index.html"
    commands = [f"{py} scripts/build_site.py --src web --out _site",
                f"node tools/profiling/verify-smoke.js {root}",
                f"node tools/profiling/verify-smoke.js http://localhost:8931/{build_site.FULL_DIR}/index.html"]
    if workflow == "deploy.yml":  # the blurb rules fail on a code change, not a data one
        commands.append(f"node tools/profiling/verify-blurbs.js {root}")
    _assert_gates(workflow, "build", commands, before="Upload Pages artifact")


def test_the_monthly_digest_runs_the_report_that_carries_the_checks():
    """`vintage_report.CHECKS` is how check_temporal_archive_year.py is wired —
    its filename appears in no workflow, which is what made an audit call it
    unwired 11 days after it shipped (FINDINGS_vacuous_guards V3, withdrawn)."""
    assert "scripts/vintage_report.py" in _runs("vintage-digest.yml")


@pytest.mark.parametrize("workflow", ["refresh.yml", "deploy.yml"])
def test_the_smoke_gate_sits_between_the_build_and_the_upload(workflow):
    """Position is the point: a red gate here leaves the live site serving the
    PREVIOUS good data instead of publishing a broken render. A smoke step that
    ran after the upload would be a report, not a gate.

    ⚠️ BOTH PUBLISHING WORKFLOWS. refresh.yml gates the DATA path; deploy.yml
    gates the CODE path — the one that changes the rendering — and had this same
    seam standing empty until 2026-09-08 (audit run 2, V3 sharpened).
    """
    steps = [s for job in _load(workflow)["jobs"].values() for s in job["steps"]]
    smoke = next(i for i, s in enumerate(steps) if "verify-smoke.js" in s.get("run", ""))
    upload = next(
        i for i, s in enumerate(steps)
        if "upload-pages-artifact" in s.get("uses", "")
    )
    assert smoke < upload, "the smoke gate must run before the artifact is uploaded"
    assert upload - smoke == 1, "a step was inserted between the gate and the upload"


@pytest.mark.parametrize("workflow", ["refresh.yml", "deploy.yml"])
def test_the_smoke_gate_covers_both_builds(workflow):
    """Both builds share one GeoJSON but not one UI, so a check run against only
    the dev server passes on full-only states the public root does not have."""
    run = next(r for r in _run_steps(_load(workflow)) if "verify-smoke.js" in r)
    calls = [l.split() for l in run.splitlines() if l.strip().startswith("node ")
             and "verify-smoke.js" in l]
    dark = [c[-1] for c in calls if c[-1] != "light"]
    light = [c[-2] for c in calls if c[-1] == "light"]
    assert len(dark) == 2
    # Light on both builds in the code deploy only: automation loads dark unless
    # a theme is stored, and a data refresh does not touch theme code
    # (DECISIONS 2026-10-09, light mode phase 7).
    assert sorted(light) == (sorted(dark) if workflow == "deploy.yml" else [])
    # ⚠️ Reads build_site.FULL_DIR so a rename cannot leave the workflow
    # smoke-testing a path the build no longer emits — the gate would exit 0 on
    # a 404 page and publish unchecked. `test_build_site.py` pins the literal;
    # this one only asserts the two stay in step.
    sys.path.insert(0, "scripts")
    import build_site

    assert f"/{build_site.FULL_DIR}/index.html" in run
    assert "/full/index.html" not in run


# --- the exit codes the workflow branches on ---------------------------------
# R2, one level down: refresh.yml maps the two year guards with LITERAL case
# labels while the scripts define EXIT_HOLD/EXIT_INCONCLUSIVE. Mutating
# EXIT_HOLD 3 -> 6 is green today; in CI a genuine hold would then fall through
# to `*) exit $code` — a hard failure with no banner and no hold state written,
# instead of the designed keep-last-good-plus-banner.

def _case_labels(run):
    """The numeric labels of a `case $code in ... esac` block."""
    return {int(m.group(1)) for m in re.finditer(r"^\s*(\d+)\)", run, re.M)}


@pytest.mark.parametrize("script,module", [
    ("check_year_alignment.py", "check_year_alignment"),
    ("check_roll_year_against_fir.py", "check_roll_year_against_fir"),
])
def test_the_refresh_case_labels_match_the_scripts_exit_codes(script, module):
    sys.path.insert(0, str(REPO / "scripts"))
    mod = importlib.import_module(module)
    # The two scripts name their success code differently; `or` is wrong here
    # because the value is 0.
    ok = getattr(mod, "EXIT_OK", getattr(mod, "EXIT_ALIGNED", None))
    run = next(r for r in _run_steps(_load("refresh.yml")) if script in r)
    assert _case_labels(run) == {ok, mod.EXIT_HOLD, mod.EXIT_INCONCLUSIVE}


# --- the refresh lands its data through a PR ---------------------------------
# ⚠️ These assert the SHAPE only; the step's behaviour can only be proved by a
# real run. What they CAN do is stop the step drifting back to a direct push to
# master (refused since enforce_admins went on, 2026-11-29: the 11-30 refresh
# died on GH006), and stop it being "simplified" into a form that swallows a
# real failure, which takes the heartbeat down silently.


def _commit_step_def() -> dict:
    steps = [s for job in _load("refresh.yml")["jobs"].values() for s in job["steps"]]
    return next(s for s in steps if "Commit regenerated data" in s.get("name", ""))


def _commit_step() -> str:
    return _commit_step_def()["run"]


def test_the_refresh_lands_through_a_pr_never_a_push_to_master():
    run = _commit_step()
    pushes = re.findall(r"git push[^\n]*", run)
    assert pushes, "the refresh pushes nothing"
    for push in pushes:
        assert "master" not in push, push
        assert '"$branch"' in push, f"every push names the refresh branch: {push}"
    assert "gh pr create --base master" in run
    assert "gh pr merge" in run


def test_the_refresh_pr_is_opened_and_merged_with_the_pat():
    """A PR opened with GITHUB_TOKEN triggers no workflows, so its required
    checks never report and the merge can never happen."""
    step = _commit_step_def()
    assert step["env"]["PAT"] == "${{ secrets.HEARTBEAT_TOKEN }}"
    run = step["run"]
    for cmd in ("gh pr create", "gh pr merge"):
        line = next(l for l in run.splitlines() if cmd in l)
        assert 'GH_TOKEN="$PAT"' in line, line
    assert 'if [ "$HAS_PAT" != "true" ]' in run


def test_the_refresh_waits_on_exactly_the_required_jobs():
    """The names are branch protection's required contexts. Each must be a
    job's own reporting name, or the wait never sees it pass."""
    run = _commit_step()
    required = re.search(r'^\s*required="([^"]+)"', run, re.M).group(1).split()
    assert required == ["test", "url-state", "pr-body"]
    jobs = _load("tests.yml")["jobs"] | _load("pr-body.yml")["jobs"]
    for name in required:
        assert name in jobs and "name" not in jobs[name], name


def test_the_refresh_pr_step_still_fails_the_run_on_a_real_failure():
    """⚠️ THE HALF MOST LIKELY TO BE DELETED. A failed check, the deadline, a
    refused merge, a missing token and a PR that did not merge each exit 1;
    without them the deploy would run on data that never reached master."""
    run = _commit_step()
    assert "|| true" not in run
    assert run.count("exit 1") == 5, "expected no-token, failed-check, deadline, merge-refused and not-merged exits"
    assert re.search(r"\*\) echo \"::error::required check", run), "an unknown bucket must fail, not wait"
    assert "deadline=$((SECONDS + " in run and '"$SECONDS" -ge "$deadline"' in run, "the wait must be bounded"
    assert '"$state" != "MERGED"' in run


def test_the_refresh_job_outlives_its_wait():
    """The wait's own deadline must fire before the job timeout kills the run
    with no message."""
    budget = int(re.search(r"deadline=\$\(\(SECONDS \+ (\d+)\)\)", _commit_step()).group(1))
    timeout = _load("refresh.yml")["jobs"]["build"]["timeout-minutes"]
    assert timeout * 60 >= budget + 25 * 60, (timeout, budget)


def _shards():
    return _load("tests.yml")["jobs"]["url-state-shard"]["strategy"]["matrix"]["include"]


def test_the_browser_gates_are_falsified_inside_a_required_check():
    """falsify-gates.js breaks the page and requires both gates to go red. It
    protects nothing if the job is skipped or `url-state` ignores its result."""
    jobs = _load("tests.yml")["jobs"]
    _assert_gates("tests.yml", "gate-falsifiers", ["node tools/profiling/falsify-gates.js _site"])
    assert jobs["gate-falsifiers"]["if"] == jobs["url-state-shard"]["if"]
    assert "gate-falsifiers" in jobs["url-state"]["needs"]
    last = jobs["url-state"]["steps"][-1]["run"].strip().splitlines()[-1]
    assert last == " && ".join(
        '[ "${{ needs.%s.result }}" = "success" ]' % j for j in ("url-state-shard", "gate-falsifiers"))


def test_the_change_filter_covers_the_page_and_every_gate_it_runs():
    changed = next(s for s in _load("tests.yml")["jobs"]["url-state-changes"]["steps"]
                   if s.get("id") == "changed")["run"]
    pattern = re.compile(re.search(r"grep -qE '([^']+)'", changed).group(1))
    for path in ("web/index.html", "web/data/temporal.json", "scripts/build_site.py",
                 ".github/workflows/tests.yml", "tools/profiling/package-lock.json",
                 "tools/profiling/verify-url-state.js", "tools/profiling/verify-smoke.js",
                 "tools/profiling/verify-blurbs.js", "tools/profiling/falsify-gates.js"):
        assert (Path(__file__).parents[1] / path).exists(), path
        assert pattern.search(path), path
    assert not pattern.search("src/load_roads.py")


def test_url_state_shards_partition_each_build_exactly():
    """Each build's views are walked once, and its catch-all excepts exactly
    the views the other shards name. S211: an unquoted flow mapping split
    `--views-except=money,services,development` at the commas, so the catch-all
    ran `--views-except=money` and walked two views twice — every flag still
    valid, every shard green. S213: three more mutations stayed green, because
    a view NAMED was taken as a view WALKED and the builds were never counted —
    `--part=links` on both money shards (money walked nowhere), the catch-all
    made `--part=links` (ratio, uses and lab walked nowhere), and every full
    shard deleted."""
    pages = {}
    for m in _shards():
        assert set(m) == {"shard", "page", "flags"}, m
        flags = dict(f.split("=", 1) for f in m["flags"].split())
        assert set(flags) <= {"--part", "--views", "--views-except"}, m
        # --part=links walks nothing, so a view it names is dropped, not walked.
        if "--views" in flags or "--views-except" in flags:
            assert flags.get("--part", "all") in {"walk", "all"}, m
        pages.setdefault(m["page"], []).append(flags)
    assert set(pages) == {"index.html", "dev-build-full/index.html"}, sorted(pages)
    for page, shards in pages.items():
        named = [v for f in shards for v in f.get("--views", "").split(",") if v]
        assert len(named) == len(set(named)), (page, named)
        excepts = [f["--views-except"] for f in shards if "--views-except" in f]
        if named or excepts:
            assert len(excepts) == 1, (page, excepts)
            assert sorted(excepts[0].split(",")) == sorted(named), (page, excepts, named)
        # Every shard of a build walks or links; between them, both happen.
        parts = {f.get("--part", "all") for f in shards}
        assert parts & {"walk", "all"} and parts & {"links", "all"}, (page, parts)


@pytest.mark.parametrize("workflow", ["deploy.yml", "refresh.yml"])
def test_the_publish_group_keeps_every_pending_run(workflow):
    """The default queue (single) cancels a PENDING run when another queues.

    A code push landing while the scheduled refresh waits behind a deploy would
    silently drop that week's refresh (FINDINGS_ci_publish_paths.md F2).
    """
    conc = _load(workflow)["concurrency"]
    assert conc["group"] == "refresh-map-data"
    assert conc["cancel-in-progress"] is False
    assert conc.get("queue") == "max"


def test_the_code_deploy_builds_from_the_branch_tip():
    """Without ref: master, a deploy queued behind a refresh checks out its
    trigger SHA, which lacks the refresh's data commit, and republishes last
    week's data (FINDINGS_ci_publish_paths.md F1)."""
    steps = [s for job in _load("deploy.yml")["jobs"].values() for s in job["steps"]]
    checkout = next(s for s in steps if s.get("uses", "").startswith("actions/checkout@"))
    assert (checkout.get("with") or {}).get("ref") == "master"
