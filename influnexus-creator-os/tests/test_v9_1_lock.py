"""V9.1 production lock (2 Dec 2026): one authoritative spec, superseded files marked, the daily package gate."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "V9_Technology_Content" / "08_TOOLS" / "validate_scripts.py"


def test_v9_1_is_the_single_authoritative_spec_and_entry_points_name_it():
    spec = (ROOT / "editorial" / "v9-policy.md").read_text(encoding="utf-8")
    assert spec.startswith("# V9.1") and "FROZEN" in spec and "Five distinct reels" in spec
    assert "V9.1" in (ROOT.parent / "CLAUDE.md").read_text(encoding="utf-8")
    assert "## V9.1 daily workflow (AUTHORITATIVE" in (ROOT / "RUNBOOK.md").read_text(encoding="utf-8")
    prompt = (ROOT / "config" / "scheduled_task_prompt.md").read_text(encoding="utf-8")
    assert "V9.1" in prompt and "FIVE ranked reels" in prompt and "TWO documentaries" in prompt
    assert "never create, change or delete scheduled tasks" in prompt


def test_obsolete_sources_are_marked_superseded():
    for f in ("library/APPROVED_SCRIPTS.md", "V9_Technology_Content/00_MASTER_RULES.md"):
        assert "SUPERSEDED" in (ROOT / f).read_text(encoding="utf-8")[:300]


def _pkg(tmp_path, window_hours_ok=True):
    """A copy of the real 2 Dec daily package, with its research window moved so the freshness gate can be tested."""
    import shutil
    src = ROOT / "daily" / "2026-12-02" / "v9_1"
    for sub in ("content", "research"):
        shutil.copytree(src / sub, tmp_path / sub)
    meta = json.loads((src / "package.json").read_text(encoding="utf-8"))
    if not window_hours_ok:      # the same scripts, judged against a window a week later: every development is stale
        meta["research_window"].update(start_utc="2026-12-08T00:00:00Z", end_utc="2026-12-09T00:00:00Z")
    (tmp_path / "package.json").write_text(json.dumps(meta), encoding="utf-8")
    return subprocess.run([sys.executable, str(TOOL), "--package", str(tmp_path), "--check-only"], capture_output=True,
                          text=True, cwd=str(ROOT))


def test_daily_package_passes_with_fresh_ranked_scripts(tmp_path):
    r = _pkg(tmp_path)
    assert r.returncode == 0, r.stdout[-2000:]


def test_freshness_gate_rejects_out_of_window_developments(tmp_path):
    r = _pkg(tmp_path, window_hours_ok=False)
    assert r.returncode == 1 and "outside the research window" in r.stdout


def test_backlog_hold_mechanism_and_the_re_audited_backlog():
    """Software checks are not fact checks: a HOLD.md blocks every script in its package. The 1 Dec backlog's hold was
    lifted only after corrections and an independent re-audit; it now validates, and the lift is on record."""
    assert not (ROOT / "V9_Technology_Content" / "HOLD.md").exists()
    assert "Hold lifted" in (ROOT / "V9_Technology_Content" / "HOLD_LIFTED_2026-12-02.md").read_text(encoding="utf-8")
    r = subprocess.run([sys.executable, str(TOOL), "--check-only"], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0 and r.stdout.count("APPROVED") == 7, r.stdout[-1500:]


def test_a_hold_file_blocks_every_script(tmp_path):
    import shutil
    src = ROOT / "daily" / "2026-12-02" / "v9_1"
    for sub in ("content", "research"):
        shutil.copytree(src / sub, tmp_path / sub)
    shutil.copy(src / "package.json", tmp_path / "package.json")
    (tmp_path / "HOLD.md").write_text("# CORRECTIONS REQUIRED: test\n", encoding="utf-8")
    r = subprocess.run([sys.executable, str(TOOL), "--package", str(tmp_path), "--check-only"], capture_output=True,
                       text=True, cwd=ROOT)
    assert r.returncode == 1 and r.stdout.count("package on HOLD") == 7


def test_the_2_dec_daily_package_meets_the_v9_1_contract():
    pkg = ROOT / "daily" / "2026-12-02" / "v9_1"
    r = subprocess.run([sys.executable, str(TOOL), "--package", str(pkg), "--check-only"], capture_output=True, text=True,
                       cwd=ROOT)
    assert r.returncode == 0, r.stdout
    assert r.stdout.count("APPROVED") == 7
    meta = json.loads((pkg / "package.json").read_text(encoding="utf-8"))
    assert meta["recommended"] == "reel_1" and meta["research_window"]["start_utc"] == "2026-12-01T07:22:08Z"
    assert "2026-12-02/v9_1/TODAY_V9_1.md" in (ROOT / "daily" / "LATEST_V9_1.md").read_text(encoding="utf-8")


def test_run_log_corrections_are_appended_and_notifications_are_not_repeated(tmp_path):
    import datetime as dt
    import pytest
    from creatoros.research import runs
    log, daily = tmp_path / "runs.jsonl", tmp_path / "daily"
    t0 = dt.datetime(2026, 12, 3, 3, 11, tzinfo=dt.timezone.utc)
    st = runs.start(log, "scheduled", root=tmp_path, now=t0)
    assert runs.notified(log, st["ist_date"]) == []
    runs.end(log, daily, "READY", run_id=st["run_id"], delivery="requested", channel="push", now=t0 + dt.timedelta(minutes=30))
    assert len(runs.notified(log, st["ist_date"])) == 1          # a second notification that day is a duplicate
    before = log.read_text(encoding="utf-8")
    rec = runs.correct(log, st["run_id"], "package_status", "VALID", "summary read the wrong package path", daily=daily)
    assert rec["event"] == "correction" and rec["new"] == "VALID"
    assert log.read_text(encoding="utf-8").startswith(before)    # append-only: nothing earlier was rewritten
    with pytest.raises(ValueError):
        runs.correct(log, st["run_id"], "package_status", "VALID", "why", daily=daily)


def test_freshness_needs_timestamp_provenance(tmp_path):
    _pkg(tmp_path)
    f = tmp_path / "content" / "reel_1.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    d["freshness"].pop("timestamp_source")
    f.write_text(json.dumps(d), encoding="utf-8")
    r = subprocess.run([sys.executable, str(TOOL), "--package", str(tmp_path), "--check-only"], capture_output=True,
                       text=True, cwd=str(ROOT))
    assert r.returncode == 1 and "timestamp_source" in r.stdout
