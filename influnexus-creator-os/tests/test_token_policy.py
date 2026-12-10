"""Token policy (Dec 2026): deterministic evidence checks and the model-usage ledger. Offline: no network, no model."""
import json

from creatoros.research import costs, evidence_tools as et


def test_quote_matching_ignores_markup_and_spacing_but_not_wording():
    page = "Starcloud and Google , have already launched AI pathfinder satellites[2], and other companies plan more."
    assert et.quote_found("Starcloud and Google, have already launched AI pathfinder satellites", page)
    assert et.quote_found("Starcloud and Google … other companies plan more.", page)
    assert not et.quote_found("Starcloud and Google have already launched AI data centres", page)


def test_verify_quotes_reports_match_missing_unreachable(tmp_path):
    (tmp_path / "research").mkdir()
    ev = [{"id": "a", "url": "u1", "access": "opened", "exact_quote": "the battery pack price rose five percent this year"},
          {"id": "b", "url": "u1", "access": "opened", "exact_quote": "a sentence the page never says at all, anywhere"},
          {"id": "c", "url": "u2", "access": "opened", "exact_quote": "unreachable page quote of some length"},
          {"id": "d", "url": "u3", "access": "search-index", "exact_quote": "not checked: never claimed as opened"}]
    (tmp_path / "research" / "s.evidence.json").write_text(json.dumps(ev), encoding="utf-8")
    pages = {"u1": {"status": 200, "text": "x " * 150 + "The battery pack price rose five percent this year.", "cached": True},
             "u2": {"status": 404, "text": "", "cached": False}}
    r = et.verify_quotes(tmp_path, fetcher=lambda u: pages[u])
    assert r["summary"] == {"MATCH": 1, "MISSING": 1, "UNREACHABLE": 1} and r["checked"] == 3 and r["network_fetches"] == 1


def test_cost_ledger_needs_a_source_and_flags_budget_overruns(tmp_path):
    log = tmp_path / "costs.jsonl"
    try:
        costs.add(log, "daily-v9.1-run", "all", "m", "reported-session-cost", usd=1.0)
        raise AssertionError("a cost without a source must be refused")
    except ValueError:
        pass
    costs.add(log, "daily-v9.1-run", "all", "m", "reported-session-cost", usd=18.57, run_id="r1", source="session usage")
    costs.add(log, "daily-v9.1-run", "fact-check", "m", "subscription-equivalent", input_tokens=200000, run_id="r2", source="agent usage")
    rep = costs.report(log, {"daily-v9.1-run": {"usd_per_run": 6.0}})["daily-v9.1-run"]["runs"]
    assert rep["r1"]["over_budget"] is True and str(rep["r2"]["over_budget"]).startswith("UNKNOWN")
