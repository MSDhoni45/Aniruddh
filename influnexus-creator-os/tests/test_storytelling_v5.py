"""Storytelling V5.0 (the creator's Master System Prompt, 29 Nov 2026; package scheme v11)."""
import copy
import json
from pathlib import Path

import pytest

from creatoros import config
from creatoros.analytics import growth, learning, store
from creatoros.scripts import lint, package
from creatoros.scripts import storytelling as sv

SCRIPT = ("A rocket booster just landed itself. Engineers spent ten years on that problem. "
          "The hard part is slowing down from hypersonic speed. So they relit three engines at the right moment. "
          "The result is a booster that flies again. That cuts the cost of each launch. "
          "The next test is landing two in one week.")


def good() -> dict:
    hooks = [{"text": f"Hook number {i} about a booster", "structure": s, "approach": "contradiction",
              **{k: 7 for k in lint.HOOK_CRITERIA_V7}} for i, s in enumerate(sv.HOOK_STRUCTURES)]
    hooks[0].update(text="A rocket booster just landed itself.", accuracy=10)
    gate = {k: {"pass": True, "why": "a concrete reason stated here"} for k in sv.ENDING_GATE}
    layers = {k: f"used: sentence {i % 6 + 1}" for i, k in enumerate(sv.LAYERS)}
    layers["numerical_specificity"] = "skipped: no verified number improves the story"
    layers["conflict_stakes"] = "skipped: the stakes are carried by cost"
    return {"date": "2026-11-29", "slug": "s", "topic": "t", "script": SCRIPT, "hook": "A rocket booster just landed itself.",
            "hooks": hooks, "revisions": 1, "quality_v11": {k: 9 for k in sv.QUALITY_V11}, "ending_gate": gate,
            "linkedin": {"caption": " ".join(["word"] * 30)},
            "story_engine": {
                "verification_brief": {k: "answered from the opened source" for k in sv.VERIFICATION_BRIEF},
                "statement_types": [{"statement": "the booster landed", "type": "demonstrated result"},
                                    {"statement": "two in one week", "type": "announced target", "framed_as_such": True}],
                "layers": layers, "payoff": "reuse is what makes launches cheaper, and this proves it works",
                "promise": "how a falling booster lands itself", "payoff_sentence": 6,
                "insight": "the landing matters less than the turnaround time between flights",
                "evidence_vs_interpretation": "the landing is evidence; the cost effect is the company's stated aim",
                "micro_hooks": [{"sentence": 2, "type": "unexpected obstacle"}, {"sentence": 4, "type": "mechanism reveal"}],
                "next_loop": {"opens": "whether two landings in one week happen", "tracked": False},
                "series": "How They Actually Did It", "audience_promise": "I explain how extraordinary things become possible",
                "next_milestone": "two landings in one week", "experiment": {"variable": "hook structure",
                                                                            "variant": "bold claim + payoff"}}}


def probs(p):
    return sv.problems(p, {})


def test_a_complete_story_engine_passes():
    assert probs(good()) == []


def test_quality_weights_sum_to_100_and_the_target_is_enforced():
    assert sum(sv.QUALITY_V11.values()) == 100
    p = good()
    p["quality_v11"] = {k: 7 for k in sv.QUALITY_V11}
    assert any("below 85" in x for x in probs(p))
    p.update(revisions=lint.MAX_REVISIONS, quality_limitation="the story has no visual mechanism to show")
    assert not any("below 85" in x for x in probs(p))


def test_fifteen_hooks_across_six_structures_and_a_two_second_opening():
    p = good()
    p["hooks"] = p["hooks"][:10]
    assert any("at least 15" in x for x in probs(p))
    p = good()
    for h in p["hooks"]:
        h["structure"] = "bold claim + payoff"
    assert any("hook structures" in x for x in probs(p))
    p = good()
    p["hook"] = "A reusable orbital class rocket booster built by engineers in Texas landed"
    assert any("opening phrase" in x for x in probs(p))


@pytest.mark.parametrize("phrase", ["But wait,", "Here's the crazy part:", "This changes everything.", "Let that sink in."])
def test_artificial_transitions_are_rejected(phrase):
    p = good()
    p["script"] = SCRIPT.replace("So they relit", f"{phrase} They relit")
    assert any("artificial transition" in x for x in probs(p))


def test_core_layers_cannot_be_skipped_and_layers_cannot_be_crammed():
    p = good()
    p["story_engine"]["layers"]["payoff"] = "skipped: no time"
    assert any("cannot be skipped" in x for x in probs(p))
    p = good()
    p["story_engine"]["layers"] = {k: "used" for k in sv.LAYERS}
    assert any("overcrowd" in x for x in probs(p))


def test_targets_and_predictions_must_be_framed_and_the_brief_complete():
    p = good()
    p["story_engine"]["statement_types"][1]["framed_as_such"] = False
    assert any("announced target" in x for x in probs(p))
    p = good()
    p["story_engine"]["verification_brief"]["next_milestone"] = ""
    assert any("verification_brief" in x for x in probs(p))


def test_payoff_must_come_near_the_end_and_differ_from_the_opening():
    p = good()
    p["story_engine"]["payoff_sentence"] = 1
    assert any("payoff belongs near the end" in x for x in probs(p))
    p = good()
    p["script"] = SCRIPT.replace("The next test is landing two in one week.", "A rocket booster just landed itself.")
    assert any("repeats the opening" in x for x in probs(p))


def test_promised_episodes_must_be_tracked_and_ctas_are_natural():
    p = good()
    p["script"] = SCRIPT + " Follow for part 2."
    out = probs(p)
    assert any("future episode" in x for x in out)
    p["story_engine"]["next_loop"]["tracked"] = True
    assert not any("future episode" in x for x in probs(p))
    p = good()
    p["script"] = SCRIPT + " Like and follow for more."
    assert any("generic call to action" in x for x in probs(p))


def test_ending_gate_any_fail_means_rewrite():
    p = good()
    p["ending_gate"]["ending_complete"] = {"pass": False, "why": "it stops mid-thought without the payoff"}
    assert any("ending gate failed" in x for x in probs(p))


def test_series_promise_and_experiment_are_required():
    p = good()
    p["story_engine"].update(series="Random Facts", audience_promise="x", experiment={})
    out = probs(p)
    assert any("series" in x for x in out) and any("audience_promise" in x for x in out) and any("experiment" in x for x in out)


def test_v11_length_is_90_to_105_words_45_seconds_max():
    lim = lint.limits("v11")
    assert lim["target_words"] == [90, 105] and lim["hard_max_seconds"] == 45
    chk = lint.check(" ".join(["Signal phones work."] * 40), "english", "v11")
    assert any("hard maximum" in x for x in chk["problems"])


def test_package_scheme_v11_applies_from_29_nov():
    assert sv.V11_FROM == "2026-11-29"
    base = {"scoring": "v7", "date": "2026-11-29"}
    assert package.is_v11(base) and not package.is_v11({**base, "date": "2026-11-28"})


def test_goal_and_phases_follow_the_four_month_plan():
    s = growth.settings()
    assert (s["target_followers"], s["days"], s["start_date"]) == (150000, 121, "2026-11-29")
    assert growth.phase(1)[0].startswith("Phase 1") and growth.phase(121)[0].startswith("Phase 4")
    assert growth.phase(122)[0].startswith("After day")


def test_performance_intelligence_tracks_the_new_variables(tmp_path):
    f = tmp_path / "p.csv"
    for vid, hs, fol in [("a", "contradiction + evidence", 20), ("b", "contradiction + evidence", 22),
                         ("c", "contradiction + evidence", 18), ("d", "bold claim + payoff", 5), ("e", "bold claim + payoff", 6),
                         ("f", "bold claim + payoff", 4)]:
        store.upsert(dict(date="2026-11-29", video_id=vid, platform="instagram", checkpoint="7d", views="1000", reach="800",
                          non_follower_reach="600", retention_3s="0.7", rewatches="30", new_followers=str(fol),
                          hook_structure=hs), f)
    d = learning.learn(f)
    groups = {g["name"]: g for g in d["dimensions"]["hook_structure"]}
    assert groups["contradiction + evidence"]["enough_data"] and d["baseline"]["follows_per_1k_reach"] is not None
    assert any("hook_structure: strongest follower conversion 'contradiction + evidence'" in x for x in d["lessons"])
    with pytest.raises(ValueError):
        store.upsert(dict(date="2026-11-29", video_id="z", platform="instagram", checkpoint="7d", rewatches="-1"), f)


def test_record_keeps_series_hook_structure_experiment_and_milestone():
    r = sv.record(good())
    assert r["series"] == "How They Actually Did It" and r["hook_structure"] == sv.HOOK_STRUCTURES[0]
    assert r["next_milestone"] and r["experiment"]["variable"] == "hook structure"


# --- the real 29 Nov 2026 package (first Storytelling V5.0 run) ------------------------------------------------------

def real():
    d = Path(__file__).parent / "fixtures" / "v11_2026-11-29"
    return json.loads((d / "package.json").read_text(encoding="utf-8")), d


def test_real_package_is_recording_ready_and_renders_the_seven_sections(tmp_path, monkeypatch):
    p, d = real()
    monkeypatch.setattr(package, "holds_for", lambda date: [])
    probs, info = package.validate(p)
    assert probs == [] and info["ready"]["status"] == "RECORDING READY" and package.is_v11(p)
    today = package.render_today(p, info)
    heads = ["## TODAY'S STORY", "## WHY THIS STORY", "## FINAL RECORDING SCRIPT", "## INSTAGRAM CAPTION", "## LINKEDIN CAPTION",
             "## COVER HEADLINE", "## VERIFIED SOURCES"]
    pos = [today.index(h) for h in heads]
    assert pos == sorted(pos) and "hooks" not in today.lower().split("## final recording script")[0]
    assert "College Board says" in p["script"] and "stolen" not in p["script"].lower()


def test_real_package_mutations_are_refused(monkeypatch):
    p, d = real()
    monkeypatch.setattr(package, "holds_for", lambda date: [])
    q = copy.deepcopy(p)
    q["script"] = q["script"].replace("Bad timing:", "But wait,")
    assert any("artificial transition" in x for x in package.validate(q)[0])
    q = copy.deepcopy(p)
    q.pop("story_engine")
    assert any("story_engine" in x for x in package.validate(q)[0])
