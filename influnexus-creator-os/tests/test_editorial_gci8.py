"""GCI-8: Global Creator Intelligence V8.0, the creator's owner-locked editorial standard (29 Nov 2026; package scheme v12).

The documents here are test fixtures (an invented battery story and synthetic long-form chapters), not research: they
exercise the validator's acceptance and rejection rules. The real-package checks at the end use the repository's packages.
"""
import copy
import json
from pathlib import Path

import pytest

from creatoros import config
from creatoros.scripts import editorial as gci
from creatoros.scripts import lint, package

ROOT = Path(__file__).resolve().parents[1]
SENTS = ["A battery just charged in six minutes.",
         "A university lab built it so cars can refuel like petrol cars.",
         "The enemy is heat: fast charging usually kills cells within months.",
         "So how did this one survive?",
         "They coated each particle in a thin layer that pulls heat away.",
         "And the coating made the battery last longer too.",
         "It kept 90 percent capacity after a thousand charges.",
         "If it gets cheap, road trials could follow.",
         "Fast charging was never about speed; it was about heat.",
         "I break down the engineering behind headlines like this."]
SCRIPT = " ".join(SENTS)
LAYERS = {"pattern_interruption": [1], "bold_claim": [1], "credibility": [2], "numerical_specificity": [7],
          "curiosity_gap": [4], "protagonist": [2], "ambition": [2], "impossible_challenge": [3], "conflict_stakes": [3],
          "mechanism": [5], "unexpected_revelation": [6], "verified_result": [7], "future_prediction": [8], "payoff": [9],
          "follower_conversion": [10]}
CLAIM_IDS = {"bold_claim": ["c1"], "credibility": ["c2"], "numerical_specificity": ["c3"], "verified_result": ["c3"]}


def claim(cid, **kw):
    c = {"id": cid, "status": "CONFIRMED", "event_date": "2026-11-28", "classification": "research finding",
         "supporting_evidence": "the paper's results section states it", "corroboration": "an independent lab report agrees",
         "limitations": "laboratory cells only",
         "evidence": [{"url": f"https://example.org/{cid}", "date": "2026-11-28", "access": "opened", "kind": "primary"}]}
    c.update(kw)
    return c


def doc(**over) -> dict:
    hooks = [{"text": f"Hook {i}: a battery that charges fast", "technique": t} for i, t in enumerate(gci.HOOK_TECHNIQUES)]
    hooks[1] = {"text": SENTS[0], "technique": "numerical claim + payoff"}
    d = {"kind": "short", "script": SCRIPT, "hook": SENTS[0], "hooks": hooks,
         "claims": [claim("c1"), claim("c2", classification="demonstrated achievement"), claim("c3")],
         "editorial": {
             "kind": "short", "payoff": "fast charging is limited by heat, not by speed itself",
             "hook_promise": "how a battery can charge in six minutes without dying", "payoff_decided_before_hook": True,
             "layers": {k: {"sentences": v, "how": "this sentence carries the layer", **({"claims": CLAIM_IDS[k]} if k in CLAIM_IDS else {})}
                        for k, v in LAYERS.items()},
             "curiosity_renewals": [{"sentence": 3, "type": "unexpected obstacle"},
                                    {"sentence": 6, "type": "result that challenges expectations"}],
             "future": {"proven": "lab cells survive a thousand fast charges", "unsolved": "cost and mass production",
                        "next_milestone": "a road trial in a car", "success_looks_like": "same capacity after real driving",
                        "could_prevent": "an expensive coating process"},
             "series": "How They Actually Did It", "return_reason": "I explain the engineering behind the headline numbers",
             "next_loop": {"opens": "whether a road trial happens", "tracked": False},
             "gates": {k: {"pass": True, "evidence": "sentence references show this in the script text clearly"} for k in gci.GATES},
             "revision_log": [{"weakness": "the first ending repeated the hook", "change": "rewrote the payoff about heat"}],
             "spoken_review": "read aloud twice; the colon in sentence three needs a short pause",
             "limitations": ["laboratory cells only"], "window_mode": "last_24h"}}
    d.update(over)
    return d


def problems(d):
    return gci.check_document(d)["problems"]


def test_complete_short_script_is_approved_with_full_record():
    r = gci.check_document(doc())
    assert r["problems"] == [] and r["approved"]
    rec = r["record"]
    assert rec["layers_satisfied"] == 15 and rec["gates_passed"] == 6 and rec["hooks_evaluated"] == 15
    assert len(rec["hook_techniques"]) == 15 and 90 <= rec["words"] <= 105 and 35 <= rec["seconds"] <= 45
    assert rec["layers"]["mechanism"]["text"] == [SENTS[4]]          # layer-to-sentence mapping quotes the real sentence


@pytest.mark.parametrize("layer", gci.LAYERS)
def test_every_layer_is_mandatory(layer):
    d = doc()
    del d["editorial"]["layers"][layer]
    assert any(f"layer {layer}" in x for x in problems(d))


def test_layers_must_point_at_real_sentences_and_every_sentence_must_carry_one():
    d = doc()
    d["editorial"]["layers"]["mechanism"]["sentences"] = [14]
    assert any("outside 1-10" in x for x in problems(d))
    d = doc()
    d["editorial"]["layers"]["unexpected_revelation"]["sentences"] = [5]
    assert any("carry no layer" in x for x in problems(d))


def test_fifteen_hooks_across_all_fifteen_techniques():
    d = doc()
    d["hooks"] = d["hooks"][:14]
    out = problems(d)
    assert any("at least 15" in x for x in out) and any("missing" in x for x in out)


def test_one_failed_gate_blocks_delivery():
    d = doc()
    d["editorial"]["gates"]["hook_payoff_alignment"] = {"pass": False, "evidence": "the ending answers a different question than the hook"}
    out = gci.check_document(d)
    assert not out["approved"] and any("FAILED" in x for x in out["problems"])


@pytest.mark.parametrize("phrase", ["But wait,", "You won't believe this:", "This changes everything."])
def test_empty_phrases_are_rejected(phrase):
    d = doc(script=SCRIPT.replace("So how did", f"{phrase} So how did"))
    assert any("empty phrase" in x for x in problems(d))


def test_duration_and_word_limits():
    assert any("spoken words" in x for x in problems(doc(script=" ".join(SENTS[:6]))))
    long = SCRIPT + " The lab says the coating adds very little weight to each cell they tested this year."
    assert any("spoken words" in x or "about" in x for x in problems(doc(script=long)))


def test_predictions_are_conditional_and_follow_proof():
    d = doc(script=SCRIPT.replace("If it gets cheap, road trials could follow.", "Road trials start soon in many cities."))
    assert any("conditionally" in x for x in problems(d))
    d = doc()
    d["editorial"]["layers"]["future_prediction"]["sentences"] = [3]
    assert any("proof before prediction" in x for x in problems(d))


def test_factual_rejection_unsupported_or_unclassified_claims():
    d = doc()
    d["claims"][2]["status"] = "UNVERIFIED"
    assert any("not supported" in x for x in problems(d))
    d = doc()
    d["claims"][0].pop("event_date")
    d["claims"][1]["classification"] = "vibes"
    out = problems(d)
    assert any("event_date" in x for x in out) and any("classification" in x for x in out)
    d = doc()
    d["editorial"]["layers"]["verified_result"]["claims"] = ["c9"]
    assert any("layer verified_result: cite" in x for x in problems(d))


def test_healthcare_needs_the_stage():
    s = SCRIPT.replace("It kept 90 percent capacity after a thousand charges.",
                       "In a clinical trial, 90 percent of patients improved.")
    d = doc(script=s)
    assert any("healthcare" in x for x in problems(d))
    d["claims"][2].update(domain="healthcare", stage="vibes")
    assert any("stage" in x for x in problems(d))
    d["claims"][2]["stage"] = "clinical trial"
    assert not any("healthcare" in x or "stage" in x for x in problems(d))


def test_finance_needs_the_claim_type():
    d = doc(script=SCRIPT.replace("If it gets cheap,", "If investors fund it,"))
    assert any("finance" in x for x in problems(d))
    d["claims"][0].update(domain="finance", finance_type="projection")
    assert not any("finance" in x for x in problems(d))


def test_india_china_comparison_needs_comparable_metrics():
    s = SCRIPT.replace("A university lab built it so cars can refuel like petrol cars.",
                       "India now builds these cells faster than China does.")
    d = doc(script=s)
    assert any("compares countries" in x for x in problems(d))
    d["claims"][1].update(domain="national_comparison", comparability="same metric")
    assert any("comparability" in x for x in problems(d))
    d["claims"][1].update(comparability="both figures are annual cell output in gigawatt hours from national statistics",
                          reporting_periods="India FY2025-26; China calendar 2025 (different periods, disclosed)")
    assert not any("comparab" in x or "compares countries" in x for x in problems(d))


def test_revised_script_must_show_the_revision_pass():
    d = doc()
    d["editorial"]["revision_log"] = []
    assert any("revision_log" in x for x in problems(d))
    d = doc()
    d["editorial"]["payoff_decided_before_hook"] = False
    assert any("payoff first" in x for x in problems(d))


def test_future_coverage_promises_must_be_tracked():
    d = doc(script=SCRIPT.replace("I break down the engineering behind headlines like this.",
                                  "Part two comes in the next video, so stay close."))
    assert any("follow-up register" in x for x in problems(d))


def _long(kind: str, chapters: int, per: int) -> dict:
    d = doc()
    chs, n = [], 0
    for c in range(chapters):
        body = []
        for j in range(per):
            n += 1
            body.append(f"Step {n} of the build shows engineers testing cell batch {c + 1} at stage {j + 1} today.")
        chs.append({"title": f"Chapter {c + 1} title", "script": " ".join(body), "recording_guidance": "calm, steady, lean in on numbers",
                    "loop": "what the next test reveals about heat"})
    chs[0]["script"] = SCRIPT + " " + chs[0]["script"]
    d.update(kind=kind, chapters=chs, script="", youtube_title="How a battery charged in six minutes",
             thumbnail_headline="Six minutes", description=" ".join(["A clear explanation of the engineering."] * 8))
    total = len(gci.sentences(gci.spoken_text(d)))
    d["editorial"].update(kind=kind, counterarguments=["lab cells are not car packs; the paper says so"],
                          curiosity_renewals=[{"sentence": 3 + i, "type": "surprising number"} for i in range(2 * chapters)])
    d["editorial"]["layers"]["payoff"]["sentences"] = [total - 1]
    d["editorial"]["layers"]["follower_conversion"]["sentences"] = [total]
    return d


def test_five_minute_youtube_script():
    d = _long("long_5", 4, 9)
    r = gci.check_document(d)
    assert r["problems"] == [], r["problems"]
    assert 600 <= r["record"]["words"] <= 750
    d["youtube_title"] = ""
    assert any("youtube_title" in x for x in problems(d))


def test_ten_minute_youtube_script():
    d = _long("long_10", 6, 13)
    r = gci.check_document(d)
    assert r["problems"] == [], r["problems"]
    assert 1200 <= r["record"]["words"] <= 1450
    d["editorial"]["counterarguments"] = []
    assert any("counterarguments" in x for x in problems(d))
    assert any("long_10 needs 1200-1450" in x for x in problems(_long("long_10", 6, 6)))


def test_yesterday_window_is_the_previous_ist_calendar_day():
    w = gci.previous_day_window("2026-11-29")
    assert w["start_ist"] == "2026-11-28T00:00:00+05:30" and w["end_ist"] == "2026-11-29T00:00:00+05:30"
    p = {**doc(), "date": "2026-11-29", "factcheck": {"claims": [dict(c, in_script=True) for c in doc()["claims"]]},
         "instagram": {"hashtags": ["#AI", "#Tech", "#Batteries"]}, "linkedin": {"caption": " ".join(["insight"] * 30)},
         "research_window": {"start_utc": "2026-11-28T10:00:00+00:00", "end_utc": "2026-11-29T10:00:00+00:00"}}
    p["editorial"] = dict(p["editorial"], window_mode="previous_calendar_day")
    chk = lint.check(p["script"], "english", "v12")
    assert any("previous IST calendar day" in x for x in gci.package_problems(p, chk))
    p["research_window"] = {k: w[k] for k in ("start_utc", "end_utc")}
    assert gci.package_problems(p, chk) == []
    p["instagram"]["hashtags"] = ["#AI"] * 7
    assert any("3-5" in x for x in gci.package_problems(p, chk))


def test_scheme_v12_is_mandatory_from_30_november():
    v7 = {"scoring": "v7"}
    assert package.is_v12({**v7, "date": "2026-11-30"})
    assert not package.is_v12({**v7, "date": "2026-11-29"})
    assert package.is_v12({**v7, "date": "2026-11-29", "editorial": {}})
    assert not package.is_v12({**v7, "date": "2026-11-28", "editorial": {}})


def test_framework_is_loaded_by_every_entry_point():
    """New sessions read CLAUDE.md, the RUNBOOK and the scheduled task's approved prompt; all name GCI-8."""
    claude = (ROOT.parent / "CLAUDE.md").read_text(encoding="utf-8")
    assert "GCI-8" in claude and "editorial-check" in claude
    assert "## GCI-8" in (ROOT / "RUNBOOK.md").read_text(encoding="utf-8")
    assert "GCI-8" in (ROOT / "config" / "scheduled_task_prompt.md").read_text(encoding="utf-8")
    assert config.settings()["script_v12"]["target_words"] == [90, 105]
