"""Storytelling V5.0 (the creator's Master System Prompt of 29 Nov 2026; package scheme "v11").

Layered on V7-V10 packages from 2026-11-29: the job is a credible human story about technology, not a news summary.
Checks here are editorial structure, never view predictions:

- a 12-question verification brief (what happened, who, original claim, primary source ... next milestone), with every
  statement classified (verified fact, company claim, scientific finding, announced target, demonstrated result,
  commercial availability, expert prediction, speculation);
- the 15 storytelling layers, each used or deliberately skipped with a reason (tools, not mandatory sentences);
- payoff-first writing: the payoff and the hook's promise are written before the hook, and the ending delivers it;
- at least 15 internal hooks across the 15 hook structures; the opening phrase lands in about two seconds;
- micro-hooks that renew curiosity without the banned artificial transitions;
- close one loop, open another (never a promised episode that is not actually tracked);
- one recurring editorial series and one audience promise;
- the nine-part /100 quality score and the nine-question anti-abrupt ending gate;
- one controlled experiment variable per reel, recorded for the seven-day review.
"""
from __future__ import annotations

import re

from . import lint

V11_FROM = "2026-11-29"

VERIFICATION_BRIEF = ["what_happened", "who_is_responsible", "original_claim", "primary_source", "when", "independent_evidence",
                      "demonstrated", "experimental", "operational_status", "obstacles", "realistic_implications",
                      "next_milestone"]
STATEMENT_TYPES = ["verified fact", "company claim", "scientific finding", "announced target", "demonstrated result",
                   "commercial availability", "expert prediction", "speculation"]
LAYERS = ["pattern_interruption", "bold_claim", "credibility", "numerical_specificity", "curiosity_gap", "human_relevance",
          "protagonist", "impossible_challenge", "conflict_stakes", "mechanism", "unexpected_revelation", "verified_result",
          "prediction_uncertainty", "payoff", "follower_conversion"]
# Layers every script must actually use (the others may be skipped with a reason: not every story has a mechanism or a number).
CORE_LAYERS = ["pattern_interruption", "credibility", "curiosity_gap", "human_relevance", "verified_result", "payoff",
               "follower_conversion"]
HOOK_STRUCTURES = ["bold claim + payoff", "numbered claim + payoff", "credibility + numbered claim + payoff",
                   "impossible challenge + unexpected solution", "contradiction + evidence",
                   "extraordinary achievement + consequence", "protagonist + ambition", "unexpected comparison",
                   "personal relevance", "counterintuitive discovery", "prediction vs current reality", "hidden mechanism",
                   "scientific breakthrough", "historical contrast", "future consequence"]
MIN_HOOKS_V11, MIN_STRUCTURES_V11 = 15, 6
MAX_OPENING_PHRASE_WORDS = 8          # the opening phrase must be understood in about 1-2 seconds
MICRO_HOOK_TYPES = ["unexpected obstacle", "surprising number", "contradiction", "mechanism reveal", "turning point",
                    "meaningful consequence", "result that challenges expectations"]
BANNED_TRANSITIONS = ["but wait", "here's the crazy part", "here is the crazy part", "you won't believe this",
                      "you wont believe this", "this changes everything", "let that sink in"]
SERIES = ["The Impossible Made Possible", "What Nobody Is Explaining", "The Global Tech Race", "Beyond the Billion-Dollar Claim",
          "How They Actually Did It", "The Next Big Thing", "Technology That Could Change Your Life",
          "Science Fiction Becoming Reality", "The Future of Money", "The Future of Healthcare"]
AUDIENCE_PROMISES = ["I explain technology better than headlines do", "I separate hype from reality",
                     "I explain how extraordinary things become possible", "I connect technology with real-world consequences",
                     "I explain the global competition shaping the future", "I identify the next milestone worth watching"]
QUALITY_V11 = {"hook_strength": 15, "credibility_accuracy": 15, "curiosity_retention": 10, "conflict_stakes": 10,
               "cause_effect": 15, "mechanism_explanation": 10, "distinctive_perspective": 10, "payoff_quality": 10,
               "follower_conversion": 5}
QUALITY_V11_TARGET = 85
ENDING_GATE = {
    "question_answered": "Is the original question answered?",
    "claim_supported": "Is the central claim supported?",
    "mechanism_understandable": "Is the mechanism (or how it happened) understandable?",
    "result_accurate": "Is the result accurately represented?",
    "implication_credible": "Is the future implication credible?",
    "payoff_meaningful": "Is the payoff meaningful?",
    "ending_complete": "Does the ending feel complete?",
    "reason_to_remember": "Does the viewer have a reason to remember the creator?",
    "future_curiosity_connected": "Is any future curiosity naturally connected?",
}
EXPERIMENT_VARIABLES = ["hook structure", "story structure", "payoff style", "ending style", "series", "length"]
GENERIC_CTAS = ["like and follow", "smash that", "hit follow", "follow for more", "don't forget to follow", "like and subscribe"]
_EPISODE = re.compile(r"\b(part \d|part two|next video|next episode|tomorrow i'?ll|follow for part)\b", re.I)
_SKIPPED = re.compile(r"^\s*(skipped|not used|n/?a)\b", re.I)


def is_skipped(note) -> bool:
    return bool(_SKIPPED.match(str(note or "")))


def banned_transitions(text: str) -> list[str]:
    low = re.sub(r"\s+", " ", str(text).lower().replace("’", "'"))
    return [b for b in BANNED_TRANSITIONS if b in low]


def opening_phrase(hook: str) -> str:
    """The first clause of the hook: up to the first sentence or clause break."""
    return re.split(r"[.!?,;:—–]", hook.strip(), maxsplit=1)[0].strip()


def quality(p: dict) -> dict:
    sc = p.get("quality_v11") if isinstance(p.get("quality_v11"), dict) else {}
    bad = [k for k in QUALITY_V11 if not isinstance(sc.get(k), (int, float)) or not 0 <= sc[k] <= 10]
    total = round(sum(w * float(sc.get(k, 0) or 0) / 10 for k, w in QUALITY_V11.items()), 1)
    probs = [f"quality_v11 scores missing or out of 0-10: {bad}"] if bad else []
    if not bad and total < QUALITY_V11_TARGET and not (p.get("revisions") == lint.MAX_REVISIONS
                                                       and str(p.get("quality_limitation", "")).strip()):
        weak = sorted(QUALITY_V11, key=lambda k: sc[k])[:3]
        probs.append(f"Storytelling quality {total}/100 is below {QUALITY_V11_TARGET}: revise the weakest areas {weak} "
                     f"(max {lint.MAX_REVISIONS} revisions), then state quality_limitation")
    return {"total": total, "weights": QUALITY_V11, "problems": probs}


def _gate(name: str, questions: dict, answers) -> list[str]:
    probs = []
    for k, q in questions.items():
        a = answers.get(k) if isinstance(answers, dict) else None
        if not isinstance(a, dict) or not isinstance(a.get("pass"), bool) or len(str(a.get("why", "")).split()) < 4:
            probs.append(f"{name} '{q}' needs {{pass: true/false, why: a concrete reason}}")
        elif not a["pass"]:
            probs.append(f"{name} failed: {q} ({a['why']}); rewrite the narrative")
    return probs


def problems(p: dict, chk: dict) -> list[str]:
    """Everything Storytelling V5.0 adds to a V9/V10 package."""
    from ..editing.align import script_sentences
    probs = []
    se = p.get("story_engine") if isinstance(p.get("story_engine"), dict) else None
    if se is None:
        return ["story_engine: missing (Storytelling V5.0: verification brief, 15 layers, payoff, loops, series, promise)"]
    vb = se.get("verification_brief") if isinstance(se.get("verification_brief"), dict) else {}
    miss = [k for k in VERIFICATION_BRIEF if not str(vb.get(k, "")).strip()]
    if miss:
        probs.append(f"story_engine.verification_brief: answer {miss} (say 'none' or 'unknown' rather than guess)")
    st = se.get("statement_types") if isinstance(se.get("statement_types"), list) else []
    if not st:
        probs.append("story_engine.statement_types: classify each script statement (verified fact, company claim, ...)")
    for s in st:
        if not isinstance(s, dict) or s.get("type") not in STATEMENT_TYPES or not str(s.get("statement", "")).strip():
            probs.append(f"statement_types: each entry needs a statement and a type from {STATEMENT_TYPES}")
            break
        if s["type"] in ("announced target", "expert prediction", "speculation", "company claim") and not s.get("framed_as_such"):
            probs.append(f"statement '{s['statement'][:40]}' is a {s['type']}: the script must frame it as one (framed_as_such)")
    layers = se.get("layers") if isinstance(se.get("layers"), dict) else {}
    miss = [k for k in LAYERS if not str(layers.get(k, "")).strip()]
    if miss:
        probs.append(f"story_engine.layers: say how each layer is used, or 'skipped: reason' ({miss})")
    skipped_core = [k for k in CORE_LAYERS if k in layers and is_skipped(layers[k])]
    if skipped_core:
        probs.append(f"story_engine.layers: these layers cannot be skipped {skipped_core}")
    used = [k for k in LAYERS if str(layers.get(k, "")).strip() and not is_skipped(layers[k])]
    if len(used) > 13:
        probs.append("story_engine.layers: do not overcrowd a 45-second script; skip the layers the story does not need")
    for k in ("payoff", "promise", "insight", "evidence_vs_interpretation"):
        if len(str(se.get(k, "")).split()) < 5:
            probs.append(f"story_engine.{k}: write it out (payoff and promise are decided before the hook)")
    sents = script_sentences(p["script"])
    if sents and se.get("payoff_sentence") not in range(1, len(sents) + 1):
        probs.append("story_engine.payoff_sentence: the 1-based number of the sentence that delivers the payoff")
    elif sents and se["payoff_sentence"] < max(2, len(sents) - 2):
        probs.append("story_engine.payoff_sentence: the payoff belongs near the end (close the loop before the outro)")
    if sents and sents[-1].strip().lower() in p["hook"].strip().lower():
        probs.append("ending repeats the opening: deliver the payoff instead")
    mh = se.get("micro_hooks") if isinstance(se.get("micro_hooks"), list) else []
    if len(mh) < 2 or any(not isinstance(m, dict) or m.get("type") not in MICRO_HOOK_TYPES or not m.get("sentence") for m in mh):
        probs.append(f"story_engine.micro_hooks: at least two renewals of curiosity, each {{sentence, type from {MICRO_HOOK_TYPES}}}")
    nl = se.get("next_loop") if isinstance(se.get("next_loop"), dict) else {}
    if len(str(nl.get("opens", "")).split()) < 4:
        probs.append("story_engine.next_loop.opens: after the payoff, the milestone, challenge or question worth returning for")
    if (_EPISODE.search(p["script"]) or _EPISODE.search(str(nl.get("opens", "")))) and nl.get("tracked") is not True:
        probs.append("the script promises a future episode: only if it will actually be tracked (next_loop.tracked: true)")
    if se.get("series") not in SERIES:
        probs.append(f"story_engine.series must be one of {SERIES}")
    if se.get("audience_promise") not in AUDIENCE_PROMISES:
        probs.append(f"story_engine.audience_promise must be one of {AUDIENCE_PROMISES}")
    if not str(se.get("next_milestone", "")).strip():
        probs.append("story_engine.next_milestone: the next observable milestone (recorded in research/milestones.jsonl)")
    ex = se.get("experiment") if isinstance(se.get("experiment"), dict) else {}
    if ex.get("variable") not in EXPERIMENT_VARIABLES or not str(ex.get("variant", "")).strip():
        probs.append(f"story_engine.experiment: one primary variable from {EXPERIMENT_VARIABLES} and today's variant")
    # hooks: 15 candidates across the hook structures; the opening phrase lands in about two seconds
    hooks = p.get("hooks") or []
    if len(hooks) < MIN_HOOKS_V11:
        probs.append(f"Storytelling V5.0: generate at least {MIN_HOOKS_V11} internal hooks ({len(hooks)} given)")
    bad = [h.get("text", "")[:30] for h in hooks if h.get("structure") not in HOOK_STRUCTURES]
    if bad:
        probs.append(f"hooks {bad[:3]} need a structure from {HOOK_STRUCTURES}")
    if len({h.get("structure") for h in hooks}) < MIN_STRUCTURES_V11:
        probs.append(f"explore at least {MIN_STRUCTURES_V11} hook structures")
    if len(opening_phrase(p["hook"]).split()) > MAX_OPENING_PHRASE_WORDS:
        probs.append(f"the hook's opening phrase is over {MAX_OPENING_PHRASE_WORDS} words: it must land in about two seconds")
    # spoken text: no artificial transitions, no generic begging
    low = p["script"].lower()
    probs += [f"script: artificial transition '{b}'" for b in banned_transitions(p["script"])]
    probs += [f"script: generic call to action '{c}'" for c in GENERIC_CTAS if c in low]
    probs += quality(p)["problems"]
    probs += _gate("ending gate", ENDING_GATE, p.get("ending_gate"))
    li = p.get("linkedin") or {}
    if len(str(li.get("caption", "")).split()) < 25:
        probs.append("linkedin.caption: a professional, insightful caption for a business and technology audience (25+ words)")
    return probs


def record(p: dict) -> dict:
    """The lightweight record kept for topic history, hook experiments, series and milestones."""
    se = p["story_engine"]
    chosen = next((h for h in p["hooks"] if h.get("text", "").strip() == p["hook"].strip()), {})
    return {"date": p["date"], "slug": p["slug"], "topic": p["topic"], "series": se["series"],
            "audience_promise": se["audience_promise"], "hook": p["hook"], "hook_structure": chosen.get("structure"),
            "experiment": se["experiment"], "payoff": se["payoff"], "next_loop": se["next_loop"],
            "next_milestone": se["next_milestone"], "quality_v11": quality(p)["total"]}
