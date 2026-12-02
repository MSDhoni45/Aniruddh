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
    """A minimal daily package built from the approved 1 Dec backlog scripts, with a synthetic window."""
    src = ROOT / "V9_Technology_Content" / "08_TOOLS" / "content"
    (tmp_path / "content").mkdir()
    (tmp_path / "research").mkdir()
    ids = ["reel_01_claude", "reel_02_gemini", "reel_03_deepseek", "reel_04_samsung", "reel_05_koppar",
           "youtube_01_elon_musk", "youtube_02_india_china"]
    for rank, sid in enumerate(ids, 1):
        d = json.loads((src / f"{sid}.json").read_text(encoding="utf-8"))
        ev = json.loads((ROOT / "V9_Technology_Content" / "01_RESEARCH" / f"{sid}.evidence.json").read_text(encoding="utf-8"))
        (tmp_path / "research" / f"{sid}.evidence.json").write_text(json.dumps(ev), encoding="utf-8")
        if d["kind"] == "reel":
            d["rank"] = rank
        d["freshness"] = {"development_type": "new research", "published_at": "2026-11-30T12:00:00Z" if window_hours_ok
                          else "2026-11-20T12:00:00Z", "development": "a dated development used only for this test fixture",
                          "evidence": [ev[0]["id"]], "editorial_reason": "a current editorial reason stated in full for this test fixture so the gate can check it"}
        (tmp_path / "content" / f"{sid}.json").write_text(json.dumps(d), encoding="utf-8")
    (tmp_path / "package.json").write_text(json.dumps({
        "date": "2026-12-01", "research_window": {"start_utc": "2026-11-30T00:00:00Z", "end_utc": "2026-12-01T00:00:00Z",
                                                  "start_ist": "x", "end_ist": "y"},
        "recommended": "reel_01_claude",
        "recommendation_reason": "the strongest verified story with the clearest mechanism and payoff for a broad audience today"}),
        encoding="utf-8")
    return subprocess.run([sys.executable, str(TOOL), "--package", str(tmp_path), "--check-only"], capture_output=True,
                          text=True, cwd=str(ROOT))


def test_daily_package_passes_with_fresh_ranked_scripts(tmp_path):
    r = _pkg(tmp_path)
    assert r.returncode == 0, r.stdout[-2000:]


def test_freshness_gate_rejects_out_of_window_developments(tmp_path):
    r = _pkg(tmp_path, window_hours_ok=False)
    assert r.returncode == 1 and "outside the research window" in r.stdout


def test_backlog_with_a_failed_factual_audit_stays_on_hold():
    """Software checks are not fact checks: HOLD.md blocks every script in its package until a new audit passes."""
    assert (ROOT / "V9_Technology_Content" / "HOLD.md").exists()
    r = subprocess.run([sys.executable, str(TOOL), "--check-only"], capture_output=True, text=True, cwd=ROOT)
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
