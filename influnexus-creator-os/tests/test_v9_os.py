"""V9 Creator Operating System (the creator's execution contract, 1 Dec 2026), layered on GCI-8.

Fixture documents (an invented battery story) exercise the validator; they are not research.
"""
import copy
import shutil

import pytest

from creatoros import config
from creatoros.scripts import editorial as gci
from creatoros.scripts import v9
from tests.test_editorial_gci8 import SCRIPT, SENTS, doc as gci8_doc

CRIT = v9.hook_criteria()


def v9doc(**over) -> dict:
    d = gci8_doc()
    d.update(date="2026-12-01", slug="fixture-battery", topic="A battery that charges in six minutes",
             cover_headline="Six minutes to charge", instagram_caption="A lab battery charged in six minutes. Here is how.",
             linkedin_caption=" ".join(["A clear engineering lesson about heat, materials and fast charging for builders."] * 3),
             hashtags=["#Batteries", "#Engineering", "#EV"], vocal_guidance="Calm; pause after the question; slow the payoff.")
    for i, h in enumerate(d["hooks"]):
        h["scores"] = {c: 6 for c in CRIT}
        h["misleading"] = False
    d["hooks"][1]["scores"] = {c: 9 for c in CRIT}            # the chosen hook is the strongest eligible one
    ed = d["editorial"]
    ed["framework"] = "V9"
    for k, L in ed["layers"].items():
        L["how"] = "this sentence carries the layer and moves the story forward"
    ed["research_brief"] = {k: "answered from the opened paper" for k in v9.brief_questions()}
    ed["topic_scores"] = {k: 7 for k in v9.topic_dimensions()}
    ed["spoken_review_method"] = "written review"
    for c in d["claims"]:
        c["independence"] = "independently verified"
    d["claims"][2]["text"] = "the cells kept 90 percent of capacity after a thousand charges"
    d.update(over)
    return d


def probs(d):
    return gci.check_document(d)["problems"]


def test_policy_files_drive_the_validator():
    assert v9.rule_ids() == gci.LAYERS and v9.gate_ids() == list(gci.GATES) and v9.hook_types() == gci.HOOK_TECHNIQUES
    assert len(CRIT) == 8 and len(v9.topic_dimensions()) == 13 and len(v9.brief_questions()) == 12


def test_complete_v9_reel_is_approved_with_individual_compliance():
    r = gci.check_document(v9doc())
    assert r["problems"] == [], r["problems"]
    c = r["record"]["compliance"]
    assert c["approval"] == "APPROVED FOR RECORDING"
    assert (c["storytelling"], c["quality_gates"], c["hooks_evaluated"]) == ("15/15", "6/6", "15/15")
    assert all(row["text"] for row in c["rules"]) and c["factual_verification"] == "SUPPORTED"
    md = v9.compliance_markdown(c, "fixture")
    assert "RULE 10 Technical mechanism: PASS" in md and "GATE 04 Hook-to-payoff alignment: PASS" in md


def test_spoken_word_counting_expands_numbers_and_acronyms():
    assert v9.number_words("11,000") == ["eleven", "thousand"]
    assert v9.number_words("2026") == ["twenty", "twenty-six"] and v9.number_words("44%") == ["forty-four", "percent"]
    assert v9.spoken_tokens("GPUs at NASA") == ["G", "P", "U", "at", "NASA"]
    m = v9.measure("It cost $1,250,000 in 2025.")
    assert m["written_words"] == 5 and m["spoken_words"] > 8 and "estimated" in m["basis"]


def test_invalid_duration_uses_spoken_not_written_words():
    longer = SCRIPT.replace("It kept 90 percent capacity after a thousand charges.",
                            "It kept 90 percent capacity after 1,000 charges at 45°C in 2025, said the IEEE paper and the MIT lab.")
    d = v9doc(script=longer)
    d["claims"][2]["supporting_evidence"] += " 1000 charges at 45 C in 2025"
    assert any("spoken words" in x or "estimated" in x for x in probs(d))
    assert any("spoken words" in x for x in probs(v9doc(script=" ".join(SENTS[:6]))))


@pytest.mark.parametrize("change,expect", [
    (lambda d: d["hooks"][1].update(misleading=True), "misleading"),
    (lambda d: d["hooks"][1]["scores"].update(factual_defensibility=5), "factual_defensibility"),
    (lambda d: d["hooks"][2]["scores"].update({c: 10 for c in CRIT}), "strongest eligible hook"),
    (lambda d: d["hooks"][3].pop("scores"), "score"),
])
def test_misleading_or_unearned_hooks_are_rejected(change, expect):
    d = v9doc()
    change(d)
    assert any(expect in x for x in probs(d))


def test_unsupported_numbers_and_unlabelled_independence_are_rejected():
    d = v9doc(script=SCRIPT.replace("So how did this one survive?", "So how did 500 cells survive?"))
    assert any("number 500" in x for x in probs(d))
    d = v9doc()
    d["claims"][0].pop("independence")
    assert any("independence" in x for x in probs(d))


@pytest.mark.parametrize("drop,expect", [
    ("research_brief", "research_brief"), ("topic_scores", "topic_scores"), ("spoken_review_method", "spoken_review_method"),
])
def test_incomplete_audits_are_rejected(drop, expect):
    d = v9doc()
    d["editorial"].pop(drop)
    assert any(expect in x for x in probs(d))


def test_rules_must_contribute_and_audio_tests_need_evidence():
    d = v9doc()
    d["editorial"]["layers"]["mechanism"]["how"] = "mentioned"
    assert any("contributes meaningfully" in x for x in probs(d))
    d = v9doc()
    d["editorial"]["spoken_review_method"] = "audio test"
    assert any("audio_evidence" in x for x in probs(d))


@pytest.mark.parametrize("layer", ["ambition", "mechanism", "future_prediction"])
def test_missing_rules_fail_and_the_report_says_which(layer):
    d = v9doc()
    del d["editorial"]["layers"][layer]
    r = gci.check_document(d)
    assert not r["approved"]
    row = next(x for x in r["record"]["compliance"]["rules"] if x["id"] == layer)
    assert row["pass"] is False and r["record"]["compliance"]["approval"].startswith("NOT APPROVED")


def test_missing_delivery_items_block_a_reel():
    d = v9doc()
    d.pop("cover_headline")
    d["hashtags"] = ["#AI"]
    out = probs(d)
    assert any("cover_headline" in x for x in out) and any("3-5" in x for x in out)


def youtube_doc(per: int = 17) -> dict:
    d = v9doc()
    filler = "Engineers tested another batch of cells under heat today."
    chs = [{"title": f"Chapter {w} story", "script": " ".join([filler] * per), "recording_guidance": "calm and clear, lean in",
            "loop": "what the next heat test reveals"} for w in ("one", "two", "three", "four")]
    chs[0]["script"] = SCRIPT + " " + chs[0]["script"]
    d.update(kind="youtube", chapters=chs, script="", youtube_title="How a battery charged in six minutes",
             thumbnail_headline="Six minutes", description=" ".join(["A clear explanation of the engineering."] * 8))
    for k in ("cover_headline", "instagram_caption", "linkedin_caption"):
        d.pop(k)
    total = len(gci.sentences(gci.spoken_text(d)))
    d["editorial"].update(kind="youtube", counterarguments=["lab cells are not car packs; the paper says so"],
                          curiosity_renewals=[{"sentence": 3 + i, "type": "surprising number"} for i in range(8)])
    d["editorial"]["layers"]["payoff"]["sentences"] = [total - 1]
    d["editorial"]["layers"]["follower_conversion"]["sentences"] = [total]
    return d


def test_youtube_script_650_to_850_spoken_words():
    r = gci.check_document(youtube_doc())
    assert r["problems"] == [], r["problems"]
    assert 650 <= r["record"]["compliance"]["spoken_words"] <= 850
    d = youtube_doc()
    d.pop("youtube_title")
    assert any("youtube_title" in x for x in probs(d))
    assert any("youtube needs 650-850" in x for x in probs(youtube_doc(per=6)))


def test_failed_scripts_never_sit_in_approved_and_retries_are_limited(tmp_path, monkeypatch):
    shutil.copytree(config.path("editorial"), tmp_path / "editorial")
    shutil.copytree(config.path("config"), tmp_path / "config")
    monkeypatch.setattr(config, "ROOT", tmp_path)
    good = v9doc()
    r = gci.check_document(good)
    out = v9.route(good, r, "report")
    assert (tmp_path / "library/approved/fixture-battery/script.json").exists() and out["failed_attempts"] == 0
    bad = v9doc()
    bad["editorial"]["gates"]["uniqueness"]["pass"] = False
    for i in range(3):
        out = v9.route(bad, gci.check_document(bad), "report")
    assert not (tmp_path / "library/approved/fixture-battery").exists()
    assert (tmp_path / "library/drafts/fixture-battery/compliance.md").exists()
    assert out["failed_attempts"] == 3 and "change the angle" in out["retry_limit"]


def test_v9_is_mandatory_from_1_december_and_older_documents_keep_their_rules():
    assert v9.applies({"date": "2026-12-01"}) and v9.applies({"editorial": {"framework": "V9"}})
    assert not v9.applies({"date": "2026-11-29"})
    assert gci.check_document(gci8_doc())["problems"] == []


def test_standalone_scripts_run_the_tiered_verification_gate():
    """A reel resting on search excerpts alone is never approved (the Samsung backlog draft, 1 Dec 2026)."""
    d = v9doc()
    for c in d["claims"]:
        for e in c["evidence"]:
            e["access"] = "search-index"
    assert any("search excerpts" in x for x in probs(d))
    d = v9doc()
    d["claims"][0]["evidence"][0]["kind"] = "primary (company blog)"
    assert any("kind" in x for x in probs(d))
