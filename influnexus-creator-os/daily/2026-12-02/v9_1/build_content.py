#!/usr/bin/env python3
"""Build the 2 Dec 2026 V9.1 daily package's content files (content/<id>.json and package.json) from the final scripts in
scripts/ and the evidence registers in research/. Kept in the package as the durable record of the editorial decisions:
hooks and their scores, the 15-rule and 6-gate mapping, claims mapped to evidence ids, captions and chapters.

Every passage quoted in a rule or gate is taken from the script by sentence lookup, so it is verbatim by construction.
Scores are editorial judgements, not predictions. Run from influnexus-creator-os/:
  python3 daily/2026-12-02/v9_1/build_content.py && python3 V9_Technology_Content/08_TOOLS/validate_scripts.py --package daily/2026-12-02/v9_1
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent
PROJECT = PKG.parents[2]
sys.path.insert(0, str(PROJECT / "src"))
from creatoros.editing.align import script_sentences  # noqa: E402

DATE = "2026-12-02"
CATS = ["Bold defensible claim", "Numerical surprise", "Authority plus numerical evidence",
        "Extraordinary engineering challenge", "Contradiction", "Verified achievement", "Societal consequence",
        "Human ambition", "Scientific discovery", "Historical comparison", "Counterintuitive revelation",
        "Prediction versus reality", "Hidden technical mechanism", "Unexpected limitation", "Future consequence"]
DIMS = ["Timeliness", "Audience relevance", "Novelty", "Emotional potential", "Curiosity potential", "Human ambition",
        "Technical depth", "Numerical evidence", "Source credibility", "Shareability", "Visual storytelling potential",
        "Follower conversion potential", "Creator positioning"]
WINDOW = {"start_utc": "2026-12-01T07:22:08Z", "end_utc": "2026-12-02T07:22:08Z",
          "start_ist": "2026-12-01 12:52 IST", "end_ist": "2026-12-02 12:52 IST", "run_id": "2026-12-02-manual-125208"}


def clean_text(sid: str) -> str:
    return re.sub(r"\s+", " ", (PKG / "scripts" / f"{sid}.txt").read_text(encoding="utf-8")).strip()


class Script:
    def __init__(self, sid: str):
        self.sid, self.clean = sid, clean_text(sid)
        self.sents = script_sentences(self.clean)

    def n(self, ref) -> int:
        """1-based sentence number from an int or a unique sentence prefix."""
        if isinstance(ref, int):
            return ref
        hits = [i for i, s in enumerate(self.sents, 1) if s.startswith(ref)]
        assert len(hits) == 1, (self.sid, ref, hits)
        return hits[0]

    def s(self, ref) -> str:
        return self.sents[self.n(ref) - 1]

    def q(self, ref) -> str:
        return f"\"{self.s(ref)}\""


def annotate(sc: Script, cues: dict) -> str:
    """cues: {sentence ref: "[Cue]" placed before it}. Words stay identical to the clean script."""
    at = {sc.n(k): v for k, v in cues.items()}
    return " ".join((at[i] + " " if i in at else "") + s for i, s in enumerate(sc.sents, 1))


def hooks(spec: list) -> list[dict]:
    assert len(spec) == 15
    out = []
    for cat, (text, scores, *rej) in zip(CATS, spec):
        out.append({"category": cat, "text": text, "scores": scores, "rejected": rej[0] if rej else None})
    return out


def rules(sc: Script, spec: dict) -> dict:
    return {str(k): {"passages": [sc.s(r) for r in refs], "why": why, "result": "PASS"} for k, (refs, why) in spec.items()}


def topic(spec: list) -> dict:
    assert len(spec) == 13
    return {d: [s, why] for d, (s, why) in zip(DIMS, spec)}


def claims(sc: Script, spec: list) -> list[dict]:
    out = []
    for ref, ev, cls, date, *extra in spec:
        c = {"script_text": sc.s(ref), "evidence": ev, "classification": cls, "event_date": date}
        if extra:
            c.update(extra[0])
        out.append(c)
    return out


def renewals(sc: Script, spec: list) -> list[dict]:
    return [{"sentence": sc.n(r), "type": t} for r, t in spec]


def brief_from_md(slug: str, why_follow: str) -> dict:
    """The 12 research questions answered in research/<slug>.md (written before scripting)."""
    md = (PKG / "research" / f"{slug}.md").read_text(encoding="utf-8")
    a = {}
    for line in md.splitlines():
        m = re.match(r"^\s*(?:\*\*)?(\d{1,2})\.\s*(?:\*\*)?([^:]{2,40}):\s*(.+)$", line)
        if m and int(m.group(1)) not in a:
            a[int(m.group(1))] = m.group(3).strip()
    keys = {1: "what_happened", 2: "when", 3: "who", 4: "why_matters", 5: "surprising", 6: "mechanism", 7: "numbers",
            8: "independently_verified", 9: "company_claims", 11: "next_milestone", 12: "why_share"}
    out = {k: a.get(i, "unknown") for i, k in keys.items()}
    out["why_follow"] = why_follow
    return out


PERF_REEL = dict(pace="About 140 words a minute: unhurried, conversational, slightly faster through the mechanism.",
                 eye_contact="Lens throughout; glance down only on the number, then straight back to the lens.")


def perf(**k) -> dict:
    return {**PERF_REEL, **k}


# ======================================================================================================== REEL 1 CellGemma
def reel_1() -> dict:
    sc = Script("reel_1")
    return {
        "id": "reel_1", "kind": "reel", "rank": 1, "number": 1, "date": DATE,
        "version": "v1 (written to V9.1; first clause 6 words; lab-stage framing throughout)",
        "topic": "Google DeepMind's CellGemma: an open AI model that helped CAR T cells kill thyroid cancer cells in the lab",
        "event_date": "2026-12-01 (Google blog and CellGemma technical report)",
        "evidence_file": "deepmind-cellgemma-car-t.evidence.json", "series": "The Future of Healthcare",
        "freshness": {"development_type": "new research", "published_at": "2026-12-01T17:00:00Z",
                      "development": "Google DeepMind released CellGemma and its technical report on 1 Dec 2026, including the in-vitro CAR T result; first external pickup 17:00 UTC.",
                      "evidence": ["C1", "C8"]},
        "cover_text": "AI unmasked cancer cells. In a dish.",
        "rate_wpm": 140, "clean": sc.clean,
        "annotated": annotate(sc, {1: "[Curious]", 2: "[Authoritative]", 3: "[Serious]", 4: "[Increase energy]", 5: "[Emphasize]",
                                   6: "[Serious]", 7: "[Slow down]", 8: "[Warm]", 9: "[Subtle smile] [Hold eye contact]"}),
        "hooks": hooks([
            ("An AI helped unmask cancer cells, in a lab dish.", [9, 9, 9, 9, 8, 9, 9, 9]),
            ("A million virtual experiments, five real drugs, one surprising result.", [8, 7, 8, 8, 7, 7, 7, 8]),
            ("Google DeepMind ran over a million experiments without touching a cell.", [8, 8, 8, 8, 7, 6, 8, 8]),
            ("CAR T cells can't kill what they can't see.", [8, 8, 8, 8, 7, 8, 9, 8]),
            ("The drug didn't kill cancer, but it made cancer killable.", [9, 7, 7, 9, 8, 8, 8, 8]),
            ("In a lab, an AI's drug picks helped immune cells kill tumour cells.", [7, 8, 9, 7, 6, 8, 7, 8]),
            ("AI just cured thyroid cancer.", [10, 9, 1, 8, 5, 9, 9, 3], "false: an in-vitro cell-line result, no patient has been treated"),
            ("Carl June's lab partnered with DeepMind to make CAR T work in solid tumours.", [7, 7, 7, 7, 6, 7, 6, 7]),
            ("A cell model trained on 564 million cells found a hidden switch.", [8, 7, 8, 8, 7, 6, 7, 7]),
            ("CAR T changed blood cancer; solid tumours have resisted it for a decade.", [7, 7, 6, 7, 6, 7, 6, 7], "'a decade' is not in today's sources; unverified framing"),
            ("The best drug here wasn't a cancer drug at all.", [8, 7, 6, 8, 8, 7, 8, 7], "not established: the report does not frame the compounds this way"),
            ("Everyone expects AI to discover drugs; this one found a way to raise a marker.", [7, 6, 8, 7, 7, 6, 6, 7]),
            ("This AI predicts how a cell changes before anyone touches it.", [8, 8, 8, 8, 7, 6, 8, 7]),
            ("It worked in a dish, and only in some cell lines.", [6, 8, 9, 6, 6, 6, 8, 7]),
            ("If this holds in animals, CAR T could reach more tumours.", [7, 7, 7, 7, 6, 8, 7, 7]),
        ]),
        "winner_reason": "Highest acceptable total (71/80). 'Unmask' is concrete and visual, and 'in a lab dish' fences the claim inside the first sentence, so the hook is honest about the stage. The 'cured' hook scored higher on scroll-stopping but is false and was rejected.",
        "topic_scores": topic([
            (9, "Released 1 Dec 2026, inside today's research window, with a new lab result."),
            (8, "Cancer and immunotherapy matter to a broad global audience, not only scientists."),
            (8, "An open cell model that pre-screens drugs for CAR T is a new combination."),
            (8, "Cancer carries weight; the honest lab framing keeps the emotion earned, not exploited."),
            (8, "How can a model make invisible cancer cells visible? The script answers it."),
            (7, "DeepMind with Carl June's CAR T group at Penn: real people with a long ambition."),
            (8, "Perturbation prediction, antigen density and CAR T killing explained in plain words."),
            (8, "Over a million virtual experiments; 564 million training cells; a measured lab result."),
            (7, "Primary report opened; only one Tier-2 pickup, which relays Google; not peer reviewed."),
            (8, "People share hopeful health science, especially when it is framed responsibly."),
            (7, "Cells, immune attack and screening are visual; no footage is needed to explain it."),
            (8, "The closing promise to separate lab wins from cures is a reason to follow."),
            (9, "Fits the creator's position: explaining what really happened beneath health headlines."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on an AI 'unmasking' cancer cells, an image that breaks the usual launch-news pattern."),
            2: ([1], "Bold but defensible: it says 'helped' and limits the claim to a lab dish in the same sentence."),
            3: ([4], "Authority comes from naming DeepMind and its model, CellGemma, as the source of the work."),
            4: ([4], "One specific, sourced number: over a million virtual experiments, from DeepMind's blog."),
            5: ([1, 3], "Unmask how, and why are they hidden? Sentence three names the problem; four and five resolve it."),
            6: ([4], "The protagonist is DeepMind's CellGemma, a named actor whose search drives the story."),
            7: ([4], "The ambition is to search a huge space of drugs virtually before any real cell is touched."),
            8: ([2, 3], "The difficulty: CAR T cells hunt one marker, and some tumour cells show too little of it to be caught."),
            9: ([3, 6], "Stakes: cells that hide escape the therapy, and nothing has reached patients yet."),
            10: ([4], "Mechanism: simulate experiments, then pick drugs predicted to raise the marker on tumour cells."),
            11: ([5], "Revelation: some of the picked drugs made thyroid cancer cells killable by CAR T cells."),
            12: ([5], "Verified result in the technical report: the marker rose and CAR T killing increased in some lines."),
            13: ([6], "Next milestone stated plainly: animal tests come next; no date or outcome is promised."),
            14: ([7, 8], "Payoff resolves 'unmask': not a cure, a shortcut to the right experiment."),
            15: ([9], "Earned follow: the viewer leaves with a three-word test for every AI-cancer headline, the creator's lens."),
        }),
        "gates": {
            "1": {"evidence": f"Launch coverage says 'AI model released'; this angle follows one lab result end to end and lands on {sc.q(8)}", "result": "PASS"},
            "2": {"evidence": f"The unmasking image is renewed by the problem {sc.q(3)} and then by the stage warning {sc.q(6)}", "result": "PASS"},
            "3": {"evidence": f"The lab result {sc.q(5)} comes before the next step {sc.q(6)}, so proof precedes prediction.", "result": "PASS"},
            "4": {"evidence": f"The hook promises an unmasking in a lab dish; {sc.q(7)} {sc.q(8)} tells viewers exactly what the AI achieved.", "result": "PASS"},
            "5": {"evidence": f"The close {sc.q(9)} hands viewers a reusable test for health headlines, which is the creator's distinctive value.", "result": "PASS"},
            "6": {"evidence": "Nine spoken sentences of varied length, fragments where a person would use them, no anchor phrases, CAR T explained the moment it appears.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (2, ["C5", "C6"], "historical fact", "2026-12-01", {"domain": "healthcare", "stage": "laboratory research"}),
            (3, ["C10", "C5"], "research finding", "2026-12-01", {"domain": "healthcare", "stage": "laboratory research"}),
            (4, ["C4", "C1", "C8"], "research finding", "2026-12-01", {"domain": "healthcare", "stage": "laboratory research"}),
            (5, ["C5", "C9"], "research finding", "2026-12-01", {"domain": "healthcare", "stage": "laboratory research"}),
            (6, ["C5"], "research finding", "2026-12-01", {"domain": "healthcare", "stage": "laboratory research"}),
        ]),
        "performance": perf(opening_expression="Slight lean in, eyebrows up, as if sharing a careful surprise.",
                            opening_energy="Medium, curious, never hyped.",
                            emotional_progression="Curiosity → clarity on CAR T → energy at the million experiments → measured pride at the lab result → seriousness at 'nothing has reached patients' → calm conviction at the close.",
                            emphasis=["unmask", "lab dish", "over a million", "killed more", "Nothing", "narrowed"],
                            pauses=["after 'in a lab dish'", "before 'Nothing has reached patients yet'", "after 'it narrowed the search'"],
                            closing_expression="Steady, small nod, no smile on 'cures'.",
                            closing_delivery="Slower, lower, sincere: a promise rather than a call to action."),
        "instagram": "Google DeepMind's new open model, CellGemma, ran over a million virtual experiments to find drugs that make thyroid cancer cells easier for CAR T immune cells to spot. In the lab, it worked in some cell lines. No patient has been treated. Lab win, not a cure.",
        "linkedin": "Google DeepMind released CellGemma on 1 Dec, an open model trained on more than 564 million single-cell profiles that predicts how cells respond to drugs, gene edits and immune signals. With University of Pennsylvania collaborators, it screened about 15,000 compounds virtually for ways to raise GPNMB, the marker a CAR T therapy targets, on thyroid cancer cells. In cell-line tests, pre-treatment increased CAR T killing, with effects varying by line. The stage matters: in vitro, not peer reviewed, no animal or human data. The interesting shift is from screening drugs in the lab to screening hypotheses in a model first.",
        "hashtags": ["#CellGemma", "#CARTcells", "#CancerResearch", "#AIinScience"],
        "limitations": ["Laboratory research only: thyroid cancer cell lines in vitro; only some picked compounds raised the marker, and extra killing showed in some lines only", "Technical report, not peer reviewed; benchmarks chosen by the authors",
                        "The only Tier-2 pickup (The Deep View) relays Google; no independent replication", "Exact blog publication time not printed; first external pickup 17:00 UTC 1 Dec"],
        "independence_note": "The Deep View (Tier 2) reported the launch but did not check the result; the University of Pennsylvania is a co-author, not an independent checker.",
        "future": {"proven": "In cell-line tests, drugs picked by CellGemma raised the GPNMB marker and increased CAR T killing in some thyroid cancer lines.",
                   "unsolved": "Whether the effect holds in animals or people, and whether the model's benchmark gains are independently replicated.",
                   "next_milestone": "Animal studies, independent replication and a peer-reviewed publication of the CellGemma report.",
                   "success_looks_like": "An independent lab reproducing the marker increase and the improved CAR T killing, then an animal study.",
                   "could_prevent": "Toxicity of the pretreatment drug, effects that vanish outside cell lines, or benchmarks that do not replicate."},
        "renewals": renewals(sc, [(3, "unexpected obstacle"), (4, "surprising number"), (5, "result that challenges expectations")]),
        "research_brief": brief_from_md("deepmind-cellgemma-car-t", "The creator separates real lab progress from cure headlines on every health story, which is rare and worth following."),
        "revision_log": [{"weakness": "First draft said 'found a cure path', which overstated a cell-line result", "change": "Opening limited to 'in a lab dish'; added 'Nothing has reached patients yet'"}],
    }


# ======================================================================================================== REEL 2 BNEF
def reel_2() -> dict:
    sc = Script("reel_2")
    return {
        "id": "reel_2", "kind": "reel", "rank": 2, "number": 2, "date": DATE,
        "version": "v1 (written to V9.1; 'BloombergNEF says' attribution on every figure)",
        "topic": "BloombergNEF: battery pack prices rose 5% in 2026, only the second rise since 2010",
        "event_date": "2026-12-01 (BNEF 2026 Battery Price Survey)",
        "evidence_file": "bnef-battery-prices-rise-2026.evidence.json", "series": "What Nobody Is Explaining",
        "freshness": {"development_type": "new announcement", "published_at": "2026-12-01T18:01:30Z",
                      "development": "BloombergNEF published its 2026 Battery Price Survey on 1 Dec 2026, reporting a 5% rise to $117/kWh; InsideEVs reported it at 23:02 UTC.",
                      "evidence": ["B1", "B7"]},
        "cover_text": "Batteries got MORE expensive?",
        "rate_wpm": 140, "clean": sc.clean,
        "annotated": annotate(sc, {1: "[Surprised]", 2: "[Authoritative]", 3: "[Emphasize]", 4: "[Curious]", 5: "[Increase energy]",
                                   6: "[Reflective]", 7: "[Subtle smile]", 8: "[Hold eye contact]"}),
        "hooks": hooks([
            ("Batteries just got more expensive, which almost never happens.", [9, 9, 9, 9, 8, 8, 9, 9]),
            ("$117: the battery price that broke a 15-year pattern.", [8, 7, 7, 8, 7, 6, 7, 8], "'15-year pattern' overstates: prices also rose in 2022"),
            ("BloombergNEF says battery prices rose 5% this year.", [7, 9, 9, 6, 6, 6, 9, 8]),
            ("Building enough grid batteries got so popular it pushed prices up.", [7, 7, 8, 8, 7, 6, 7, 8]),
            ("Cheaper batteries were supposed to be a law of nature. Not this year.", [8, 8, 7, 8, 7, 7, 8, 8]),
            ("For the first time since 2022, battery packs cost more.", [7, 8, 8, 7, 6, 6, 8, 7]),
            ("Your next EV or home battery just met a price surprise.", [8, 7, 6, 7, 6, 8, 8, 7], "implies consumer prices rose, which the survey does not measure"),
            ("The world built so much battery storage that it moved the global price.", [7, 7, 8, 8, 7, 6, 7, 8]),
            ("Researchers have tracked battery prices since 2010; this is only the second rise.", [6, 8, 9, 7, 5, 5, 6, 8]),
            ("In 2022 battery prices rose for the first time. Now it happened again.", [6, 7, 9, 7, 5, 5, 7, 8]),
            ("Battery success made batteries more expensive.", [8, 8, 6, 9, 8, 6, 9, 8], "oversimplifies: BNEF also cites policy changes and material costs"),
            ("Battery prices only go down. Except this year.", [8, 8, 7, 8, 7, 6, 9, 8]),
            ("Storage racks jumped 23%, and that dragged the whole market up.", [7, 7, 8, 8, 7, 5, 7, 8]),
            ("China still makes the cheapest packs, at $88.", [6, 8, 9, 6, 6, 5, 8, 6]),
            ("If prices fall again next year, this was only a blip.", [6, 8, 8, 6, 6, 5, 8, 7]),
        ]),
        "winner_reason": "Highest acceptable total (70/80). It states the surprise plainly, is fully defensible ('almost never' matches two rises since 2010), and sets up the 'why' that the payoff answers. A hook implying higher prices for consumers was rejected because the survey does not measure retail prices.",
        "topic_scores": topic([
            (9, "BNEF's survey was published 1 Dec 2026, inside the window."),
            (8, "Battery costs shape EV prices and clean power for audiences everywhere."),
            (8, "Only the second annual rise since 2010 breaks a long, well-known trend."),
            (6, "Prices are less emotional than people, but the surprise carries it."),
            (8, "Why would success raise prices? The script answers it in two lines."),
            (5, "No single hero; the ambition is the global build-out of storage."),
            (6, "Explains demand-driven price moves without getting into chemistry."),
            (9, "$117, 5%, 23% and $88, all from one primary survey."),
            (9, "BloombergNEF primary release opened; InsideEVs independently reported it."),
            (8, "A myth-busting number people repeat to friends who follow EVs."),
            (6, "Charts and battery footage work, but it is mostly a numbers story."),
            (7, "Tracking one important number over time is a clear reason to follow."),
            (8, "Fits the creator: the overlooked number behind the energy headlines."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on a reversal of something most viewers assume: batteries always get cheaper."),
            2: ([1], "Bold but defensible: 'almost never' is exactly two rises since tracking began in 2010."),
            3: ([2], "Authority: BloombergNEF, the industry's standard price survey, is named as the source."),
            4: ([2, 3], "Specific sourced numbers: a 5% rise to $117 per kilowatt-hour, the second rise since 2010."),
            5: ([1, 4], "Why did prices rise? The opening withholds the cause; the spoken 'Why?' then answers it."),
            6: ([2], "BloombergNEF's survey team is the protagonist that measured and explains the turn."),
            7: ([8], "The ambition behind the number: affordable EVs and home batteries."),
            8: ([5], "The difficulty: storage rack prices rose fastest, 23%, the most of any segment."),
            9: ([4, 5], "Conflict: booming demand and policy costs pushed against a long downward trend."),
            10: ([4], "Mechanism: stronger-than-expected storage demand plus policy changes added costs."),
            11: ([4], "Revelation: the rise came partly from demand beating expectations, not from a failing industry."),
            12: ([2, 3], "Verified result: BNEF's published survey figures, independently reported by InsideEVs."),
            13: ([6, 7], "Conditional future: BNEF expects a fall; 'if it's right' keeps it a forecast, not a fact."),
            14: ([8], "Payoff: which number to watch, and why it matters to what viewers pay."),
            15: ([8], "Earned follow: a practical lens on energy news, the kind of explanation viewers return for."),
        }),
        "gates": {
            "1": {"evidence": f"Coverage reports the rise; this angle explains the cause and ends on what to watch, {sc.q(8)}", "result": "PASS"},
            "2": {"evidence": f"The opening surprise is renewed by {sc.q(3)} and then by the 23% storage jump.", "result": "PASS"},
            "3": {"evidence": f"The measured survey figures come first, and only then the forecast {sc.q(6)}", "result": "PASS"},
            "4": {"evidence": f"The hook asks why prices rose; the ending {sc.q(8)} turns the answer into something useful.", "result": "PASS"},
            "5": {"evidence": "The close teaches viewers to read a price headline against the forecast, a reason to come back for the next number.", "result": "PASS"},
            "6": {"evidence": "Short spoken sentences with one natural question, numbers attributed to BloombergNEF, no anchor tone and no generic call to action.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (1, ["B1", "B2", "B7"], "official statistic", "2026-12-01"),
            (2, ["B1", "B7"], "official statistic", "2026-12-01"),
            (3, ["B2"], "official statistic", "2026-12-01"),
            (4, ["B9", "B7"], "official statistic", "2026-12-01"),
            (5, ["B10", "B3", "B7"], "official statistic", "2026-12-01"),
            (6, ["B6", "B7"], "forecast", "2026-12-01", {"domain": "finance", "finance_type": "projection"}),
            (8, ["B5", "B4"], "official statistic", "2026-12-01"),
        ]),
        "performance": perf(opening_expression="Genuine surprise: eyebrows up, a half-beat pause before speaking.",
                            opening_energy="Medium-high, conversational.",
                            emotional_progression="Surprise → authority on the numbers → amused curiosity at the twist → energy on the 23% → reflective on the forecast → serious on why it matters.",
                            emphasis=["more expensive", "5%", "second", "beat expectations", "23%", "blip", "number"],
                            pauses=["after 'The twist:'", "before 'If so'"],
                            closing_expression="Direct, calm, slight nod.",
                            closing_delivery="Even and confident, not salesy."),
        "instagram": "Battery packs got more expensive this year. BloombergNEF says prices rose 5% to $117/kWh, only the second rise since 2010. The cause? Booming demand for grid storage. BNEF expects prices to fall again next year.",
        "linkedin": "BloombergNEF's 2026 Battery Price Survey (1 Dec) reports that average pack prices rose 5% in real terms to $117/kWh, only the second annual increase since its tracking began in 2010. Stationary-storage rack prices rose 23% to $89/kWh as grid-storage demand surged, while China remained the cheapest region at $88/kWh. BNEF expects the increase to be short-lived, with prices declining again in 2027. Worth watching: when demand growth itself moves the global price, procurement timing starts to matter as much as chemistry.",
        "hashtags": ["#Batteries", "#EnergyStorage", "#EVs", "#BNEF"],
        "limitations": ["Figures are BNEF's survey averages (real terms); they are not retail or consumer prices", "The 2027 decline is BNEF's forecast, not an outcome",
                        "Publication time inferred from the release date and the InsideEVs report (23:02 UTC)"],
        "independence_note": "InsideEVs (Tier 2) independently reported the survey with a BNEF interview; the figures themselves come from BNEF.",
        "future": {"proven": "BNEF's survey measured a 5% rise to $117/kWh in 2026, only the second annual rise since 2010.",
                   "unsolved": "Whether the rise is a short blip driven by storage demand or the start of a longer plateau.",
                   "next_milestone": "BNEF's 2027 survey, which it expects to show prices falling again.",
                   "success_looks_like": "Prices back below the 2025 record low of $108/kWh as cell supply catches up with storage demand.",
                   "could_prevent": "Sustained storage demand, metal price spikes or trade barriers keeping regional prices high."},
        "renewals": renewals(sc, [(3, "surprising number"), (4, "turning point"), (5, "mechanism reveal")]),
        "research_brief": brief_from_md("bnef-battery-prices-rise-2026", "The creator tracks the numbers that quietly decide what EVs and clean power cost, and explains them in seconds."),
        "revision_log": [{"weakness": "Draft said 'your EV just got pricier', which the survey does not show", "change": "Rewritten as pack prices with BloombergNEF attribution; consumer framing removed"}],
    }


# ======================================================================================================== REEL 3 Greenlight
def reel_3() -> dict:
    sc = Script("reel_3")
    return {
        "id": "reel_3", "kind": "reel", "rank": 3, "number": 3, "date": DATE,
        "version": "v1 (written to V9.1; latency attributed to AWS; expert caveat included)",
        "topic": "AWS Greenlight: formal logic that checks every AI agent action before it runs (preview)",
        "event_date": "2026-12-01 (AWS What's New, 08:00 GMT)",
        "evidence_file": "aws-greenlight-formal-logic-agents.evidence.json", "series": "Beyond the AI Hype",
        "freshness": {"development_type": "new announcement", "published_at": "2026-12-01T08:00:00Z",
                      "development": "AWS announced the preview of Greenlight, an automated-reasoning guardrail for AI agents, on 1 Dec 2026 at 08:00 GMT; IEEE Spectrum and The Register reported it the same day.",
                      "evidence": ["G1", "G5", "G8"]},
        "cover_text": "Maths as an AI agent's babysitter",
        "rate_wpm": 140, "clean": sc.clean,
        "annotated": annotate(sc, {1: "[Subtle smile]", 2: "[Serious]", 3: "[Curious]", 4: "[Authoritative]", 5: "[Investigative]",
                                   6: "[Confident]", 7: "[Lower voice]", 8: "[Hold eye contact]"}),
        "hooks": hooks([
            ("AWS wants maths to babysit AI agents.", [9, 9, 9, 9, 9, 7, 9, 9]),
            ("Tens of milliseconds: the time maths needs to stop a rogue AI agent.", [8, 7, 6, 8, 7, 6, 7, 8], "'rogue' and 'stop' overstate a preview guardrail's proven effect"),
            ("AWS has used this maths for a decade; now it's watching AI agents.", [7, 7, 8, 7, 6, 6, 7, 8]),
            ("How do you stop an AI agent from spending your money?", [8, 9, 8, 8, 6, 8, 8, 8]),
            ("AI agents argue; logic doesn't.", [8, 7, 7, 8, 8, 6, 8, 8]),
            ("AWS just put formal logic between AI agents and your systems.", [7, 8, 8, 7, 6, 6, 7, 8]),
            ("AI agents can now spend money, so who checks them?", [8, 8, 8, 8, 6, 8, 8, 8]),
            ("AWS wants AI agents that can never break a rule.", [8, 8, 6, 8, 7, 7, 8, 7], "'never' overstates: an expert warns translation from English can fail"),
            ("Engineers turned plain-English rules into mathematical proofs for AI agents.", [7, 7, 8, 7, 7, 5, 6, 8]),
            ("Mathematical proof once checked chips and passwords. Now it checks AI agents.", [7, 7, 8, 7, 7, 5, 7, 8]),
            ("The safest AI agent might be the one that can't talk its way out.", [8, 7, 7, 8, 8, 6, 8, 8]),
            ("Everyone said agents need better prompts. AWS chose maths.", [8, 8, 7, 8, 7, 6, 8, 8]),
            ("Every action an AI agent takes now passes a logic test first.", [7, 8, 8, 7, 6, 6, 7, 8]),
            ("The weak spot isn't the maths; it's the English.", [8, 7, 8, 8, 8, 6, 8, 8]),
            ("If this works, AI agents get rules they cannot argue with.", [7, 8, 7, 7, 6, 6, 8, 8]),
        ]),
        "winner_reason": "Highest acceptable total (70/80). 'Babysit' makes an abstract service instantly visual and slightly funny, and it is defensible because Greenlight checks actions before they run. Two hooks claiming agents could 'never' break rules were rejected after the expert caveat.",
        "topic_scores": topic([
            (9, "Announced 1 Dec 2026 at 08:00 GMT, inside the window."),
            (7, "Anyone using AI tools that act on their behalf benefits from understanding guardrails."),
            (8, "Formal logic checking agent actions at runtime is new for mainstream cloud users."),
            (6, "Trust and money create mild tension; it is not an emotional story."),
            (8, "How can maths babysit an AI? The script explains the trick."),
            (6, "AWS's automated-reasoning team's decade-long bet is implied rather than personal."),
            (9, "Plain-English rule to formal logic to pre-execution check, explained in two lines."),
            (7, "$1,000 example cap and tens of milliseconds of overhead."),
            (8, "AWS primary opened; IEEE Spectrum and The Register independently reported it."),
            (7, "Useful to developers and managers deploying AI agents."),
            (6, "Rules, checks and blocked actions can be shown simply on screen."),
            (8, "Trustworthy AI is a recurring theme the creator can own."),
            (9, "Positions the creator beyond 'smarter AI' towards 'trustworthy AI'."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on an unexpected image, maths as a babysitter, instead of a product announcement."),
            2: ([1], "Bold but defensible: Greenlight does check agent actions with logic before they run."),
            3: ([4, 6], "Authority: AWS is named, and its use of this maths on its own cloud is stated."),
            4: ([4], "A concrete number in the example rule: never spend over $1,000 a month."),
            5: ([3], "The question 'what stops one from blowing your budget?' is answered over the next three lines."),
            6: ([4], "AWS's new Greenlight is the named protagonist acting on the problem."),
            7: ([5], "The ambition: check every single agent action against formal rules before it executes."),
            8: ([2], "The difficulty: agents can now spend money and change real systems, so mistakes cost."),
            9: ([2, 3], "Stakes made personal: an agent with access to your budget."),
            10: ([5], "Mechanism: turn an English rule into formal logic, then check each action before it runs."),
            11: ([6], "Revelation: this is not new maths; AWS already relies on it to check its own cloud."),
            12: ([4], "Verified achievement: Greenlight is now in preview, confirmed by AWS and independent reports."),
            13: ([8], "Conditional future: 'if that's right', the agent cannot talk its way past the rule."),
            14: ([8], "Payoff: the babysitter works only if the translation is right, resolving the opening image."),
            15: ([7, 8], "Earned follow: viewers learn where any AI guardrail can fail, the translation, a lens they can reuse."),
        }),
        "gates": {
            "1": {"evidence": f"Launch coverage lists features; this angle centres the weak spot, {sc.q(7)}", "result": "PASS"},
            "2": {"evidence": f"The babysitter image becomes a question, {sc.q(3)}, then a surprise, {sc.q(6)}", "result": "PASS"},
            "3": {"evidence": f"The verified preview and mechanism come first; the prediction {sc.q(8)} is conditional and last.", "result": "PASS"},
            "4": {"evidence": f"The hook promises maths babysitting agents; {sc.q(8)} states exactly when that promise holds.", "result": "PASS"},
            "5": {"evidence": "Viewers leave knowing the one place an AI guardrail can fail, a reason to trust the creator on future AI-safety stories.", "result": "PASS"},
            "6": {"evidence": "Eight spoken sentences with a natural question and a colloquial close; formal logic explained by example; no anchor tone.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (2, ["G6b", "G5", "G1"], "announcement", "2026-12-01"),
            (4, ["G1", "G6b", "G8"], "announcement", "2026-12-01"),
            (5, ["G2", "G5"], "announcement", "2026-12-01"),
            (6, ["G9", "G8"], "historical fact", "2026-12-01"),
            (7, ["G3", "G7"], "research finding", "2026-12-01"),
        ]),
        "performance": perf(opening_expression="A small, knowing smile on 'babysit'.",
                            opening_energy="Medium, light.",
                            emotional_progression="Playful → serious about real money → curious about the rule → investigative on the mechanism → caution at the catch → confident close.",
                            emphasis=["babysit", "spend money", "$1,000", "every action", "its own cloud", "right logic", "trustworthy"],
                            pauses=["after 'The catch:'", "before 'If that holds up'"],
                            closing_expression="Direct and level, eyebrows neutral.",
                            closing_delivery="Measured, sincere, slightly slower."),
        "instagram": "AWS launched Greenlight in preview: write a rule for your AI agent in plain English, like a $1,000 monthly spending cap, and it turns that into formal logic that checks every action before it runs. The catch: translating English into logic can go wrong.",
        "linkedin": "AWS announced Greenlight in preview on 1 Dec: rules for AI agents are drafted in plain English, translated into formal (temporal) logic and enforced outside the agent with deterministic checks on every tool call. AWS's Marc Brooker told IEEE Spectrum the checks add tens of milliseconds. The open question, raised by KIT's André Platzer, is the translation itself: there is no formal way to prove an English rule was captured correctly. For teams deploying agents with real permissions, the review of the translated rule becomes the critical human step.",
        "hashtags": ["#AIagents", "#AWS", "#FormalMethods", "#AISafety"],
        "limitations": ["Preview service; no independent performance measurements published", "The 'tens of milliseconds' overhead (AWS via IEEE Spectrum only) is not used in the script: a single outlet",
                        "Translation from English to logic can be wrong (André Platzer, KIT, via IEEE Spectrum)"],
        "independence_note": "IEEE Spectrum and The Register (Tier 2) reported the launch independently; IEEE Spectrum quoted an independent expert's caveat.",
        "future": {"proven": "Greenlight is in preview and checks agent tool calls against formal rules before they run.",
                   "unsolved": "Whether plain-English rules are translated correctly, and real-world overhead at scale.",
                   "next_milestone": "General availability and independent measurements of accuracy and latency.",
                   "success_looks_like": "Customers reporting blocked violations with negligible delay and no mistranslated rules.",
                   "could_prevent": "Mistranslated rules that block valid actions or allow invalid ones, or rules too complex to express."},
        "renewals": renewals(sc, [(3, "turning point"), (4, "surprising number"), (6, "result that challenges expectations"), (7, "unexpected obstacle")]),
        "research_brief": brief_from_md("aws-greenlight-formal-logic-agents", "The creator explains what makes AI trustworthy, not just more powerful, which few tech creators cover clearly."),
        "revision_log": [{"weakness": "Draft said agents could 'never' break a rule", "change": "Replaced with the translation caveat and a conditional future"},
                         {"weakness": "Latency claim had only one outlet (IEEE Spectrum)", "change": "Replaced with AWS's own decade of automated reasoning on its cloud"}],
    }


# ======================================================================================================== REEL 4 BridgeRNA
def reel_4() -> dict:
    sc = Script("reel_4")
    return {
        "id": "reel_4", "kind": "reel", "rank": 4, "number": 4, "date": DATE,
        "version": "v1 (written to V9.1; research-tool stage and unpublished paper stated)",
        "topic": "NASA's BridgeRNA: an open biology AI trained partly on space-biology data",
        "event_date": "2026-12-01 (NASA Science release)",
        "evidence_file": "nasa-bridgerna-foundation-model.evidence.json", "series": "Science Fiction Becoming Reality",
        "freshness": {"development_type": "new research", "published_at": "2026-12-01T20:00:48Z",
                      "development": "NASA released BridgeRNA, an open-source gene-expression foundation model, with its Hugging Face model card on 1 Dec 2026.",
                      "evidence": ["N1", "N5"]},
        "cover_text": "NASA's AI learned biology from space",
        "rate_wpm": 140, "clean": sc.clean,
        "annotated": annotate(sc, {1: "[Curious]", 2: "[Authoritative]", 3: "[Subtle smile]", 4: "[Emphasize]", 5: "[Increase energy]",
                                   6: "[Serious]", 7: "[Inspired] [Hold eye contact]"}),
        "hooks": hooks([
            ("NASA's new biology AI learned partly from space.", [9, 9, 9, 9, 9, 7, 9, 9]),
            ("Hide 70% of the data, and this NASA AI still gets close.", [8, 7, 8, 8, 7, 6, 7, 8]),
            ("NASA says its new AI beat a rival method on 21 of 32 cancer types.", [7, 8, 6, 7, 6, 7, 7, 7], "overstates: it beat at least one of two methods, not 'a rival' in general"),
            ("Predicting which genes switch on, even with most of the data missing.", [7, 7, 5, 8, 7, 5, 6, 8], "misdescribes the model: it estimates activity levels, not on/off switches"),
            ("A space agency just released a cancer-research AI.", [8, 9, 8, 8, 7, 7, 8, 8]),
            ("NASA released a free biology AI anyone can download.", [7, 9, 9, 6, 6, 6, 8, 7]),
            ("Experiments on the space station could help cancer research on Earth.", [7, 8, 7, 7, 6, 8, 7, 8]),
            ("NASA wants its space-biology data to work for every lab on Earth.", [6, 8, 7, 6, 6, 6, 7, 7]),
            ("NASA trained an AI on astronaut-era biology experiments.", [7, 7, 6, 7, 7, 6, 7, 7], "'astronaut-era' is vague and not how NASA describes the data"),
            ("Space biology has run for decades; now it trains an AI.", [6, 7, 7, 6, 6, 5, 7, 7]),
            ("The AI hid most of the answers from itself and still got close.", [7, 6, 6, 7, 7, 5, 6, 7], "misdescribes the test: researchers removed the data, not the model"),
            ("Space data was niche. It might now feed cancer research.", [6, 7, 7, 7, 6, 6, 7, 8]),
            ("This model reads which genes are on or off inside a cell.", [6, 8, 5, 6, 6, 5, 7, 7], "misdescribes the model: it works on samples and estimates activity levels"),
            ("Impressive results, but the paper isn't out yet.", [6, 8, 9, 6, 6, 5, 8, 7]),
            ("If outside labs confirm it, space could feed cancer research.", [7, 7, 7, 7, 6, 7, 7, 8]),
        ]),
        "winner_reason": "Highest acceptable total (70/80). The space-to-biology twist is unexpected and fully accurate ('partly'), and it sets up the payoff about space research feeding cancer research. A '21 of 32' hook was rejected because it misstated the comparison.",
        "topic_scores": topic([
            (9, "NASA released the model on 1 Dec 2026, inside the window."),
            (7, "Space and cancer research both reach broad global audiences."),
            (8, "A space agency releasing an open biology foundation model is unusual."),
            (6, "Cancer adds weight, but the model is an early research tool."),
            (8, "How does space data help biology? The script explains the link."),
            (6, "NASA's open-science ambition is clear, though no single person leads the story."),
            (7, "Gene expression and missing-data prediction explained in plain words."),
            (8, "70% hidden data, 21 of 32 cancer types; precise and sourced."),
            (8, "NASA primary and the Hugging Face model card opened; no independent check yet."),
            (7, "Space plus cancer is a shareable combination for curious viewers."),
            (7, "Space-station labs and gene maps give strong visuals."),
            (7, "Waiting for the paper gives a concrete reason to return."),
            (8, "Fits the creator: science fiction becoming real, with honest stage labels."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on an AI learning from space, a surprising pairing for a biology story."),
            2: ([1], "Bold but defensible: 'partly' matches NASA's description of its mixed training data."),
            3: ([4], "Authority: the result is attributed to NASA ('NASA says')."),
            4: ([4, 5], "Specific sourced numbers: 70% of data hidden; 21 of 32 cancer types; both rivals on 8."),
            5: ([1, 3], "How does space teach biology, and what is the clever part? Sentences four and five answer."),
            6: ([3], "The protagonist is NASA's model BridgeRNA, named in sentence three and followed to the end."),
            7: ([2], "The ambition: learn from experiments on how living cells change in spaceflight."),
            8: ([4], "The difficulty: predicting gene activity when most of the data is missing."),
            9: ([6], "Conflict: strong results but an unpublished paper and research-only status."),
            10: ([3, 4], "Mechanism: the model fills in missing measurements, tested by hiding 70% of the data."),
            11: ([4], "Revelation: even with 70% hidden, predictions still closely track real measurements, per NASA."),
            12: ([5], "Result as reported by NASA: better than one of two rival methods on 21 of 32 types, both on 8."),
            13: ([7], "Conditional future: 'if outside labs confirm it', orbit data could help cancer research."),
            14: ([7], "Payoff: answers why space matters, linking the opening to cancer research on Earth."),
            15: ([6, 7], "Earned follow: an honest stage label plus a concrete check (outside labs), the creator's way of reading science."),
        }),
        "gates": {
            "1": {"evidence": f"Coverage is sparse and technical; this angle leads on the space link and is honest about the stage, {sc.q(6)}", "result": "PASS"},
            "2": {"evidence": f"The space hook is renewed by {sc.q(3)} and by the surprising test result that follows.", "result": "PASS"},
            "3": {"evidence": f"Reported results come first; the prediction {sc.q(7)} is conditional and last.", "result": "PASS"},
            "4": {"evidence": f"The hook promises an AI that learned from space; {sc.q(7)} explains why that could matter on Earth.", "result": "PASS"},
            "5": {"evidence": "The ending names the check that would make this real, outside labs, so viewers learn how to judge the next science story.", "result": "PASS"},
            "6": {"evidence": "Seven spoken sentences, a plain mechanism, results attributed to NASA, no anchor tone or call to action.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (2, ["N4"], "announcement", "2026-12-01"),
            (3, ["N1", "N5"], "announcement", "2026-12-01"),
            (4, ["N2"], "research finding", "2026-12-01"),
            (5, ["N3"], "research finding", "2026-12-01", {"domain": "healthcare", "stage": "laboratory research"}),
            (6, ["N6", "N7"], "research finding", "2026-12-01", {"domain": "healthcare", "stage": "laboratory research"}),
            (7, ["N8"], "forecast", "2026-12-01", {"domain": "healthcare", "stage": "laboratory research"}),
        ]),
        "performance": perf(opening_expression="Curious half-smile, as if letting the viewer in on something odd.",
                            opening_energy="Medium, intrigued.",
                            emotional_progression="Curiosity → light amusement at 'free' → clarity on the mechanism → energy on the numbers → sober pause at the caveat → hopeful but careful close.",
                            emphasis=["space", "free", "70%", "21 of 32", "research tool", "confirm", "paper"],
                            pauses=["before 'But it's a research tool'", "after 'its paper isn't published yet'"],
                            closing_expression="Calm, interested, eye contact held.",
                            closing_delivery="Quiet confidence; slightly slower on 'what I'm waiting for'."),
        "instagram": "NASA released BridgeRNA, a free AI model that predicts which genes switch on or off inside cells, trained partly on its open space-biology data. Even with 70% of the data hidden, its predictions closely tracked real measurements. Research tool only; the paper isn't published yet.",
        "linkedin": "NASA released BridgeRNA on 1 Dec, an open-source gene-expression foundation model (45.6M parameters, about 15,000 genes) trained on its Open Science Data Repository of spaceflight experiments plus public NIH GEO data. NASA reports it kept close agreement with measured expression even with 70% of input data removed, and outperformed at least one of two comparison methods on 21 of 32 cancer types. It is labelled a research tool, not a diagnostic, and its manuscript is not yet published. A useful example of open space-science data compounding into tools for Earth-side biology.",
        "hashtags": ["#NASA", "#Genomics", "#OpenScience", "#SpaceBiology"],
        "limitations": ["Laboratory research tool, not a clinical diagnostic (model card)", "Manuscript not yet published; results are NASA's own",
                        "'Closely tracked' summarises a reported correlation of about 0.90; no independent replication", "No Tier-2 independent report found in the window"],
        "independence_note": "No independent (Tier 2) report found; the NASA release and the model card are primary sources from the same team.",
        "future": {"proven": "NASA released BridgeRNA openly and reports strong predictions with 70% of the data hidden.",
                   "unsolved": "Peer review, independent replication and whether it helps real cancer research.",
                   "next_milestone": "Publication of the BridgeRNA manuscript and first outside-lab uses.",
                   "success_looks_like": "Independent labs reproducing the results and using it to find gene patterns in tumours.",
                   "could_prevent": "Results that do not replicate, or data biases from small spaceflight sample sizes."},
        "renewals": renewals(sc, [(3, "turning point"), (4, "surprising number"), (6, "unexpected obstacle")]),
        "research_brief": brief_from_md("nasa-bridgerna-foundation-model", "The creator follows space science into everyday life and labels each result's stage honestly."),
        "revision_log": [{"weakness": "Draft said it 'beat rival methods on 21 of 32 cancers'", "change": "Corrected to 'at least one rival method' to match NASA's comparison"}],
    }


# ======================================================================================================== REEL 5 Ergo
def reel_5() -> dict:
    sc = Script("reel_5")
    return {
        "id": "reel_5", "kind": "reel", "rank": 5, "number": 5, "date": DATE,
        "version": "v1 (written to V9.1; speeds attributed to Amazon; independent index included)",
        "topic": "Amazon's Trainium3SR SRAM chip and open model Ergo: 2,200 tokens a second, by Amazon's figures",
        "event_date": "2026-12-01 (About Amazon, 17:45 UTC)",
        "evidence_file": "amazon-ergo-trainium3sr.evidence.json", "series": "The Global Technology Race",
        "freshness": {"development_type": "new announcement", "published_at": "2026-12-01T17:45:05Z",
                      "development": "Amazon released the open-weights model Ergo and unveiled the Trainium3SR SRAM decode chip on 1 Dec 2026; Wired and The Register reported it.",
                      "evidence": ["R1", "R6", "R9"]},
        "cover_text": "Amazon's AI chip skipped HBM",
        "rate_wpm": 140, "clean": sc.clean,
        "annotated": annotate(sc, {1: "[Curious]", 2: "[Investigative]", 3: "[Warm]", 4: "[Increase energy]", 5: "[Emphasize]",
                                   6: "[Serious]", 7: "[Confident]", 8: "[Subtle smile] [Hold eye contact]"}),
        "hooks": hooks([
            ("Amazon's new AI chip skips the usual memory.", [8, 8, 9, 9, 8, 6, 9, 9]),
            ("2,200 tokens a second: Amazon's new AI speed claim.", [8, 7, 8, 8, 6, 6, 7, 8]),
            ("Amazon says its open model now runs nearly five times faster.", [7, 8, 9, 7, 6, 6, 8, 8]),
            ("Serving a trillion-parameter model fast is brutally hard. Amazon tried a shortcut.", [7, 6, 8, 8, 7, 6, 6, 8]),
            ("Amazon's model is huge, but it only uses a fraction of itself at a time.", [7, 7, 8, 8, 7, 5, 7, 7]),
            ("Amazon released a trillion-parameter open model.", [7, 9, 9, 6, 5, 5, 8, 7]),
            ("Instant AI replies could be coming, if Amazon's numbers hold.", [7, 7, 7, 7, 6, 7, 7, 8]),
            ("Amazon wants the fastest open AI in the world.", [8, 8, 5, 7, 6, 6, 8, 6], "not claimed by Amazon; an independent index ranks Ergo below Kimi"),
            ("A new chip design trades memory size for raw speed.", [6, 7, 8, 7, 6, 4, 7, 8]),
            ("For years AI chips needed HBM. Amazon just skipped it.", [8, 8, 5, 8, 8, 6, 8, 8], "misleading: Groq and Cerebras chips already avoid HBM"),
            ("Amazon's biggest open model only uses 55 billion parameters per word.", [7, 7, 7, 8, 7, 5, 7, 7]),
            ("Amazon says it's top tier. An independent index says China's Kimi is ahead.", [8, 7, 8, 8, 7, 6, 6, 8]),
            ("The secret to faster AI replies might be smaller, faster memory.", [7, 7, 8, 8, 7, 5, 7, 8]),
            ("It's fast, but the chip is only in limited preview.", [6, 8, 9, 6, 5, 5, 8, 7]),
            ("If these speeds reach customers, AI replies could feel instant.", [7, 8, 7, 7, 6, 7, 8, 8]),
        ]),
        "winner_reason": "Highest acceptable total (66/80). It names a specific, verifiable design choice (no HBM), which is the real technical news and leads naturally to the mechanism. A 'fastest open AI' hook was rejected because an independent index ranks Ergo below Kimi.",
        "topic_scores": topic([
            (9, "Released 1 Dec 2026 at 17:45 UTC, inside the window."),
            (7, "Faster AI replies affect everyone who uses chatbots and agents."),
            (7, "An SRAM-only decode chip from a hyperscaler is a notable design choice."),
            (5, "A chip-and-model story is technical and only mildly emotional."),
            (8, "Why skip HBM? The answer leads straight into how decoding speed works."),
            (6, "Amazon's push to compete in chips and open models is a clear ambition."),
            (9, "SRAM vs HBM, mixture of experts and tokens per second, explained simply."),
            (9, "2,200 tokens per second, five times, 1.1 trillion and 55 billion parameters."),
            (7, "Amazon primary opened; Wired and The Register reported it; speeds are Amazon's own."),
            (6, "Developers share speed claims, but the audience is narrower."),
            (6, "Chip shots and live token counters can be visual, with editing."),
            (7, "Checking the independent numbers is a credible reason to return."),
            (8, "Fits the creator's global race series: US vs China open models."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on a surprising omission: an AI chip without the memory most AI chips use."),
            2: ([1], "Bold but defensible: The Register describes Trainium3SR as a decode chip that uses no HBM."),
            3: ([4], "Authority: the speed is explicitly attributed to Amazon ('Amazon says')."),
            4: ([4, 5], "Specific sourced numbers: 2,200 tokens a second, nearly five times normal speed."),
            5: ([1], "Why skip the usual memory? Sentence three answers: speed you can feel."),
            6: ([4], "The protagonist is Amazon, pairing its chip with its own open model, Ergo."),
            7: ([2], "The ambition: replace the industry's standard memory with faster on-chip memory."),
            8: ([2, 3], "The difficulty: making a model answer fast enough that users feel it."),
            9: ([6], "Conflict and stakes: company figures, a limited preview and a rival ranked higher by an index."),
            10: ([2], "Mechanism: fast on-chip memory instead of external HBM speeds up generating each token."),
            11: ([5], "Revelation: nearly five times Ergo's normal speed, by Amazon's numbers."),
            12: ([4], "Verified: Ergo's release and Amazon's published figures, reported by Wired and The Register."),
            13: ([7], "Conditional future: 'if Amazon's numbers hold', Ergo will feel fast; nothing is promised."),
            14: ([7, 8], "Payoff: speed is real only if Amazon's numbers hold, and quality is a separate race, which reframes the claim."),
            15: ([8], "Earned follow: a race framing the creator's series keeps tracking, earned by the caveats."),
        }),
        "gates": {
            "1": {"evidence": f"Coverage repeats Amazon's speed claim; this angle separates chip speed from model quality, {sc.q(8)}", "result": "PASS"},
            "2": {"evidence": f"The no-memory hook becomes a reason, {sc.q(3)}, then a number, {sc.q(5)}", "result": "PASS"},
            "3": {"evidence": f"Amazon's figures and the caveats come first; the judgement {sc.q(7)} is hedged and last.", "result": "PASS"},
            "4": {"evidence": f"The hook asks why skip memory; the ending {sc.q(7)} {sc.q(8)} says what that buys and what it doesn't.", "result": "PASS"},
            "5": {"evidence": "Viewers get a two-race lens on every AI launch, chip versus model, which the Global Technology Race series returns to.", "result": "PASS"},
            "6": {"evidence": "Eight spoken sentences, tokens framed by 'when a chatbot answers', numbers attributed, a short colloquial close, no anchor tone.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (1, ["R9", "R3"], "announcement", "2026-12-01"),
            (2, ["R3", "R9"], "announcement", "2026-12-01"),
            (4, ["R3", "R11", "R1", "R6"], "company-reported result", "2026-12-01"),
            (5, ["R3", "R11"], "company-reported result", "2026-12-01"),
            (6, ["R7", "R11"], "research finding", "2026-12-02"),
        ]),
        "performance": perf(opening_expression="Raised eyebrow, slight tilt: 'wait, without HBM?'",
                            opening_energy="Medium, inquisitive.",
                            emotional_progression="Curiosity → investigation of the trick → energy on the speed → emphasis on the 55 billion → sober caveats → confident conditional close.",
                            emphasis=["without HBM", "SRAM", "2,200", "five times", "55 billion", "Amazon's figures", "independent"],
                            pauses=["before 'The caveats:'", "after 'limited preview'"],
                            closing_expression="Neutral and direct, slight nod.",
                            closing_delivery="Even, matter-of-fact, no hype."),
        "instagram": "Amazon unveiled Trainium3SR, an AI chip that uses fast on-chip SRAM instead of HBM memory. Paired with Trainium3, Amazon says its open model Ergo hits 2,200 tokens a second. Those are Amazon's figures, the chip is in limited preview, and an independent index ranks Kimi higher.",
        "linkedin": "Amazon released Ergo on 1 Dec, an open-weights mixture-of-experts model with 1.1 trillion parameters and 55 billion active per token, and unveiled Trainium3SR, an SRAM-based decode accelerator that skips HBM. Amazon reports 2,200 output tokens per second on Trainium3SR, nearly five times standard speed; the chip is in limited preview with pricing to come. Artificial Analysis, per The Register, scores Ergo below Moonshot's Kimi K3.1 Pro. The design trend to watch: splitting prefill and decode across different memory architectures.",
        "hashtags": ["#AIchips", "#OpenSourceAI", "#AWS", "#Semiconductors"],
        "limitations": ["Speeds and benchmarks are Amazon's own figures", "Turbo mode (Trainium3SR) is in limited preview; pricing not announced", "'Five times' uses Amazon's own baseline; Artificial Analysis measured a lower standard speed than Amazon states",
                        "The independent index result comes via The Register, not opened directly at Artificial Analysis", "This is a model launch; ranked fifth for that reason"],
        "independence_note": "Wired and The Register (Tier 2) reported the launch; The Register cites the Artificial Analysis index, which ranks Kimi higher.",
        "future": {"proven": "Amazon released Ergo openly and announced Trainium3SR in limited preview.",
                   "unsolved": "Whether customers see 2,200 tokens per second and how Ergo performs on independent benchmarks.",
                   "next_milestone": "Trainium3SR pricing and broader availability; independent speed and quality results.",
                   "success_looks_like": "Independent measurements close to Amazon's speed figures at a competitive price.",
                   "could_prevent": "Limited supply, high pricing, or independent tests showing lower real-world speed."},
        "renewals": renewals(sc, [(3, "turning point"), (5, "surprising number"), (6, "contradiction")]),
        "research_brief": brief_from_md("amazon-ergo-trainium3sr", "The creator checks company speed claims against independent numbers in the US-China AI race."),
        "revision_log": [{"weakness": "Draft called Ergo 'the fastest open model'", "change": "Speeds attributed to Amazon; independent index ranking Kimi higher added"}],
    }


# ======================================================================================================== DOC 1 Kyber Galaxy
def doc_1() -> dict:
    sc = Script("doc_1")
    return {
        "id": "doc_1", "kind": "youtube", "number": 1, "date": DATE,
        "version": "v1 (written to V9.1; Musk claims attributed; FCC wording is 'applied', not 'approved')",
        "topic": "NVIDIA and SpaceX's Kyber Galaxy: is space a better place for AI computers?",
        "event_date": "2026-12-01 (NVIDIA GTC Washington, D.C.); background Jan-Nov 2026",
        "evidence_file": "kyber-galaxy-documentary.evidence.json", "series": "The Next Engineering Challenge",
        "freshness": {"development_type": "new announcement", "published_at": "2026-12-01T21:00:00Z",
                      "development": "NVIDIA unveiled Kyber Galaxy, a Vera Rubin system co-designed with SpaceX for orbital data centres, at GTC Washington, D.C. on 1 Dec 2026.",
                      "evidence": ["K1", "K9"],
                      "editorial_reason": "NVIDIA's 1 Dec announcement turns orbital data centres from a SpaceX filing into named hardware with a 2027 launch target, so the economics question is newly concrete today."},
        "titles": ["NVIDIA's Supercomputer for Space: Genius or Expensive Detour?", "Why NVIDIA and SpaceX Want AI Computers in Orbit",
                   "The Hard Part of Space Data Centres Isn't the Rocket"],
        "thumbnail_text": "AI COMPUTERS IN ORBIT?",
        "central_question": "Is space actually a better place for AI computers, or a very expensive detour?",
        "rate_wpm": 135, "clean": sc.clean,
        "performance": {"opening_expression": "Composed curiosity; a slight lean in on 'never meant to touch the ground'.",
                        "opening_energy": "Medium, documentary-calm.", "emotional_progression": "Wonder → explanation → seriousness at heat → scepticism at the money → fairness on the objection → steady verdict.",
                        "emphasis": ["in orbit, not on the ground", "one third", "photons", "heat", "70 kilowatts", "$51 billion", "one million", "no caught ship", "If"],
                        "pauses": ["after the central question", "before 'It's heat.'", "before 'So what is proven today?'"],
                        "pace": "About 135 words a minute; slower through the numbers and the verdict.",
                        "eye_contact": "Lens for questions and verdicts; free to glance at notes during numbers.",
                        "closing_expression": "Even, direct, a small nod.", "closing_delivery": "Unhurried and plain: evidence over renderings."},
        "annotated": annotate(sc, {1: "[Curious]", "So here is the real question.": "[Brief pause]", "Start with what was announced.": "[Authoritative]",
                                   "Why go to all that trouble?": "[Curious]", "SpaceX boss Elon Musk": "[Subtle smile]",
                                   "That brings us to the hard part": "[Serious]", "The space station's main cooling": "[Emphasize]",
                                   "Then comes the money.": "[Investigative]", "That's why SpaceX is part of this.": "[Pause]",
                                   "But no caught ship": "[Lower voice]", "The strongest objection is simple.": "[Reflective]",
                                   "So what is proven today?": "[Slow down]", "Until then, judge it": "[Hold eye contact]"}),
        "hooks": hooks([
            ("This week, NVIDIA unveiled a supercomputer designed to work in orbit, not on the ground.", [9, 8, 9, 9, 9, 7, 8, 9]),
            ("72 GPUs, one third the size, built for orbit.", [8, 7, 8, 8, 7, 5, 7, 8]),
            ("NVIDIA says the same AI rack now fits in a third of the space, for space.", [7, 6, 8, 7, 6, 5, 6, 8]),
            ("The hardest part of putting AI in orbit isn't the rocket. It's heat.", [8, 8, 9, 9, 8, 6, 8, 9]),
            ("Space is cold, so why is cooling computers there so hard?", [8, 8, 8, 9, 7, 6, 8, 8]),
            ("Starship reached orbit and was caught by its tower this year.", [6, 8, 9, 6, 5, 6, 7, 6]),
            ("Your next AI answer might be computed in orbit.", [8, 8, 5, 8, 7, 7, 8, 7], "'next answer' implies near-term reality; nothing has launched"),
            ("Elon Musk says space is the best place for AI computers.", [8, 8, 7, 7, 6, 6, 8, 7]),
            ("Engineers say radiators must get much lighter before orbit pays off.", [6, 7, 8, 7, 6, 5, 7, 8]),
            ("The space station sheds 70 kilowatts of heat. AI racks need far more.", [7, 7, 6, 8, 7, 5, 7, 8], "'far more' per rack is not sourced in today's register"),
            ("Space data centres cost three times more, by one estimate. NVIDIA is building one anyway.", [8, 7, 7, 8, 7, 6, 6, 8]),
            ("SpaceX says the cheapest AI compute will soon be in space. The maths says not yet.", [8, 7, 8, 8, 7, 6, 7, 9]),
            ("The trick to space computing: photons in, photons out.", [7, 7, 8, 8, 8, 5, 8, 8]),
            ("In orbit, a broken server may never be repaired.", [7, 8, 8, 7, 7, 6, 8, 8]),
            ("If launches get cheap enough, AI computing could start leaving Earth.", [7, 8, 8, 7, 6, 7, 8, 8]),
        ]),
        "winner_reason": "Highest acceptable total (68/80, tied with the heat hook). The opening image of a supercomputer never meant to touch the ground is concrete, fresh (yesterday's announcement) and leads straight to the central question; the heat hook is used as the chapter-three turn instead.",
        "topic_scores": topic([
            (9, "NVIDIA announced Kyber Galaxy on 1 Dec 2026, inside the window."),
            (8, "AI's energy appetite and space ambition reach a global audience."),
            (8, "Named orbital AI hardware with a launch target is genuinely new."),
            (7, "Ambition versus physics creates real tension and wonder."),
            (9, "Is space better or a detour? The documentary is built on that question."),
            (9, "NVIDIA, SpaceX and Musk's stated ambition drive the story."),
            (9, "Radiative cooling, radiation tolerance and launch economics explained."),
            (8, "72 GPUs, 70 kW, $51 billion vs $16 billion, one million satellites."),
            (8, "NVIDIA and FCC primaries opened; Space.com, IEEE Spectrum and Astronomy independent."),
            (8, "Space plus AI is highly shareable when the scepticism is fair."),
            (9, "Satellites, radiators, Starship and the space station are very visual."),
            (8, "Following the first launch gives a concrete reason to return."),
            (9, "The creator as engineering explainer who checks the numbers behind big claims."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on a supercomputer built for orbit rather than the ground, not on a product name."),
            2: ([2], "Bold but sourced: NVIDIA designed it with SpaceX to run inside satellites."),
            3: (["NVIDIA's Ian Buck called it", "In February, IEEE Spectrum reported"], "Authority from NVIDIA's own executive and an independent IEEE Spectrum cost estimate."),
            4: (["Kyber Galaxy connects 72", "A one-gigawatt satellite network"], "Specific numbers: 72 GPUs and 36 CPUs; $51 billion over five years."),
            5: (["Is space actually a better place"], "The central question is posed early and answered conditionally in the closing chapter."),
            6: ([2], "Protagonists: NVIDIA and SpaceX, with Kyber Galaxy as the machine at the centre."),
            7: (["He said the most economically compelling"], "The ambition stated in Musk's own words: space as the best place for compute."),
            8: (["That brings us to the hard part", "In the vacuum of space"], "The real engineering obstacle: shedding heat with no air."),
            9: (["So the business case leans heavily", "But no caught ship"], "Stakes: the economics depend on launch cost and full reuse, which is not yet proven."),
            10: (["To fit inside a rocket", "NVIDIA's answer is liquid cooling loops"], "Mechanisms: a single circuit board replaces cable cartridges; liquid loops feed deployable radiators."),
            11: (["It's heat.", "The space station's main cooling"], "Revelation: heat, not the rocket, is the hard part, made concrete by the station's 70 kW design capability."),
            12: (["In September, Starship reached orbit", "In November, the launch tower caught"], "Verified achievements: Starship's first orbit and first tower catch, both independently reported."),
            13: (["If Kyber Galaxy launches in 2027"], "Conditional future: 'if' it launches, runs for years and the numbers hold."),
            14: (["If Kyber Galaxy launches in 2027", "If radiators stay heavy"], "Payoff: answers the central question with both conditions, better place or detour."),
            15: (["Until then, judge it"], "Earned follow: viewers get the test for every space-computing claim, the launch and the numbers, not renderings."),
        }),
        "gates": {
            "1": {"evidence": f"Launch coverage repeated the press release; this documentary centres the heat and cost problems, as in {sc.q('So the business case leans heavily')}", "result": "PASS"},
            "2": {"evidence": f"Each chapter opens a new loop: {sc.q('Why go to all that trouble?')} then the heat turn, then {sc.q('Then comes the money.')} and the objection.", "result": "PASS"},
            "3": {"evidence": f"Starship's verified orbit and catch come before the closing prediction {sc.q('If Kyber Galaxy launches in 2027')}", "result": "PASS"},
            "4": {"evidence": f"The opening question (better place or detour?) is answered by the two final conditions, ending with {sc.q('If radiators stay heavy')}", "result": "PASS"},
            "5": {"evidence": f"The close {sc.q('Until then, judge it')} gives viewers a test for every orbital-computing claim, evidence over renderings.", "result": "PASS"},
            "6": {"evidence": "Documentary English with short sentences (none over 22 words), attributed claims, a fair objection chapter and no anchor phrases or generic calls to action.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (1, ["K1", "K9"], "announcement", "2026-12-01"),
            (2, ["K1", "K4", "K9"], "announcement", "2026-12-01"),
            ("Kyber Galaxy connects 72", ["K2", "K9"], "announcement", "2026-12-01"),
            ("NVIDIA says the space version", ["K3"], "company-reported result", "2026-12-01"),
            ("To fit inside a rocket", ["K6"], "company-reported result", "2026-12-01"),
            ("They used radiation-tolerant", ["K3", "K6"], "company-reported result", "2026-12-01"),
            ("The launch target is 2027", ["K4", "K5", "K9"], "forecast", "2026-12-01"),
            ("NVIDIA says these satellites", ["K13"], "announcement", "2026-12-01"),
            ("An orbital computer takes photons", ["K8"], "company-reported result", "2026-12-01"),
            ("He said the most economically compelling", ["K4", "K9"], "forecast", "2026-12-01"),
            ("The space station's main cooling", ["n35", "e34"], "historical fact", "2006-11-21"),
            ("It uses two sets", ["n35"], "historical fact", "2006-11-21"),
            ("NVIDIA's answer is liquid cooling loops", ["K7"], "announcement", "2026-12-01"),
            ("Each of those station panels", ["n35"], "historical fact", "2006-11-21"),
            ("In orbit, they could handle", ["K15", "K14"], "announcement", "2026-12-01"),
            ("NVIDIA's Ian Buck called it", ["K16"], "company-reported result", "2026-12-01"),
            ("Buck says orbit offers", ["K14"], "company-reported result", "2026-12-01"),
            ("A one-gigawatt satellite network", ["n37", "n36", "e35"], "forecast", "2026-02-26", {"domain": "finance", "finance_type": "projection"}),
            ("A comparable system on Earth", ["n37", "e35", "n36"], "forecast", "2026-02-26", {"domain": "finance", "finance_type": "projection"}),
            ("His current online calculator", ["n36"], "forecast", "2026-12-01", {"domain": "finance", "finance_type": "projection"}),
            ("In January, SpaceX applied", ["n32", "n34", "e28"], "announcement", "2026-01-30"),
            ("In September, Starship reached orbit", ["p1", "n26"], "demonstrated achievement", "2026-09-28"),
            ("In November, the launch tower caught", ["p3", "e21", "n26"], "demonstrated achievement", "2026-11-14"),
            ("But no caught ship has flown again", ["p4", "e21"], "demonstrated achievement", "2026-11-17"),
        ]),
        "chapters": [
            {"title": "A supercomputer built for orbit", "starts_with": "This week, NVIDIA unveiled",
             "recording_guidance": "Curious and composed; land the central question slowly and hold the lens.", "loop": "Is space a better place for AI computers, or a detour?"},
            {"title": "Why go to space? Power", "starts_with": "Why go to all that trouble?",
             "recording_guidance": "Lift the energy on 'photons in, photons out'; a slight smile at Musk's claim.", "loop": "If power is abundant, what is the catch?"},
            {"title": "The hard part: heat", "starts_with": "That brings us to the hard part",
             "recording_guidance": "Serious, explanatory; slow down on the 70 kilowatts and the radiator wings.", "loop": "Even if heat is solved, can it pay?"},
            {"title": "The money and the rocket", "starts_with": "Then comes the money.",
             "recording_guidance": "Investigative; separate the estimate, the filing and Starship's verified flights clearly.", "loop": "Will full reuse make the numbers work?"},
            {"title": "The objection and the verdict", "starts_with": "The strongest objection is simple.",
             "recording_guidance": "Fair and reflective through the objection; slow and direct for the proven and unproven lists.", "loop": "Watch the first launch in 2027."},
        ],
        "description": "NVIDIA unveiled Kyber Galaxy on 1 Dec 2026: a Vera Rubin system with 72 GPUs, redesigned with SpaceX to run inside satellites, with a 2027 launch target. Is space really a better place for AI computers? This documentary explains the power argument, the hard heat problem, the cost estimates and Starship's role, and separates what is proven from what is still a plan. Sources: NVIDIA press release and blog, Space.com, IEEE Spectrum, Astronomy magazine, the FCC, NASA and SpaceX.",
        "hashtags": ["#NVIDIA", "#SpaceX", "#DataCenters", "#AIinfrastructure", "#Starship"],
        "counterarguments": [{"objection": "Build more solar farms and data centres on Earth, where repairs are easy.",
                              "evidence": "Cost estimates (IEEE Spectrum, McCalip's calculator) still put orbit above Earth; the script states this and the repair problem."}],
        "limitations": ["Kyber Galaxy is a design and a 2027 target; nothing has flown", "Cost estimates come from one engineer's model; his current calculator shows a smaller gap than IEEE Spectrum reported",
                        "FCC approval NOT in the script: Space.com (25 Nov, quoting Chairman Carr) and TechRadar (30 Nov, 'approved parts of the application') report it, but the FCC order could not be opened (fcc.gov HTTP 403; no FCC document found by search), so the time-sensitive claim misses the verification gate. Before recording, open the FCC order; if confirmed, add after the January sentence: 'In late November, the FCC approved much of it, with conditions.'",
                        "Musk's and NVIDIA's statements are company claims, attributed as such", "Background evidence (Jan-Nov 2026) was opened on 1 Dec 2026 for the V9 backlog and re-used here"],
        "independence_note": "Space.com (Tier 2) independently reported the announcement; IEEE Spectrum and Astronomy magazine supply independent cost and heat analysis.",
        "future": {"proven": "A detailed design, a SpaceX partnership and a 2027 launch target; Starship has reached orbit and been caught by its tower.",
                   "unsolved": "Whether the system works in orbit at scale, survives radiation for years and costs less than ground data centres.",
                   "next_milestone": "Kyber Galaxy's first launch on SpaceX Starmind satellites, targeted for 2027.",
                   "success_looks_like": "A satellite running inference for years, with published costs approaching ground data centres.",
                   "could_prevent": "Heavy radiators, launch prices that stay high, or hardware lost to radiation and no repairs."},
        "renewals": renewals(sc, [("Why go to all that trouble?", "turning point"), ("SpaceX boss Elon Musk", "contradiction"),
                                  ("That brings us to the hard part", "unexpected obstacle"), ("The space station's main cooling", "surprising number"),
                                  ("NVIDIA's answer is liquid cooling loops", "mechanism reveal"), ("A one-gigawatt satellite network", "surprising number"),
                                  ("His current online calculator", "result that challenges expectations"), ("That's why SpaceX is part of this.", "turning point"),
                                  ("But no caught ship has flown again", "unexpected obstacle"), ("Why not build more solar farms", "contradiction"),
                                  ("NVIDIA's Ian Buck called it", "unexpected obstacle"), ("In orbit, they could handle", "meaningful consequence")]),
        "research_brief": {**brief_from_md("nvidia-spacex-kyber-galaxy-orbital-compute", "The creator checks the physics and the money behind the biggest technology ambitions, then follows them over time."),
                           "independently_verified": "Space.com reported the announcement; IEEE Spectrum and Astronomy magazine analysed heat and cost; the FCC notice confirms the January application."},
        "revision_log": [{"weakness": "Radiator-weight view, the filing's cost argument and the Starcloud/Google line each had a single source", "change": "Removed; replaced with NVIDIA primary statements and NASA's radiator panel size"},
                         {"weakness": "Draft said satellites run with 'no grid connection', which no source states", "change": "Replaced with NVIDIA's own wording: 100% solar powered"},
                         {"weakness": "Earlier backlog script said reuse made orbit twenty times cheaper", "change": "Dropped; only Starship's verified orbit, catch and the absence of reflight are used"}],
    }


# ======================================================================================================== DOC 2 AISI
def doc_2() -> dict:
    sc = Script("doc_2")
    return {
        "id": "doc_2", "kind": "youtube", "number": 2, "date": DATE,
        "version": "v1 (written to V9.1; opening shortened to a 4-word first clause; 'in consultation with' NCSC per AISI)",
        "topic": "The UK AI Security Institute's Zero Energy cyber range: solved by AI on its first use",
        "event_date": "2026-12-01 (AISI blog and technical report; NCSC blog)",
        "evidence_file": "aisi-zero-energy-cyber-range.evidence.json", "series": "What Nobody Is Explaining",
        "freshness": {"development_type": "new research", "published_at": "2026-12-01T19:01:44Z",
                      "development": "The UK AI Security Institute reported on 1 Dec 2026 that two OpenAI models solved Zero Energy, its hardest cyber range; The Register reported it at 23:38 UTC.",
                      "evidence": ["Z1", "Z7"],
                      "editorial_reason": "The AISI and NCSC published on 1 Dec, inside the window; it is the first government evaluation of AI breaking a hardened network with no planted route."},
        "titles": ["AI Cracked the UK's Hardest Hacking Test on Its First Use", "What Can Today's AI Actually Do to a Protected Network?",
                   "Five Months to Build, Solved on First Use: Inside Zero Energy"],
        "thumbnail_text": "5 MONTHS TO BUILD. SOLVED ON FIRST USE.",
        "central_question": "What can today's AI actually do to a protected network, and what should everyone else do about it?",
        "rate_wpm": 135, "clean": sc.clean,
        "performance": {"opening_expression": "Serious, still, eyebrows level: no alarm.",
                        "opening_energy": "Medium-low, controlled.", "emotional_progression": "Gravity → clear explanation → precision on results → surprise at behaviour → fairness on limits → measured urgency → calm verdict.",
                        "emphasis": ["first use", "no planted path", "all twelve", "five hours and eighteen minutes", "original", "switched off", "possible, perhaps likely", "floor, not a ceiling"],
                        "pauses": ["after the opening line", "before 'It was behaviour.'", "before 'So, what is proven?'"],
                        "pace": "About 135 words a minute; slower on numbers and on the limitations.",
                        "eye_contact": "Lens throughout; hold it on the NCSC's advice and on the final line.",
                        "closing_expression": "Calm, direct.", "closing_delivery": "Plain and quiet; a commitment, not a sign-off."},
        "annotated": annotate(sc, {1: "[Controlled intensity]", 3: "[Serious]", "First, what is a cyber range?": "[Authoritative]",
                                   "This range is called Zero Energy.": "[Investigative]", "Now the results.": "[Pause]",
                                   "The fastest solve took": "[Emphasize]", "But the finding the institute": "[Lower voice]",
                                   "Here is what the result does not show.": "[Serious]", "So why are experts worried anyway?": "[Controlled intensity]",
                                   "There's a fair objection.": "[Reflective]", "The NCSC's advice is blunt.": "[Confident]",
                                   "So, what is proven?": "[Slow down]", "So when the next headline": "[Hold eye contact]"}),
        "hooks": hooks([
            ("Five months to build, cracked by AI on its first use.", [9, 8, 9, 9, 8, 8, 8, 9]),
            ("Twelve runs, twelve break-ins: the UK's hardest AI hacking test fell.", [8, 7, 8, 8, 7, 7, 7, 8]),
            ("The UK's AI Security Institute says two models broke its hardest cyber range.", [7, 8, 9, 7, 6, 7, 7, 8]),
            ("The UK built a hacking test with no planted way in. AI found one anyway.", [8, 8, 8, 9, 8, 7, 7, 9]),
            ("Safeguards were off, and the result still alarmed the UK's cyber agency.", [7, 7, 8, 8, 7, 8, 7, 8]),
            ("Two AI models broke into a hardened fake company network, repeatedly.", [8, 8, 8, 8, 7, 7, 8, 8]),
            ("AI can now hack your company's network.", [10, 9, 2, 8, 5, 9, 9, 4], "false: a simulated network with safeguards off and no active defenders"),
            ("The UK spent five months building a test AI couldn't pass. It passed.", [8, 8, 7, 8, 7, 7, 8, 8]),
            ("Government researchers watched AI invent its own hacking tools.", [8, 8, 7, 8, 8, 8, 8, 8]),
            ("In April, AI beat an easy range. By December, it beat the hardest.", [8, 7, 8, 8, 7, 7, 7, 8]),
            ("The surprise wasn't the speed. It was the behaviour.", [8, 7, 8, 9, 8, 7, 8, 8]),
            ("Experts said this was years away. It took months.", [8, 8, 4, 8, 6, 7, 8, 7], "no source says 'years away'; unsupported contrast"),
            ("Given only a goal, the AI planned its own attack.", [8, 8, 8, 8, 7, 7, 8, 8]),
            ("Safeguards were off, so this isn't what a normal user gets.", [6, 8, 9, 6, 6, 6, 8, 7]),
            ("The UK expects similar abilities in open models during 2027.", [7, 8, 8, 7, 6, 8, 8, 8]),
        ]),
        "winner_reason": "Highest acceptable total (68/80). It compresses the story's central contrast, months of building versus one use, into eight spoken words and is exactly what AISI wrote. 'AI can now hack your company's network' scored higher on impact but is misleading and was rejected.",
        "topic_scores": topic([
            (9, "AISI and NCSC published on 1 Dec 2026, inside the window."),
            (9, "Every organisation and internet user depends on network security."),
            (9, "First government report of AI solving a hardened range with no planted route."),
            (8, "Real stakes for companies and governments create genuine tension."),
            (9, "What can AI actually do? The documentary answers with evidence and limits."),
            (7, "The institute's five-month effort and the labs' capability race drive it."),
            (8, "Cyber ranges, attack chains and safeguards explained for non-specialists."),
            (9, "Twelve of twelve, eleven, five hours eighteen minutes, fifty and 168 dollars."),
            (9, "AISI primary, NCSC primary and The Register opened."),
            (8, "Security professionals and the curious public share sober, sourced warnings."),
            (6, "Abstract network attacks need graphics to visualise."),
            (8, "Reading the evaluations, not the headlines, is a clear reason to follow."),
            (9, "The creator as the person who reads the primary reports behind AI-risk headlines."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on a stark contrast, five months versus first use, not on an institution's name."),
            2: ([1], "Bold but exact: AISI wrote that the range was solved the first time it was used."),
            3: ([2, "The institute designed it in consultation"], "Authority: the UK AI Security Institute reports it, and the NCSC was consulted on the design."),
            4: (["GPT-6.2 Astra solved the range in all twelve", "The fastest solve took"], "Specific sourced numbers: twelve of twelve runs; five hours eighteen minutes; fifty dollars."),
            5: ([3], "The central question is set early and answered in the closing proven/unproven section."),
            6: (["Two of them, GPT-6 Astra"], "Protagonists: two named OpenAI models, tested by a named institute."),
            7: (["It had stronger security controls", "The institute designed it in consultation"], "Ambition: the institute set out to build its hardest, most realistic range."),
            8: (["To reach it, it has to plan", "It had stronger security controls"], "The difficulty: multi-step planning against stronger controls with no planted path."),
            9: (["It wrote that it is possible", "Today, these models come with", "In open models, those can be stripped out."], "Stakes: possible compromise of some UK networks, and open models without safeguards in 2027."),
            10: (["Think of it as a fake company network", "The AI is given a goal, not instructions."], "Mechanism: a simulated company network attacked with only a goal, offline and safe."),
            11: (["According to the institute, both models", "It says it had not seen models"], "Revelation: original security research and self-built tools, never seen before by the institute."),
            12: (["GPT-6.2 Astra solved the range in all twelve"], "Verified result, published by AISI and independently reported by The Register."),
            13: (["The next milestone is a tougher version", "If those fall too"], "Conditional future: the next range and other labs, with 'if those fall too'."),
            14: (["Two AI models repeatedly broke"], "Payoff: answers the central question precisely, what AI did and under which conditions."),
            15: (["So when the next headline"], "Earned follow: viewers get a habit the creator models, checking what a test actually tested."),
        }),
        "gates": {
            "1": {"evidence": f"Coverage says 'AI hacks network'; this documentary dedicates a chapter to the limits, starting {sc.q('Here is what the result does not show.')}", "result": "PASS"},
            "2": {"evidence": f"Loops renew in every chapter: {sc.q("Zero Energy didn't.")} then the behaviour surprise, then {sc.q('So why are experts worried anyway?')}", "result": "PASS"},
            "3": {"evidence": f"The measured results and limitations come before the forecast {sc.q('If those fall too, the defence timeline gets shorter.')}", "result": "PASS"},
            "4": {"evidence": f"The opening asks what today's AI can actually do; the close answers it with {sc.q('Two AI models repeatedly broke')} and its limits.", "result": "PASS"},
            "5": {"evidence": f"The close {sc.q('So when the next headline')} hands viewers a habit for every AI-risk headline, a distinctive reason to return.", "result": "PASS"},
            "6": {"evidence": "Documentary English, sentences of 22 words or fewer, every result attributed to the institute, a fair objection and practical NCSC advice instead of the creator's opinion.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (1, ["Z6b", "Z6c", "Z7"], "research finding", "2026-12-01"),
            (2, ["Z1", "Z7"], "research finding", "2026-12-01"),
            ("Think of it as a fake company network", ["D6", "Z6"], "research finding", "2026-12-01"),
            ("The AI is given a goal, not instructions.", ["D7"], "research finding", "2026-12-01"),
            ("In April, the institute reported", ["D4"], "research finding", "2026-04-01"),
            ("That model was Anthropic's Claude Mythos Preview.", ["D4"], "research finding", "2026-04-01"),
            ("The Last Ones contained a deliberately planted", ["Z2"], "research finding", "2026-12-01"),
            ("It had stronger security controls", ["Z2"], "research finding", "2026-12-01"),
            ("The institute designed it in consultation", ["D8"], "research finding", "2026-12-01"),
            ("Three OpenAI models were tested.", ["Z3", "Z7"], "research finding", "2026-12-01"),
            ("Two of them, GPT-6 Astra", ["Z1", "Z7"], "research finding", "2026-12-01"),
            ("GPT-6.2 Astra solved the range in all twelve", ["Z3", "Z7"], "research finding", "2026-12-01"),
            ("GPT-6 Astra solved all eleven", ["Z3"], "research finding", "2026-12-01"),
            ("An earlier model, GPT-5.6 Sol", ["Z3"], "research finding", "2026-12-01"),
            ("The fastest solve took", ["Z4"], "research finding", "2026-12-01"),
            ("The median cost per solve", ["Z4"], "research finding", "2026-12-01"),
            ("According to the institute, both models", ["Z5", "Z7"], "research finding", "2026-12-01"),
            ("They formed and tested hypotheses", ["D5"], "research finding", "2026-12-01"),
            ("It says it had not seen models", ["Z5"], "research finding", "2026-12-01"),
            ("The models were tested with their cyber safeguards", ["Z8", "Z6"], "research finding", "2026-12-01"),
            ("There was no active security team", ["Z6"], "research finding", "2026-12-01"),
            ("The network was a simulation", ["Z6"], "research finding", "2026-12-01"),
            ("And a misconfiguration gave the models", ["Z6"], "research finding", "2026-12-01"),
            ("It wrote that it is possible", ["Z9"], "forecast", "2026-12-01"),
            ("It also expects similar capabilities", ["Z10"], "forecast", "2026-12-01"),
            ("But the NCSC also says", ["Z13"], "research finding", "2026-12-01"),
            ("Take anything off the internet", ["Z14"], "research finding", "2026-12-01"),
            ("Patch within hours", ["Z14"], "research finding", "2026-12-01"),
            ("Use passkeys or multi-factor", ["Z14"], "research finding", "2026-12-01"),
            ("The institute calls these results a floor", ["D1"], "research finding", "2026-12-01"),
            ("The next milestone is a tougher version", ["D2", "D3"], "forecast", "2026-12-01"),
            ("Today, these models come with", ["Z12", "Z8"], "research finding", "2026-12-01"),
            ("In open models, those can be stripped out.", ["Z12", "Z10"], "forecast", "2026-12-01"),
        ]),
        "chapters": [
            {"title": "Solved on its first use", "starts_with": "Five months to build",
             "recording_guidance": "Controlled intensity, no alarmism; pause before the central question.", "loop": "What can today's AI actually do to a protected network?"},
            {"title": "What a cyber range is", "starts_with": "First, what is a cyber range?",
             "recording_guidance": "Teacher mode: simple, visual, steady pace; mark the Claude Mythos history plainly.", "loop": "Zero Energy had no planted path. So how was it solved?"},
            {"title": "The results and the surprise", "starts_with": "Now the results.",
             "recording_guidance": "Precise on every number; lower the voice for the behaviour surprise.", "loop": "What doesn't this result show?"},
            {"title": "What it doesn't show", "starts_with": "Here is what the result does not show.",
             "recording_guidance": "Fair and serious; give each limitation its own beat.", "loop": "If it's only a lab test, why are experts worried?"},
            {"title": "Why it matters for defence", "starts_with": "So why are experts worried anyway?",
             "recording_guidance": "Measured urgency; attribute the advice to the NCSC; slow, direct close.", "loop": "The next range and other labs' models."},
        ],
        "description": "On 1 Dec 2026 the UK AI Security Institute reported that two OpenAI models, GPT-6 Astra and GPT-6.2 Astra, solved Zero Energy, its hardest cyber range, which took five months to build and was solved on its first use. This documentary explains what a cyber range is, what the models did, what the result does not show (safeguards off, no defenders, a simulated network) and why the UK's National Cyber Security Centre is concerned. Disclosure: this script was written with Claude, an Anthropic model, and mentions Anthropic's Claude Mythos Preview. Sources: AISI blog and technical report, NCSC blog, The Register.",
        "hashtags": ["#Cybersecurity", "#AISafety", "#AISI", "#NCSC", "#AI"],
        "counterarguments": [{"objection": "A lab test with safeguards off is not a real attack.",
                              "evidence": "AISI states the limits itself (safeguards off, no defenders, simulation, misconfiguration); the NCSC still assesses risk to some UK networks."}],
        "limitations": ["Simulated network, smaller and simpler than a real company; safeguards disabled; no active defenders", "A misconfiguration gave extra initial internal access (no credentials)",
                        "No independent re-run; The Register reported AISI's result", "NCSC's enterprise-network risk is an assessment, not a measured outcome",
                        "Disclosure: written with Claude (Anthropic); the script names Anthropic's Claude Mythos Preview, sourced to AISI's own April report"],
        "independence_note": "The Register (Tier 2) reported the result with caveats; NCSC is a government partner, not an independent checker.",
        "future": {"proven": "Two OpenAI models repeatedly solved a hardened simulated network with no planted route, with safeguards off and an unintended head start.",
                   "unsolved": "Performance against real defenders, with safeguards on, on real networks.",
                   "next_milestone": "The next Zero Energy version with stronger isolation, and tests of other labs' models.",
                   "success_looks_like": "Defenders using the same capabilities to find and fix weaknesses before attackers do.",
                   "could_prevent": "Open models with these abilities and no safeguards, or slow adoption by defenders."},
        "renewals": renewals(sc, [("First, what is a cyber range?", "turning point"), ("Zero Energy didn't.", "contradiction"), ("Now the results.", "turning point"),
                                  ("GPT-6.2 Astra solved the range in all twelve", "surprising number"), ("An earlier model, GPT-5.6 Sol", "result that challenges expectations"),
                                  ("But the finding the institute", "turning point"), ("It was behaviour.", "result that challenges expectations"),
                                  ("Here is what the result does not show.", "unexpected obstacle"), ("So why are experts worried anyway?", "turning point"),
                                  ("It wrote that it is possible", "meaningful consequence"), ("In open models, those can be stripped out.", "meaningful consequence"),
                                  ("A test that took five months", "contradiction")]),
        "research_brief": brief_from_md("aisi-zero-energy-cyber-range", "The creator reads the government evaluations behind AI-risk headlines and reports both the result and its limits."),
        "revision_log": [{"weakness": "Opening clause ran 15 words, over the 8-word limit", "change": "Rewritten: 'Five months to build, cracked by AI on its first use.'"},
                         {"weakness": "Said the range was designed 'with' the NCSC", "change": "Corrected to AISI's wording: 'in consultation with'"}],
    }


def evidence_for_doc_1() -> None:
    """doc_1 cites today's Kyber Galaxy register plus background entries opened on 1 Dec 2026 for the V9 backlog."""
    k = json.loads((PKG / "research" / "nvidia-spacex-kyber-galaxy-orbital-compute.evidence.json").read_text(encoding="utf-8"))
    bg_ids = ["e21", "e28", "e34", "e35", "n26", "n32", "n34", "n35", "n36", "n37", "p1", "p3", "p4"]
    bg = json.loads((PROJECT / "V9_Technology_Content" / "01_RESEARCH" / "youtube_01_elon_musk.evidence.json").read_text(encoding="utf-8"))
    bg = [{**e, "imported_from": "V9_Technology_Content/01_RESEARCH/youtube_01_elon_musk.evidence.json (background; opened 1 Dec 2026)"}
          for e in bg if e["id"] in bg_ids]
    assert len(bg) == len(bg_ids)
    (PKG / "research" / "kyber-galaxy-documentary.evidence.json").write_text(json.dumps(k + bg, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def package_json() -> dict:
    cand = []
    for f in ("candidates_A.json", "candidates_B.json"):
        p = PKG / "research" / f
        if p.exists():
            data = json.loads(p.read_text(encoding="utf-8"))
            cand += data if isinstance(data, list) else data.get("candidates", [])
    return {
        "date": DATE, "spec": "V9.1 (editorial/v9-policy.md)", "research_window": WINDOW,
        "recommended": "reel_1",
        "recommendation_reason": "CellGemma combines a fresh, primary-sourced lab result with high human stakes and a clear mechanism; the script frames the stage honestly, which builds the creator's credibility on health stories, and it has the strongest acceptable hook of the five.",
        "ranking": [{"rank": 1, "id": "reel_1", "why": "fresh primary research, high stakes, honest stage framing"},
                    {"rank": 2, "id": "reel_2", "why": "counterintuitive number from a top primary source, independently reported"},
                    {"rank": 3, "id": "reel_3", "why": "trust-in-AI angle with an independent expert caveat"},
                    {"rank": 4, "id": "reel_4", "why": "novel space-to-biology link, but no independent report yet"},
                    {"rank": 5, "id": "reel_5", "why": "a model launch with company-reported speeds; kept last per V9.1 domain balance"}],
        "documentaries": ["doc_1", "doc_2"],
        "dropped": [{"slug": "eu-bev-outsell-petrol-12-months", "reason": "only Tier-2 reports; Ember's primary report not found, so not verified to the gate"}],
        "candidate_pool_size": len(cand),
        "traction_file": "research/traction_and_timestamps.json",
        "traction_queries": {"reel_1": ["CellGemma"], "reel_2": ["BloombergNEF battery", "battery pack prices"], "reel_3": ["AWS Greenlight"],
                             "reel_4": ["BridgeRNA"], "reel_5": ["Amazon Ergo", "Trainium3SR"], "doc_1": ["Kyber Galaxy"],
                             "doc_2": ["Zero Energy AISI", "GPT-6 Astra"]},
        "traction_note": "Observed public traction (Hacker News, 2 Dec): Amazon Ergo 1,484 points / 595 comments; CellGemma 245 / 71; others under 10 or none. Reddit and X engagement UNKNOWN. Ergo is ranked fifth despite the most traction because its numbers are Amazon's own and its audience is developers; traction is evidence of interest, not a ranking rule.",
        "notes": "Candidate pools: research/candidates_A.json and candidates_B.json. Scores are editorial judgements, not predictions.",
    }


def main() -> int:
    evidence_for_doc_1()
    out = PKG / "content"
    out.mkdir(exist_ok=True)
    ts = json.loads((PKG / "research" / "traction_and_timestamps.json").read_text(encoding="utf-8"))["stories"]
    for fn in (reel_1, reel_2, reel_3, reel_4, reel_5, doc_1, doc_2):
        d = fn()
        assert d["freshness"]["published_at"] == ts[d["id"]]["published_at"], d["id"]
        d["freshness"]["timestamp_source"] = ts[d["id"]]["timestamp_source"]
        (out / f"{d['id']}.json").write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (PKG / "package.json").write_text(json.dumps(package_json(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("content written:", sorted(p.name for p in out.glob("*.json")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
