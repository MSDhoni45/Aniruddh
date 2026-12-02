#!/usr/bin/env python3
"""Build the 2 Dec 2026 V9.1 daily package (run 2026-12-02-scheduled-153816, the isolated end-to-end test of the scheduled
prompt) from the final scripts in scripts/ and the evidence registers in research/. Kept in the package as the durable record
of the editorial decisions: hooks and scores, the 15-rule and 6-gate mapping, claims mapped to evidence ids, captions, chapters.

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
WINDOW = {"start_utc": "2026-12-01T10:08:16Z", "end_utc": "2026-12-02T10:08:16Z",
          "start_ist": "2026-12-01 15:38 IST", "end_ist": "2026-12-02 15:38 IST", "run_id": "2026-12-02-scheduled-153816"}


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




# ======================================================================================================== REEL 1 Canada NEXCOL
def reel_1() -> dict:
    sc = Script("reel_1")
    return {
        "id": "reel_1", "kind": "reel", "rank": 1, "number": 1, "date": DATE,
        "version": "v2 (fact-check: Canada has not attributed NEXCOL itself to AI; hook now says the breach was found while investigating AI-assisted attacks)",
        "topic": "Canada's NEXCOL export-permit breach: around 125,000 files taken, discovered while Canada investigated cyber activity that appears to use AI-enabled tools",
        "event_date": "2026-11-25 (breach discovered); figures disclosed 2026-12-01",
        "evidence_file": "canada-nexcol-ai-enabled-breach.evidence.json", "series": "Beyond the AI Hype",
        "freshness": {"development_type": "newly published independent reporting", "published_at": "2026-12-01T19:53:00Z",
                      "development": "On 1 Dec 2026 the scale of the NEXCOL breach was reported (around 125,000 files; about 4,600 people and organisations affected per BNN Bloomberg and Al Jazeera); Engadget at 19:53 UTC, then BNN Bloomberg and Al Jazeera.",
                      "evidence": ["nexcol-1", "nexcol-2", "nexcol-3"]},
        "cover_text": "125,000 files. An AI-era breach?",
        "rate_wpm": 140, "clean": sc.clean,
        "annotated": annotate(sc, {1: "[Serious]", 2: "[Lower voice]", 3: "[Investigative]", 4: "[Emphasize]", 5: "[Curious]",
                                   6: "[Authoritative]", 7: "[Slow down]", 8: "[Hold eye contact]"}),
        "hooks": hooks([
            ("Hackers took around 125,000 government files, found while Canada investigated AI-assisted attacks.", [9, 8, 8, 9, 8, 8, 8, 9]),
            ("125,000 files, 4,600 victims, one permit system.", [7, 6, 8, 7, 6, 6, 6, 7]),
            ("Canada's cyber centre says AI tools can now chain every stage of an attack.", [7, 8, 8, 7, 6, 6, 7, 8]),
            ("Defending a government system is hard. Defending it against software that never tires is harder.", [7, 7, 7, 8, 7, 7, 6, 8]),
            ("The attack was on a permit office, but the files were about weapons exports.", [7, 7, 8, 8, 7, 6, 7, 7]),
            ("AI hacked Canada.", [10, 8, 2, 8, 5, 8, 9, 4], "false: AI involvement is the government's assessment ('appears'); no forensics published"),
            ("Around 4,600 people and companies just learned their export files were stolen.", [8, 8, 8, 7, 6, 8, 8, 7]),
            ("Somebody automated a break-in at a national government.", [8, 7, 6, 8, 7, 6, 8, 7], "the attacker and the degree of automation are not established"),
            ("A government now says AI tools appear to be behind a real breach.", [7, 8, 8, 7, 7, 6, 7, 8]),
            ("Hacking used to need a patient human team.", [7, 7, 6, 7, 6, 6, 8, 7], "historical generalisation not sourced in today's register"),
            ("The scariest part of this hack isn't the files. It's the speed.", [8, 8, 6, 8, 7, 7, 8, 8], "speed of this specific attack is not documented"),
            ("Experts warned AI would supercharge hacking. Canada says it may have started.", [8, 8, 7, 8, 7, 7, 8, 8]),
            ("These tools link, automate and repeat each step of an attack.", [6, 8, 9, 6, 6, 5, 7, 8]),
            ("No one has shown the forensic proof yet.", [5, 8, 9, 6, 5, 5, 8, 7]),
            ("If attackers run at machine speed, defenders have to as well.", [7, 8, 7, 7, 6, 6, 8, 8]),
        ]),
        "winner_reason": "Highest acceptable total (67/80). It gives the concrete scale and the AI context in thirteen words without claiming that AI caused this breach: the minister says it was found while responding to activity that appears to use AI-enabled tools. 'AI hacked Canada' was more scroll-stopping but is not established and was rejected.",
        "topic_scores": topic([
            (9, "The breach figures were disclosed on 1 Dec 2026, inside the research window."),
            (8, "Anyone whose data sits in a government system has a stake in AI-assisted attacks."),
            (8, "A national government publicly linking a real breach to AI-enabled tools is rare."),
            (7, "Stolen files about weapons exports carry real weight without needing drama."),
            (8, "How does AI change an attack? The script answers with the cyber centre's own description."),
            (6, "The protagonists are defenders and an unnamed attacker, so the human angle is thinner."),
            (7, "Explains chaining and automating attack stages in plain words, without jargon."),
            (8, "Around 125,000 files reported by three independent outlets; the discovery date from the minister."),
            (8, "Government primary statement opened; Engadget, BNN Bloomberg and Al Jazeera opened independently."),
            (8, "Security stories with a clear AI twist are widely shared among professionals."),
            (6, "Mostly abstract; works with simple graphics of linked attack steps."),
            (8, "The creator separates what AI did from what is suspected, a reason to follow."),
            (9, "Squarely the creator's lens: the real story beneath an AI headline."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on stolen government files and an AI-era investigation, not on a ministry press statement."),
            2: ([1], "Bold but defensible: it links the discovery to the AI-assisted activity, exactly as the minister did, not the breach itself."),
            3: ([6], "Authority comes from the Government of Canada's own statement on how these AI-enabled tools work."),
            4: ([1, 4], "Specific numbers: around 125,000 files, independently reported, and the 25 November discovery date."),
            5: ([2, 5], "Why does the target matter, and why does AI matter? Both questions are answered within two lines."),
            6: ([6, 8], "The protagonists are Canada's government defenders, facing an unnamed attacker and new AI-enabled tools."),
            7: ([8], "The defenders' ambition is to keep pace with attacks that software can now repeat at scale."),
            8: ([6], "The challenge: tools that link and repeat attack stages across many targets at once."),
            9: ([3], "Stakes: the breached system handles permits for exporting military and strategic goods."),
            10: ([6], "Mechanism: AI-enabled tools chain, automate and repeat the stages of an attack."),
            11: ([2, 3], "Revelation: the target was not a random database but the export-permit system itself."),
            12: ([1, 4], "Verified facts: the breach scale from three independent outlets and the discovery date from the minister."),
            13: ([7, 8], "Conditional future: 'may' keeps the shift to software-speed attacks a possibility, not a claim."),
            14: ([8], "Payoff answers 'why does AI matter': the race is now against software, not only people."),
            15: ([7, 8], "Earned follow: the viewer learns to separate a suspected AI attack from a proven one."),
        }),
        "gates": {
            "1": {"evidence": f"Coverage reported the file count; this angle explains why AI tooling changes defence, ending on {sc.q(8)}", "result": "PASS"},
            "2": {"evidence": f"The opening suspicion is renewed by {sc.q(2)} and by the spoken question {sc.q(5)}", "result": "PASS"},
            "3": {"evidence": f"The verified scale comes first; the forward-looking line {sc.q(8)} follows the stated limit {sc.q(7)}", "result": "PASS"},
            "4": {"evidence": f"The hook asks whether AI helped; the close {sc.q(8)} answers what that would mean, with the evidence gap stated.", "result": "PASS"},
            "5": {"evidence": "The script models the creator's habit of separating suspicion from proof, which viewers can reuse on every AI-hacking headline.", "result": "PASS"},
            "6": {"evidence": "Eight spoken sentences of varied length, one natural question, no anchor phrasing, no political framing and no generic call to action.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (1, ["nexcol-1", "nexcol-2", "nexcol-3", "nexcol-8", "nexcol-11"], "official statistic", "2026-12-01", {"domain": "security"}),
            (3, ["nexcol-10", "nexcol-11", "nexcol-1", "nexcol-5"], "historical fact", "2026-12-01"),
            (4, ["nexcol-11", "nexcol-8", "nexcol-4"], "historical fact", "2026-11-25"),
            (6, ["nexcol-7", "nexcol-6"], "official statistic", "2026-11-30"),
            (7, ["nexcol-6", "nexcol-1"], "official statistic", "2026-12-01"),
        ]),
        "performance": perf(opening_expression="Still, serious face; no smile; a slight lean toward the lens.",
                            opening_energy="Low-medium, controlled; let the number carry it.",
                            emotional_progression="Concern → sharper focus on the target → curiosity at the question → authority on the mechanism → restraint at 'no forensic evidence' → quiet conviction at the close.",
                            emphasis=["125,000", "AI-assisted", "not a random", "twenty-fifth", "link, automate and repeat", "yet", "software"],
                            pauses=["after the first sentence", "before 'Why does AI matter here?'", "before the last line"],
                            closing_expression="Direct, level, a small nod.",
                            closing_delivery="Slower and lower; a fact, not a scare."),
        "instagram": "Around 125,000 files were taken from NEXCOL, the system Canada uses for permits to export military and strategic goods. The breach was discovered on 25 November, while Canada was responding to cyber activity that appears to use AI-enabled tools. The government says such tools can link, automate and repeat attack steps across many targets. It has not said AI was used in this breach, and no forensics are public.",
        "linkedin": "Canada disclosed on 1 Dec that attackers obtained around 125,000 files from NEXCOL, its export-permit system for military and strategic goods; BNN Bloomberg and Al Jazeera report that about 4,600 individuals and organisations were affected and contacted. The breach was discovered on 25 Nov and the system was back online on 28 Nov. The minister says it was found while responding to government-network activity that appears to use AI-enabled tools; the government describes such tools as linking, automating and repeating attack stages across many targets. Canada has not said AI was used in the NEXCOL breach itself, and attribution and forensics are not public. For security teams the practical question is response time when reconnaissance and exploitation can be automated.",
        "hashtags": ["#CyberSecurity", "#AIsecurity", "#DataBreach", "#Canada"],
        "limitations": ["Canada has not attributed the NEXCOL breach itself to AI: the minister says it was found while responding to activity that appears to use AI-enabled tools; the OCIO statement does not mention NEXCOL", "About 4,600 affected people and organisations is reported by BNN Bloomberg and Al Jazeera only (Tier 2); kept out of the script, attributed in the LinkedIn caption", "AI involvement is the government's assessment ('appears to'); no technical forensics or attribution published",
                        "File count is reported as 'at least', 'about' or 'as many as' 125,000 by different outlets; the script says 'around'",
                        "The 30 Nov Treasury Board statement predates the window; the in-window development is the 1 Dec disclosure of scale",
                        "Contents of the stolen files have not been disclosed"],
        "independence_note": "Engadget, BNN Bloomberg and Al Jazeera independently reported the figures; all relay the government's disclosure, and none had independent forensic access.",
        "future": {"proven": "A breach of NEXCOL, discovered 25 Nov and restored 28 Nov, with around 125,000 files taken (about 4,600 affected, per BNN Bloomberg and Al Jazeera).",
                   "unsolved": "Who did it, and whether AI tools were used in this breach at all.",
                   "next_milestone": "A technical advisory from the Canadian Centre for Cyber Security, attribution, or further notifications.",
                   "success_looks_like": "Published forensics that show the attack chain, so other defenders can block it.",
                   "could_prevent": "Classified findings that are never published, or an attribution without technical detail."},
        "renewals": renewals(sc, [(2, "unexpected obstacle"), (5, "turning point"), (7, "result that challenges expectations")]),
        "research_brief": brief_from_md("canada-nexcol-ai-enabled-breach", "The creator separates what AI actually did from what is suspected, on every security story."),
        "revision_log": [{"weakness": "First draft said NEXCOL 'approves' exports, which overstated what the system does", "change": "Rewritten as 'Canada's permit system for exporting military and strategic goods'"},
                         {"weakness": "A line claimed AI makes attacks 'faster than a human team'; not in the sources", "change": "Removed; the cyber centre's own wording is used instead"}],
    }


# ======================================================================================================== REEL 2 Lucid Gravity
def reel_2() -> dict:
    sc = Script("reel_2")
    return {
        "id": "reel_2", "kind": "reel", "rank": 2, "number": 2, "date": DATE,
        "version": "v1 (written to V9.1; record attributed to Lucid; low average speed stated)",
        "topic": "Lucid Gravity drives 1,002.98 km without a charging stop, a Guinness World Records title for an electric SUV",
        "event_date": "2026-11-21 to 2026-11-23 (drive); announced 2026-12-01",
        "evidence_file": "lucid-gravity-1002km-suv-record.evidence.json", "series": "How They Actually Did It",
        "freshness": {"development_type": "new announcement", "published_at": "2026-12-01T20:46:00Z",
                      "development": "Lucid announced the Guinness World Records title for the longest journey by an electric SUV on a single charge on 1 Dec 2026 (PR Newswire, 20:46 UTC); Electrek reported it at 22:21 UTC.",
                      "evidence": ["lucid-1", "lucid-7", "lucid-8"]},
        "cover_text": "1,000 km. One charge. The catch?",
        "rate_wpm": 140, "clean": sc.clean,
        "annotated": annotate(sc, {1: "[Surprised]", 2: "[Authoritative]", 3: "[Curious]", 4: "[Subtle smile]", 5: "[Emphasize]",
                                   6: "[Warm]", 7: "[Investigative]", 8: "[Hold eye contact]"}),
        "hooks": hooks([
            ("An electric SUV, over a thousand kilometres, and not one charging stop.", [9, 9, 9, 8, 7, 8, 9, 9]),
            ("1,002.98 kilometres on one battery, in an SUV.", [8, 7, 9, 7, 6, 6, 6, 8]),
            ("Lucid says Guinness has certified its Gravity for a thousand-kilometre drive on one charge.", [7, 8, 8, 7, 6, 6, 7, 8]),
            ("Driving a seven-seat SUV a thousand kilometres on one charge is an engineering stunt.", [7, 7, 6, 7, 6, 6, 7, 7], "seat count not in today's register"),
            ("The record-breaking EV drove slower than city traffic.", [8, 8, 6, 9, 8, 7, 8, 9], "'slower than city traffic' is not sourced"),
            ("Lucid's Gravity just beat the electric SUV distance record by 67 kilometres.", [7, 8, 9, 7, 6, 6, 7, 8]),
            ("Range anxiety just got a new headline number.", [7, 7, 7, 7, 6, 8, 8, 7]),
            ("Two drivers, 27 hours at the wheel, and no charger.", [8, 7, 6, 8, 7, 7, 8, 7], "number of drivers not verified"),
            ("The trick to extreme EV range isn't the battery. It's the speed.", [8, 8, 7, 8, 7, 6, 8, 9]),
            ("The old electric SUV record was 935 kilometres.", [5, 8, 9, 5, 5, 5, 7, 7]),
            ("The car that went furthest did it by going slowest.", [8, 7, 7, 9, 8, 6, 8, 9]),
            ("Your EV could do a thousand kilometres too.", [8, 8, 3, 7, 5, 8, 8, 4], "misleading: the record needed 38.5 km/h average speed"),
            ("How do you stretch one charge past a thousand kilometres?", [7, 8, 8, 8, 6, 6, 8, 8]),
            ("The rated range is 739 kilometres; the record is far beyond it.", [6, 8, 9, 7, 6, 6, 7, 8]),
            ("Records like this tell you the ceiling, not your commute.", [6, 8, 8, 6, 6, 7, 8, 8]),
        ]),
        "winner_reason": "Highest acceptable total (68/80). It is concrete, true as stated and sets up the 'how' the script answers. 'Your EV could do it too' was rejected as misleading; the 'slowest' hooks became the middle reveal instead.",
        "topic_scores": topic([
            (8, "The record was announced on 1 Dec 2026, inside the window; the drive itself was 21-23 Nov."),
            (8, "Range is the question every EV buyer asks, worldwide."),
            (7, "A new category record, though distance stunts are a familiar format."),
            (7, "Records carry a sense of achievement and a little playfulness."),
            (9, "How do you go a thousand kilometres? The script answers it in two lines."),
            (6, "Lucid's team is the protagonist; no individual is central."),
            (7, "Explains why slow, steady driving stretches range, without jargon."),
            (8, "1,002.98 km, 38.5 km/h average and a 739 km rated range, from the primary release."),
            (7, "Lucid's release opened; Electrek reports it; the Guinness page was not opened."),
            (8, "Easy to share with anyone who argues about EV range."),
            (8, "Mountains to the Atlantic coast is a very visual route."),
            (8, "Teaches viewers to read record claims against real use, a reason to follow."),
            (8, "Fits the creator: what a headline number actually means."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on a thousand kilometres without charging, which breaks the usual range-anxiety story."),
            2: ([1], "Bold but true: the release reports 1,002.98 km without a charging stop."),
            3: ([2], "Authority: the Guinness World Records title, attributed to Lucid as the source."),
            4: ([2, 5], "Precise numbers: 1,002.98 kilometres and an average of 38.5 kilometres an hour."),
            5: ([3], "The spoken question 'So how?' holds the viewer until the speed is revealed."),
            6: ([2], "The protagonist is Lucid and its Gravity, a named company and car."),
            7: ([1, 2], "The ambition is a distance on one charge that beats every other electric SUV."),
            8: ([6], "The challenge is physics: a battery only goes this far when driven slowly and steadily."),
            9: ([7], "Conflict: the record sits well above the car's own rated range, which is what buyers get."),
            10: ([5, 6], "Mechanism: a low, steady average speed cuts the energy used per kilometre."),
            11: ([4], "Revelation: the record came mostly from gentle driving, not a special battery."),
            12: ([2], "Verified result: the distance and title published in Lucid's release and reported by Electrek."),
            13: ([7, 8], "Future meaning stated conditionally: records mark a ceiling, not what daily driving will deliver."),
            14: ([8], "Payoff answers 'how': slow driving, and it tells viewers what that means for them."),
            15: ([8], "Earned follow: a reusable rule for reading every range record."),
        }),
        "gates": {
            "1": {"evidence": f"Coverage repeated the distance; this angle explains the speed behind it and ends on {sc.q(8)}", "result": "PASS"},
            "2": {"evidence": f"The distance hook is renewed by the spoken question So how, and then by the reveal {sc.q(4)}", "result": "PASS"},
            "3": {"evidence": f"The measured distance and speed come first; the meaning for drivers follows in {sc.q(8)}", "result": "PASS"},
            "4": {"evidence": f"The hook promises a thousand kilometres; {sc.q(7)} squares it with what the car is rated to do.", "result": "PASS"},
            "5": {"evidence": "The close gives viewers a rule of thumb for every range claim, the kind of insight they come back for.", "result": "PASS"},
            "6": {"evidence": "Short and long sentences mixed, one natural question, numbers attributed to Lucid, no hype words or generic follow call.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (1, ["lucid-1", "lucid-8"], "company-reported result", "2026-11-23"),
            (2, ["lucid-1", "lucid-3", "lucid-8"], "company-reported result", "2026-11-23"),
            (5, ["lucid-4"], "company-reported result", "2026-11-23"),
            (7, ["lucid-6"], "official statistic", "2026-12-01"),
        ]),
        "performance": perf(opening_expression="Eyebrows up, open face: genuinely impressed.",
                            opening_energy="Medium-high, upbeat.",
                            emotional_progression="Surprise → authority on the record → playful 'So how?' → small smile at the reveal → practical seriousness on the rated range → friendly, grounded close.",
                            emphasis=["over a thousand", "without a charging stop", "gently", "38.5", "well short", "ceiling"],
                            pauses=["after 'So how?'", "after 'Mostly by driving gently.'", "before the last line"],
                            closing_expression="Relaxed half-smile.",
                            closing_delivery="Conversational and level, like advice to a friend."),
        "instagram": "Lucid says its Gravity SUV covered 1,002.98 km across France without a charging stop, earning a Guinness World Records title for an electric SUV. The secret was mostly patience: an average of 38.5 km/h. The car's rated range is up to 739 km. Records show the ceiling, not your commute.",
        "linkedin": "Lucid announced on 1 Dec that a Gravity Grand Touring drove 1,002.98 km from the Massif Central to the Atlantic coast without charging, beating the previous electric SUV record of 935.44 km. The detail that matters is in the release itself: an average speed of 38.5 km/h and consumption of 8.43 km per kWh over 27 hours of driving. The car's rated WLTP range is up to 739 km. Distance records are useful engineering signals about efficiency, but they are run at speeds that look nothing like motorway driving.",
        "hashtags": ["#EV", "#Lucid", "#ElectricCars", "#BatteryTech"],
        "limitations": ["Record attributed to Lucid's release; the Guinness World Records page was not opened",
                        "Average speed of 38.5 km/h is far below motorway speeds; the result does not reflect normal driving",
                        "The drive took place 21-23 Nov; only the announcement is inside the window"],
        "independence_note": "Electrek (Tier 2) independently reported the announcement; it relays Lucid's figures and did not observe the drive.",
        "future": {"proven": "Lucid reports 1,002.98 km on one charge at a 38.5 km/h average, a Guinness title for an electric SUV.",
                   "unsolved": "How close everyday drivers can get at normal speeds and in winter.",
                   "next_milestone": "Independent range tests of the Gravity in Europe at motorway speed.",
                   "success_looks_like": "Independent tests showing strong real-world range close to the rated figure.",
                   "could_prevent": "Tests at higher speed or in cold weather that fall well short of the rated range."},
        "renewals": renewals(sc, [(3, "turning point"), (4, "result that challenges expectations"), (7, "unexpected obstacle")]),
        "research_brief": brief_from_md("lucid-gravity-1002km-suv-record", "The creator explains what headline numbers really mean for the people buying the technology."),
        "revision_log": [{"weakness": "Draft said 'Not with some giant battery', which could mislead: the Gravity's 123 kWh pack is large", "change": "Replaced with 'Mostly by driving gently.'"},
                         {"weakness": "Draft said 'That's why' the rated range is lower, a reversed causal link", "change": "Rewritten as a plain comparison with the rated range"}],
    }


# ======================================================================================================== REEL 3 Hut 8
def reel_3() -> dict:
    sc = Script("reel_3")
    return {
        "id": "reel_3", "kind": "reel", "rank": 3, "number": 3, "date": DATE,
        "version": "v1 (written to V9.1; figures attributed to Hut 8; tenant unnamed)",
        "topic": "Bitcoin miner Hut 8 signs an 18-year, $7.2 billion AI data-centre lease with an unnamed frontier AI developer",
        "event_date": "2026-12-01 (Hut 8 press release)",
        "evidence_file": "hut8-7-2b-frontier-ai-lease.evidence.json", "series": "The Global Technology Race",
        "freshness": {"development_type": "new announcement", "published_at": "2026-12-01T11:30:00Z",
                      "development": "Hut 8 announced an 18-year, $7.2 billion lease with a developer of frontier AI models on 1 Dec 2026 at 06:30 ET (11:30 UTC) via PR Newswire.",
                      "evidence": ["hut-1", "hut-2"]},
        "cover_text": "Bitcoin miners' real asset? Power.",
        "rate_wpm": 140, "clean": sc.clean,
        "annotated": annotate(sc, {1: "[Surprised]", 2: "[Authoritative]", 3: "[Curious]", 4: "[Investigative]", 5: "[Emphasize]",
                                   6: "[Confident]", 7: "[Brief pause]", 8: "[Subtle smile]", 9: "[Hold eye contact]"}),
        "hooks": hooks([
            ("A bitcoin miner, of all companies, just signed a $7.2 billion AI lease.", [9, 9, 9, 9, 8, 7, 9, 9]),
            ("$7.2 billion, 18 years, and the tenant has no name.", [8, 7, 9, 8, 7, 6, 7, 8]),
            ("Hut 8 says its frontier AI lease is worth $7.2 billion over 18 years.", [6, 8, 9, 6, 5, 5, 7, 8]),
            ("Turning a bitcoin mine into an AI data centre is a rebuild, not a repaint.", [7, 7, 6, 7, 7, 5, 7, 7], "build scope not detailed in the register"),
            ("Bitcoin miners are becoming AI landlords.", [8, 8, 7, 8, 7, 6, 8, 8]),
            ("A miner just locked in an AI customer for 18 years.", [8, 8, 9, 7, 6, 6, 8, 8]),
            ("The AI boom is being plugged into old bitcoin sites.", [7, 7, 6, 7, 6, 6, 8, 7], "generalises from one deal"),
            ("Somebody building frontier AI wanted this site badly enough to sign for 18 years.", [7, 7, 7, 8, 7, 7, 7, 8]),
            ("The scarce resource in AI isn't chips. It's connected power.", [8, 8, 6, 8, 7, 6, 8, 9], "a general claim not sourced in today's register"),
            ("Bitcoin miners spent years chasing cheap power. Now AI wants it.", [8, 8, 7, 8, 7, 6, 8, 9]),
            ("The most valuable thing a bitcoin miner owns isn't bitcoin.", [8, 8, 7, 9, 8, 6, 8, 9]),
            ("This AI deal will make Hut 8 rich.", [7, 8, 3, 6, 5, 6, 8, 4], "future returns are not established"),
            ("200 megawatts already wired to the grid is what this deal is really about.", [6, 7, 8, 7, 6, 5, 6, 8]),
            ("Nobody outside Hut 8 has named the tenant.", [6, 8, 9, 7, 6, 5, 8, 7]),
            ("If AI keeps needing power this fast, every bitcoin mine becomes a target.", [7, 7, 5, 7, 6, 6, 7, 7], "speculative"),
        ]),
        "winner_reason": "Highest acceptable total (69/80). The contrast between bitcoin and a $7.2 billion AI lease is concrete and fully sourced; the 'isn't bitcoin' idea is kept as the payoff, and a hook implying future riches was rejected.",
        "topic_scores": topic([
            (9, "Hut 8 announced the lease at 11:30 UTC on 1 Dec 2026, inside the window."),
            (7, "Explains where AI's power comes from, a question with global reach."),
            (8, "A miner becoming a long-term AI landlord is a fresh turn in a familiar story."),
            (6, "Business story; the emotion comes from surprise rather than people."),
            (8, "Why would an AI lab pick a bitcoin miner? The script answers it."),
            (6, "Hut 8 is the protagonist; the AI tenant is anonymous."),
            (7, "Grid interconnection explained as the bottleneck, in plain words."),
            (8, "$7.2 billion, 18 years and 200 megawatts, all from the primary release."),
            (8, "Primary release and SEC exhibit opened; The Block reported it independently."),
            (8, "A clever reframing of bitcoin mining people like to share."),
            (7, "Data-centre and power-line visuals are easy to film or source."),
            (8, "Following AI's power supply over time is a strong recurring thread."),
            (8, "Fits the creator: the overlooked physical constraint behind AI."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on a bitcoin miner signing an AI lease, an unexpected pairing."),
            2: ([1], "Bold but sourced: the $7.2 billion figure is the release's stated total contract value."),
            3: ([5], "Authority is the company's own filing-style release, attributed with 'the company says'."),
            4: ([1, 2, 5], "Specific numbers: $7.2 billion, 18 years and about 200 megawatts."),
            5: ([2, 3], "Who is the unnamed developer, and why choose a miner? The question is answered next."),
            6: ([2], "The protagonist is Hut 8, a named company changing what it is for."),
            7: ([2], "The ambition is an 18-year AI build-out, Hut 8's first in-house one."),
            8: ([4], "The challenge for AI labs: new grid connections take time they do not want to wait."),
            9: ([4, 7], "Stakes: power that is connected now versus power that may come years later."),
            10: ([5, 6, 7], "Mechanism: the site's value is its existing grid connection, which cannot be moved like machines."),
            11: ([8, 9], "Revelation: the miner's real asset was the connection to the grid, not the coins."),
            12: ([2, 5], "Verified result: the signed lease terms and site capacity, stated in the primary release."),
            13: ([4], "Forward-looking line framed as a need and a constraint, not a forecast of returns."),
            14: ([8, 9], "Payoff answers 'why a bitcoin miner': it owned the plug."),
            15: ([9], "Earned follow: a memorable lens for every AI infrastructure story."),
        }),
        "gates": {
            "1": {"evidence": f"Financial coverage leads with the dollar figure; this angle explains why a miner wins it, ending on {sc.q(9)}", "result": "PASS"},
            "2": {"evidence": f"The surprise is renewed by {sc.q(3)} and by the contrast {sc.q(6)} {sc.q(7)}", "result": "PASS"},
            "3": {"evidence": f"The signed terms and site capacity come first; the interpretation {sc.q(8)} follows them.", "result": "PASS"},
            "4": {"evidence": f"The hook sets up a mystery (why a miner?) and {sc.q(8)} {sc.q(9)} resolves it directly.", "result": "PASS"},
            "5": {"evidence": "Viewers leave with a lens (look for the power connection) that applies to every AI data-centre deal.", "result": "PASS"},
            "6": {"evidence": "Varied rhythm with very short lines at the turn, attributed numbers and an ending that is a statement, not a follow request.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (1, ["hut-1", "hut-2", "hut-11", "hut-10"], "announcement", "2026-12-01", {"domain": "finance", "finance_type": "projection"}),
            (2, ["hut-2", "hut-11", "hut-10"], "announcement", "2026-12-01", {"domain": "finance", "finance_type": "projection"}),
            (5, ["hut-3", "hut-10"], "company-reported result", "2026-12-01"),
        ]),
        "performance": perf(opening_expression="Raised eyebrow, half-smile: an odd pairing.",
                            opening_energy="Medium-high, brisk.",
                            emotional_progression="Surprise → authority on the terms → curiosity at the question → explanatory confidence → a beat of silence → a satisfied reveal.",
                            emphasis=["bitcoin", "$7.2 billion", "unnamed", "now", "already wired", "the plug"],
                            pauses=["after 'Why a bitcoin miner?'", "before 'A live grid connection can't.'", "before 'It's the plug.'"],
                            closing_expression="Small knowing smile.",
                            closing_delivery="Short, landed, no rush."),
        "instagram": "Bitcoin miner Hut 8 has signed an 18-year, $7.2 billion lease with an unnamed developer of frontier AI models. Why a miner? Its site has about 200 megawatts already connected to the grid, the company says. Chips can be shipped. A live grid connection can't.",
        "linkedin": "Hut 8 announced on 1 Dec an 18-year lease with a developer of frontier AI models, with a total contract value of $7.2 billion and about 200 MW of energised, interconnected utility capacity; the company aims to complete its first in-house AI build-out in Q2 2027. Renewal options could lift the potential value to about $21.3 billion. The tenant is unnamed and the figures are company-reported. The broader point: for AI developers, power that is already connected can be worth more than the hardware that used it before.",
        "hashtags": ["#AI", "#DataCenters", "#Bitcoin", "#Energy"],
        "limitations": ["Figures are Hut 8's; The Block (Tier 2) independently reported them but did not see the contract", "The tenant is unnamed; contract terms cannot be independently checked",
                        "Sentence four is the creator's reading of why a lab would choose an energised site, not a sourced fact; the release does not describe the site's past use",
                        "Contract value is spread over 18 years and includes a rent escalator"],
        "independence_note": "The Block (Tier 2) independently reported the lease terms; the SEC exhibit confirms the filing. The tenant is unnamed, so the terms cannot be checked against the customer.",
        "future": {"proven": "A signed 18-year lease with a stated $7.2 billion total contract value and a site with about 200 MW connected.",
                   "unsolved": "Who the tenant is, and whether the build finishes on schedule.",
                   "next_milestone": "Completion of the build-out, targeted for the second quarter of 2027.",
                   "success_looks_like": "The data centre delivered on time and the tenant named.",
                   "could_prevent": "Construction delays, equipment shortages, or a change in the tenant's plans."},
        "renewals": renewals(sc, [(3, "turning point"), (6, "contradiction"), (8, "result that challenges expectations")]),
        "research_brief": brief_from_md("hut8-7-2b-frontier-ai-lease", "The creator follows the physical bottlenecks of AI, power above all, across every deal."),
        "revision_log": [{"weakness": "Draft called it a '$7.2 billion AI deal', vaguer than the source", "change": "Changed to 'AI lease'"},
                         {"weakness": "Draft said investors were 'taking the deal on trust', an unsourced judgement", "change": "Removed the line from the script"}],
    }


# ======================================================================================================== REEL 4 Factorial
def reel_4() -> dict:
    sc = Script("reel_4")
    return {
        "id": "reel_4", "kind": "reel", "rank": 4, "number": 4, "date": DATE,
        "version": "v1 (written to V9.1; energy density framed as a target; no production timeline claimed)",
        "topic": "Factorial Energy signs a sixth top-ten carmaker for its solid-state battery",
        "event_date": "2026-12-01 (Factorial release)",
        "evidence_file": "factorial-solid-state-six-of-top-ten.evidence.json", "series": "Technology That Could Change Your Life",
        "freshness": {"development_type": "new announcement", "published_at": "2026-12-01T12:45:00Z",
                      "development": "Factorial Energy announced a joint development agreement with an unnamed top-10 automaker on 1 Dec 2026 (GlobeNewswire, 12:45 UTC); electrive reported it on 2 Dec.",
                      "evidence": ["fac-1", "fac-7", "fac-8"]},
        "cover_text": "6 of the top 10 carmakers? Factorial says so.",
        "rate_wpm": 140, "clean": sc.clean,
        "annotated": annotate(sc, {1: "[Curious]", 2: "[Authoritative]", 3: "[Increase energy]", 4: "[Emphasize]", 5: "[Confident]",
                                   6: "[Serious]", 7: "[Hold eye contact]"}),
        "hooks": hooks([
            ("Six of the world's top ten carmakers, Factorial says, now work with its battery.", [9, 8, 8, 9, 8, 7, 8, 9]),
            ("6 of the top 10 carmakers, and none has said when it will sell the battery.", [8, 7, 8, 8, 7, 6, 7, 8]),
            ("Factorial says its partners make up about half the EV market in the US and Europe.", [7, 7, 8, 7, 6, 6, 7, 8]),
            ("Making a battery with no liquid inside is one of the hardest problems in EVs.", [7, 8, 6, 7, 6, 6, 8, 7], "'one of the hardest' is not sourced"),
            ("Carmakers compete on everything, yet six are backing the same battery startup.", [8, 8, 8, 8, 7, 6, 8, 8]),
            ("Mercedes says road tests with these cells passed 1,200 kilometres on a charge.", [7, 8, 7, 7, 6, 6, 7, 7], "attribution: the figure is in Factorial's release, not a Mercedes statement opened today"),
            ("Your next EV battery might not have any liquid in it.", [8, 8, 6, 8, 6, 8, 8, 7]),
            ("A Boston startup is trying to replace the battery in every EV.", [7, 7, 5, 7, 6, 7, 8, 7], "overstates the company's stated goal"),
            ("Solid-state batteries could store far more energy for their weight.", [6, 8, 7, 6, 5, 6, 8, 7]),
            ("Solid-state batteries have been 'five years away' for a long time.", [7, 8, 5, 7, 6, 6, 8, 7], "the 'five years away' framing is not sourced today"),
            ("The most important battery deal this week has no name attached.", [8, 8, 8, 8, 7, 6, 8, 8]),
            ("Solid-state batteries are finally here.", [9, 9, 2, 8, 5, 8, 9, 3], "false: no production timeline has been given"),
            ("The secret of solid-state: replace the liquid with a solid.", [6, 8, 8, 7, 5, 5, 8, 7]),
            ("Nobody has said when the new partner will test cars.", [5, 8, 9, 6, 5, 5, 8, 7]),
            ("If production follows, EV range could jump.", [6, 8, 6, 6, 5, 7, 8, 7]),
        ]),
        "winner_reason": "Highest acceptable total (68/80). It states the surprising fact plainly and it is in the release. 'Solid-state batteries are finally here' scored high on curiosity but is false and was rejected.",
        "topic_scores": topic([
            (9, "Factorial announced the agreement on 1 Dec 2026 at 12:45 UTC, inside the window."),
            (8, "Battery breakthroughs decide EV prices and range for drivers everywhere."),
            (7, "A sixth major carmaker is new; solid-state itself is a long-running story."),
            (6, "The emotion is hope tempered by the missing timeline."),
            (8, "Who is the unnamed carmaker, and when will cars use it? The script handles both."),
            (6, "Factorial is the protagonist; its partners are a cast, not a person."),
            (7, "Explains solid-state in one plain line; enough for a reel."),
            (7, "Six of ten, 450 Wh/kg target, 1,200 km test, all from the primary release."),
            (7, "Primary release opened (via Yahoo copy); electrive and Electrek report it."),
            (7, "Battery news is shared widely by EV enthusiasts."),
            (6, "Batteries are hard to show; logos and test cars help."),
            (8, "Tracking when deals become production is a clear reason to follow."),
            (8, "Fits the creator: separating deals from products."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on rivals backing the same startup, which breaks the expected competitive story."),
            2: ([1], "Bold but sourced: the release says its partner network now includes six top-ten automakers."),
            3: ([2], "Authority comes from Factorial's own announcement, attributed to the company with 'says' every time."),
            4: ([4, 5], "Specific numbers: a 450 watt-hours per kilogram target and a 1,200-kilometre road test."),
            5: ([2], "The partner is unnamed, which opens a question the script then reframes."),
            6: ([2], "The protagonist is Factorial Energy, the named startup."),
            7: ([3, 4], "The ambition: a solid-state battery that stores more energy for its weight."),
            8: ([3], "The challenge is replacing the liquid inside the cell, a different kind of battery."),
            9: ([6], "Stakes: no one has said when cars will be tested, so the deal may not reach roads soon."),
            10: ([3], "Mechanism: solid-state means a solid replaces the liquid inside the cell."),
            11: ([4], "Revelation: the headline energy figure is a target, not a product."),
            12: ([5], "Verified result reported by Factorial: Mercedes-Benz road tests passed 1,200 kilometres on a charge."),
            13: ([6, 7], "Future framed conditionally: production, not the deal, is what will prove it."),
            14: ([7], "Payoff answers why six carmakers matter: they are promises until production."),
            15: ([7], "Earned follow: a reusable test for every battery headline."),
        }),
        "gates": {
            "1": {"evidence": f"Coverage counted the partners; this angle separates deals from products and ends on {sc.q(7)}", "result": "PASS"},
            "2": {"evidence": f"The six-carmaker surprise is renewed by the target reveal {sc.q(4)} and then by {sc.q(6)}", "result": "PASS"},
            "3": {"evidence": f"The road-test result {sc.q(5)} comes before the forward-looking close {sc.q(7)}", "result": "PASS"},
            "4": {"evidence": f"The hook asks why six carmakers back one startup; {sc.q(7)} tells viewers what that backing is worth.", "result": "PASS"},
            "5": {"evidence": "The creator's distinctive habit, separating a promise from a product, gives viewers a reason to check back for production news.", "result": "PASS"},
            "6": {"evidence": "Seven spoken sentences of mixed length, every figure attributed, a plain-language mechanism and no generic call to action.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (1, ["fac-2", "fac-1"], "announcement", "2026-12-01"),
            (2, ["fac-1", "fac-7", "fac-8"], "announcement", "2026-12-01"),
            (3, ["fac-4"], "announcement", "2026-12-01"),
            (4, ["fac-4"], "forecast", "2026-12-01"),
            (5, ["fac-6"], "company-reported result", "2026-12-01"),
            (6, ["fac-8", "fac-1"], "announcement", "2026-12-02"),
        ]),
        "performance": perf(opening_expression="Curious frown, as if counting on fingers.",
                            opening_energy="Medium, intrigued.",
                            emotional_progression="Intrigue → authority on the deal → energy at the mechanism → caution at the target → confidence at the road test → seriousness at the missing date → steady close.",
                            emphasis=["Six", "one battery startup", "no liquid", "a goal, not a product", "1,200", "nobody", "production"],
                            pauses=["after the first sentence", "before 'But nobody has said'", "before the last line"],
                            closing_expression="Level gaze, slight nod.",
                            closing_delivery="Calm and firm."),
        "instagram": "Factorial Energy says a sixth top-ten carmaker has signed a joint development deal for its solid-state battery, without naming it. The design targets up to 450 Wh/kg, a goal, not a product. No timeline for testing or production has been given. A deal is a promise; production proves it.",
        "linkedin": "Factorial Energy announced on 1 Dec a joint development agreement with an unnamed top-10 automaker for Solstice, its sulfide-based all-solid-state battery. It says its strategic partners now include six automakers (with Mercedes-Benz, Stellantis, Hyundai, Kia and VW Group's PowerCo), together about 49% of the US and European EV market by its own estimate. Solstice is designed for a potential 450 Wh/kg. electrive notes that no timeline for vehicle testing or series production was given. The signal is strong industry interest; the proof will be production.",
        "hashtags": ["#SolidStateBattery", "#EV", "#BatteryTech", "#Factorial"],
        "limitations": ["The new partner is unnamed; the 'six of ten' count is Factorial's own (it counts VW Group's PowerCo, and Hyundai and Kia separately)",
                        "450 Wh/kg is a design target, not a measured production cell", "The 1,200 km Mercedes-Benz test is reported in Factorial's release (background), not opened from Mercedes",
                        "GlobeNewswire returned 403; the release was read via Yahoo Finance's copy", "No timeline for testing or production (electrive)"],
        "independence_note": "electrive and Electrek independently reported the announcement; Electrek's partner list differs from the release, so the release is used.",
        "future": {"proven": "A new joint development agreement and an existing road test passing 1,200 km, both reported by Factorial.",
                   "unsolved": "Who the partner is and when, or whether, cars will use the battery.",
                   "next_milestone": "A vehicle test or production date from the new partner.",
                   "success_looks_like": "A production car on sale with a Factorial solid-state pack.",
                   "could_prevent": "Manufacturing cost, cell durability or scale-up problems."},
        "renewals": renewals(sc, [(2, "unexpected obstacle"), (4, "result that challenges expectations"), (6, "unexpected obstacle")]),
        "research_brief": brief_from_md("factorial-solid-state-six-of-top-ten", "The creator separates battery deals from batteries in cars, which is rare and useful."),
        "revision_log": [{"weakness": "Hook draft was 22 words and added 'none of them sells its battery yet', which is unsourced", "change": "Cut to a 13-word hook that states only the sourced fact"}],
    }


# ======================================================================================================== REEL 5 Nvidia/Foxconn DSX POD
def reel_5() -> dict:
    sc = Script("reel_5")
    return {
        "id": "reel_5", "kind": "reel", "rank": 5, "number": 5, "date": DATE,
        "version": "v1 (written to V9.1; '14 days' attributed to Nvidia as a claim at a prepared site)",
        "topic": "Nvidia's DSX POD: containerised AI data centres built by Foxconn in Houston, claimed to run in as little as 14 days",
        "event_date": "2026-12-01 (NVIDIA GTC Washington, D.C.)",
        "evidence_file": "nvidia-foxconn-dsx-pod-14-days.evidence.json", "series": "The Next Engineering Challenge",
        "freshness": {"development_type": "new announcement", "published_at": "2026-12-01T17:00:00Z",
                      "development": "NVIDIA announced on 1 Dec 2026 at GTC Washington, D.C. that Foxconn in Houston will be the first to manufacture DSX POD containers (release dated 1 Dec, time not printed; 17:00 UTC is an approximate US-daytime timestamp).",
                      "evidence": ["dsx-1", "dsx-7"]},
        "cover_text": "An AI data centre in a box?",
        "rate_wpm": 140, "clean": sc.clean,
        "annotated": annotate(sc, {1: "[Curious]", 2: "[Authoritative]", 3: "[Increase energy]", 4: "[Subtle smile]", 5: "[Confident]",
                                   6: "[Investigative]", 7: "[Serious]", 8: "[Hold eye contact]"}),
        "hooks": hooks([
            ("An AI data centre module, shipped in a container, running in two weeks?", [9, 8, 8, 9, 8, 7, 8, 9]),
            ("Fourteen days from delivery to computing, says Nvidia.", [8, 8, 8, 8, 6, 6, 7, 8]),
            ("Nvidia says Foxconn will build the first AI data centres that ship as containers.", [6, 8, 9, 6, 6, 5, 7, 8]),
            ("Fitting an AI data centre's computers into a shipping container is the easy part.", [7, 7, 6, 8, 7, 5, 7, 8], "'easy part' is unsourced"),
            ("The fastest data centre build may be no build at all.", [8, 7, 7, 8, 7, 5, 8, 8]),
            ("Foxconn will be first to build Nvidia's container data centres, in Houston.", [6, 8, 9, 6, 6, 5, 8, 7]),
            ("AI computing could arrive like a delivery.", [7, 7, 6, 7, 7, 6, 8, 7]),
            ("Nvidia wants AI capacity online before a building could even be framed.", [7, 7, 5, 8, 7, 6, 7, 8], "construction-time comparison not sourced"),
            ("Each box arrives with Nvidia's newest computers already tested.", [7, 8, 8, 7, 6, 5, 8, 7]),
            ("Data centres used to take years. Nvidia says two weeks.", [8, 8, 5, 8, 6, 6, 8, 8], "'years' comparison not sourced"),
            ("The two-week data centre still needs a crew and a power line.", [7, 8, 8, 8, 7, 6, 8, 8]),
            ("Nvidia just made building AI data centres instant.", [9, 8, 2, 7, 5, 6, 8, 3], "false: 14 days at a prepared site is a claim, nothing has been delivered"),
            ("The secret is factory testing before the box ever leaves.", [6, 8, 8, 7, 6, 5, 8, 7]),
            ("Fourteen days only counts at a site that's already prepared.", [6, 8, 9, 7, 6, 5, 8, 8]),
            ("If this works, AI capacity could appear wherever there's power.", [7, 8, 6, 7, 6, 6, 8, 7]),
        ]),
        "winner_reason": "Highest acceptable total (67/80). Posed as a question, it carries the claim without endorsing it, and the script answers with the 'prepared site' condition. 'Instant' was rejected as false.",
        "topic_scores": topic([
            (8, "Announced at GTC Washington, D.C. on 1 Dec 2026, inside the window; exact time approximate."),
            (7, "AI capacity and the speed of building it affect costs worldwide."),
            (7, "Factory-built, containerised AI data centres are a new step, though modular centres exist."),
            (5, "An engineering story with modest emotional pull."),
            (8, "Can a data centre really run in two weeks? The script tests the claim."),
            (6, "Nvidia and Foxconn are institutional protagonists."),
            (7, "Explains factory integration and site preparation simply."),
            (6, "Fourteen days and early 2027; few, all from the primary release."),
            (7, "Nvidia release opened; Data Phoenix and Analytics India Magazine report it."),
            (7, "AI infrastructure stories are shared among tech professionals."),
            (8, "Containers, factories and data-centre sites are highly visual."),
            (7, "Following whether the first deployment hits 14 days is a natural follow-up."),
            (8, "Fits the creator: checking an engineering promise against the fine print."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on a data centre that ships in a box, posed as a question rather than a press line."),
            2: ([1, 6], "Bold claim, then fenced: 'It claims fourteen days, but only at a prepared site'."),
            3: ([2], "Authority: Nvidia's own pitch and Foxconn as the named manufacturer."),
            4: ([6, 7], "Specific figures: fourteen days and early 2027, both from Nvidia."),
            5: ([1, 4], "Will it really run in two weeks, and why bother? Both are answered in the script."),
            6: ([2], "Protagonists: Nvidia and Foxconn, with the Houston factory as the place."),
            7: ([5], "The ambition: bring computing online sooner so it earns money sooner."),
            8: ([6], "The challenge: power and cooling still have to be connected on site."),
            9: ([5, 6], "Stakes: speed is money, but the claim depends on a prepared site."),
            10: ([3], "Mechanism: computers installed and tested in the factory before shipping."),
            11: ([6], "Revelation: 'fourteen days' only applies at a prepared site, with crews still at work."),
            12: ([2, 3], "Verified announcement: Foxconn will build the first units; units arrive integrated and tested."),
            13: ([7], "Future milestone stated as an expectation: the first units in early 2027."),
            14: ([8], "Payoff answers the opening question: fourteen days is a target until a customer confirms it."),
            15: ([8], "Earned follow: viewers learn to treat a vendor speed claim as a target until proven."),
        }),
        "gates": {
            "1": {"evidence": f"Coverage repeated the 14-day line; this angle reads the condition behind it and ends on {sc.q(8)}", "result": "PASS"},
            "2": {"evidence": f"The opening question is renewed by the spoken Why bother, and then by the condition {sc.q(6)}", "result": "PASS"},
            "3": {"evidence": f"The announced facts {sc.q(3)} come before the expectation {sc.q(7)}", "result": "PASS"},
            "4": {"evidence": f"The hook asks whether two weeks is real; {sc.q(8)} gives the honest answer.", "result": "PASS"},
            "5": {"evidence": "The script models a habit viewers can reuse: separate a vendor's best-case number from a measured deployment.", "result": "PASS"},
            "6": {"evidence": "Natural rhythm with a two-word question, attributed claims, no jargon beyond the product name and no generic call to action.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (2, ["dsx-1", "dsx-7"], "announcement", "2026-12-01"),
            (3, ["dsx-2", "dsx-8"], "announcement", "2026-12-01"),
            (5, ["dsx-4"], "announcement", "2026-12-01"),
            (6, ["dsx-3", "dsx-5", "dsx-7"], "company-reported result", "2026-12-01"),
            (7, ["dsx-4", "dsx-7"], "forecast", "2026-12-01"),
        ]),
        "performance": perf(opening_expression="Skeptical half-smile, eyebrows up on the question.",
                            opening_energy="Medium, curious.",
                            emotional_progression="Curiosity → authority on who builds it → energy on factory testing → playful 'Why bother?' → investigative on the condition → level close.",
                            emphasis=["two weeks", "Foxconn", "installed and tested", "fourteen days", "prepared site", "target"],
                            pauses=["after the opening question", "after 'Why bother?'", "before the last line"],
                            closing_expression="Neutral, direct.",
                            closing_delivery="Measured; a verdict, not a dismissal."),
        "instagram": "Nvidia says its DSX POD containers, with Foxconn building the first ones in Houston, can arrive with computers installed and tested and run in as little as 14 days at a prepared site. Data Phoenix reports crews still connect power and cooling on site. First units are expected in early 2027. Until a customer confirms it, 14 days is a target.",
        "linkedin": "At GTC Washington, D.C. on 1 Dec, NVIDIA said Foxconn in Houston will be first to manufacture containers built on its DSX POD reference design, arriving with Vera Rubin-based infrastructure integrated and tested and deployable 'in as little as 14 days' at a prepared site. Availability is expected in early 2027. The condition is the story: site power, cooling and networking still have to be in place. Factory integration can shift a lot of risk off the construction site; the first customer deployment will show how much.",
        "hashtags": ["#Nvidia", "#Foxconn", "#DataCenters", "#AIinfrastructure"],
        "limitations": ["'As little as 14 days' is NVIDIA's claim at a prepared site; nothing has been delivered",
                        "Release shows the date but not the time; 17:00 UTC is an approximate in-window timestamp",
                        "Production volumes and the Houston start date were not announced", "Same GTC event as the Kyber Galaxy story in the earlier 2 Dec package; a distinct product and angle"],
        "independence_note": "Data Phoenix and Analytics India Magazine reported the announcement; both relay NVIDIA and add no independent test.",
        "future": {"proven": "An announcement that Foxconn will manufacture DSX POD containers in Houston, arriving integrated and tested.",
                   "unsolved": "Whether a real customer site goes live in about 14 days.",
                   "next_milestone": "First units, expected in early 2027.",
                   "success_looks_like": "A customer reporting a container running in about two weeks after delivery.",
                   "could_prevent": "Site power and cooling delays, supply limits or integration problems."},
        "renewals": renewals(sc, [(4, "turning point"), (6, "unexpected obstacle"), (8, "result that challenges expectations")]),
        "research_brief": brief_from_md("nvidia-foxconn-dsx-pod-14-days", "The creator reads the fine print behind AI infrastructure promises, which saves viewers from the hype."),
        "revision_log": [{"weakness": "Hook draft said 'runs within two weeks' as fact and ran 15 words", "change": "Rewritten as a 12-word question; the condition follows in sentence six"},
                         {"weakness": "Ending repeated reel 4's 'promise and proof' pattern", "change": "New ending: 'Until a customer confirms it, fourteen days is a target, not a result.'"}],
    }


# ======================================================================================================== DOC 1 Ford Cologne
def doc_1() -> dict:
    sc = Script("doc_1")
    return {
        "id": "doc_1", "kind": "youtube", "number": 1, "date": DATE,
        "version": "v2 (written to V9.1; Model e loss corrected to the nine-month figure; charges and EV investment from Ford primaries)",
        "topic": "Ford ends car production at its electric-converted Cologne plant: why a factory rebuilt for the future still lost",
        "event_date": "2026-12-01 (Ford announcement); background 1930-2026",
        "evidence_file": "ford-cologne-niehl-ends-car-production.evidence.json", "series": "What Nobody Is Explaining",
        "freshness": {"development_type": "new announcement", "published_at": "2026-12-01T10:45:00Z",
                      "development": "Ford announced on 1 Dec 2026 (Business Wire, 10:45 UTC) that vehicle production at Cologne Niehl will end in June 2028, affecting about 2,300 positions.",
                      "evidence": ["ford-1", "ford-10", "ford-2"],
                      "editorial_reason": "Ford's 1 Dec announcement ends car-making at a plant it converted to electric vehicles, a fresh, concrete case of Europe's manufacturing cost squeeze and Chinese competition."},
        "titles": ["Ford Rebuilt This Factory for EVs. Now It's Shutting the Line.", "Why Ford Is Ending Almost a Century of Car-Making in Cologne",
                   "The Real Reason Ford Is Leaving Its Electric Factory"],
        "thumbnail_text": "REBUILT FOR EVs. THEN CLOSED.",
        "central_question": "If a company spends two billion dollars preparing a factory for the future, how does the future still leave it behind?",
        "rate_wpm": 135, "clean": sc.clean,
        "performance": {"opening_expression": "Composed, slightly puzzled: the contradiction is the hook.",
                        "opening_energy": "Medium, documentary-calm.",
                        "emotional_progression": "Puzzlement → respect for history → seriousness on Ford's reasons → explanation → sober numbers → fairness on the objection → steady verdict.",
                        "emphasis": ["rebuilt", "June 2028", "2,300", "almost a century", "two billion dollars", "significantly lower cost", "2.2 billion", "early warning"],
                        "pauses": ["after the central question", "before 'Closing a factory isn't cheap either.'", "before 'So what do we actually know?'"],
                        "pace": "About 135 words a minute; slower through the money and the verdict.",
                        "eye_contact": "Lens for the questions and verdict; free to glance at notes during figures.",
                        "closing_expression": "Even, direct, a small nod.", "closing_delivery": "Unhurried; let the last line land in silence."},
        "annotated": annotate(sc, {1: "[Curious]", "So the real question is this.": "[Brief pause]", "Start with Ford's own explanation.": "[Authoritative]",
                                   "And then it names a rival directly.": "[Emphasize]", "So why didn't the electric conversion": "[Investigative]",
                                   "Closing a factory isn't cheap either.": "[Serious]", "Not everything leaves Cologne, though.": "[Warm]",
                                   "The strongest objection is that this": "[Reflective]", "So what do we actually know?": "[Slow down]",
                                   "Nearly a century of car-making": "[Hold eye contact]"}),
        "hooks": hooks([
            ("Ford rebuilt its Cologne factory for electric cars, and now it will stop making cars there.", [9, 9, 9, 9, 8, 8, 9, 9]),
            ("2,300 jobs, almost a century of history, and a June 2028 end date.", [8, 7, 9, 7, 6, 8, 7, 8]),
            ("Ford itself says Chinese rivals operate at significantly lower cost.", [7, 8, 9, 8, 7, 6, 8, 8]),
            ("Converting a car plant to electric is expensive. Closing one costs even more.", [7, 8, 7, 8, 7, 6, 8, 8]),
            ("A factory rebuilt for the future is ending car production anyway.", [8, 8, 9, 8, 7, 7, 8, 8]),
            ("Ford has built cars in Cologne since 1931.", [5, 8, 4, 5, 5, 6, 8, 6], "date conflict: Ford's own page says the factory was founded in 1930"),
            ("About 2,300 workers in Cologne just learned their line will stop.", [8, 8, 8, 7, 6, 9, 8, 7]),
            ("Ford spent nearly two billion euros betting on Cologne's electric future.", [8, 8, 8, 8, 6, 7, 8, 8]),
            ("Electric cars didn't fail in Cologne. The cost of building them did.", [8, 8, 6, 8, 8, 7, 8, 9], "oversimplifies Ford's stated reasons"),
            ("Cologne has made Fords for 95 years. That ends in 2028.", [8, 8, 5, 7, 6, 7, 8, 8], "'95 years' rests on Electrek's 1931 date, which conflicts with Ford's 1930"),
            ("The surprise in Ford's announcement isn't the closure. It's who Ford blamed.", [8, 8, 7, 9, 8, 6, 8, 8]),
            ("Europe's car industry is collapsing.", [9, 8, 2, 7, 4, 8, 9, 4], "unsupported generalisation from one decision"),
            ("A car plant has costs that don't shrink when sales do.", [6, 8, 8, 7, 6, 5, 8, 8]),
            ("Parts will still be made in Cologne. Cars won't.", [6, 8, 9, 7, 6, 6, 8, 7]),
            ("If other carmakers name the same cost gap, Cologne is only the start.", [7, 8, 7, 8, 6, 7, 8, 8]),
        ]),
        "winner_reason": "Highest acceptable total (70/80). The contradiction is concrete, verified and sets up the central question. 'Europe's car industry is collapsing' was rejected as an unsupported generalisation.",
        "topic_scores": topic([
            (9, "Ford announced the decision on 1 Dec 2026 at 10:45 UTC, inside the window."),
            (8, "Car-making jobs and Chinese competition matter in Europe, India and beyond."),
            (8, "A plant converted to EVs ending car production is a genuine twist."),
            (8, "About 2,300 jobs and almost a century of history carry real human weight."),
            (9, "Why did the electric bet not save it? The documentary is built on that question."),
            (7, "Ford and its Europe president are the protagonists; workers are the stakes."),
            (7, "Fixed costs, platform sharing and wind-down charges explained in plain words."),
            (8, "June 2028, 2,300 jobs, up to $2.2 billion in charges and a $2 billion EV conversion."),
            (9, "Ford release, 8-K, 10-Q and 2024 plant page opened; CNBC, Electrek and electrive independently."),
            (8, "Industrial turning points with a China angle are widely shared."),
            (8, "Factory lines, archive photos and the Rhine site are strongly visual."),
            (8, "Watching the next European factory decision gives a reason to return."),
            (9, "Fits the creator: the economics beneath an industry headline."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on a contradiction: a plant rebuilt for EVs will stop building cars."),
            2: ([1], "Bold but sourced: Ford's announcement and Electrek's report of the EV conversion."),
            3: (["In a filing, Ford says it expects", "Jim Baumbick"], "Authority from Ford's own filing and Ford Europe's president, Jim Baumbick."),
            4: (["About 2,300 jobs will", "In a filing, Ford says it expects"], "Specific numbers: about 2,300 jobs and up to $2.2 billion in charges."),
            5: (["So the real question is this.", "If a company spends that much"], "The central question is posed early and answered in the verdict."),
            6: (["Jim Baumbick"], "Human protagonist: Ford Europe's president, who calls it a difficult decision."),
            7: (["And Ford itself says it invested"], "The ambition: two billion dollars, in Ford's own words, to make Cologne its electric-car factory."),
            8: (["A car plant carries heavy fixed costs"], "The hard problem: fixed costs that do not shrink when sales fall."),
            9: (["Ford says European carmakers face", "About 2,300 jobs will"], "Stakes: jobs, and a cost gap with Chinese manufacturers named by Ford itself."),
            10: (["The electric cars built there", "When sales don't fill those lines"], "Mechanism: a partner platform plus a German factory's fixed costs spread over too few cars."),
            11: (["And then it names a rival directly.", "Ford says European carmakers face"], "Revelation: Ford's own announcement names Chinese manufacturers' lower costs."),
            12: (["Ford's own filings show that Model e", "In a filing, Ford says it expects"], "Verified financial facts: the Model e loss and the expected charges, both from Ford's own filings."),
            13: (["If other European carmakers start"], "Conditional future: if others cite the same gap, Cologne becomes an early warning."),
            14: (["If other European carmakers start", "It ended because ambition"], "Payoff: answers the central question, the future arrived but the cost gap did not close."),
            15: (["The next factory decision"], "Earned follow: viewers get a concrete signal to watch, the next European factory decision."),
        }),
        "gates": {
            "1": {"evidence": f"Coverage reported the closure and the jobs; this documentary explains why the EV conversion did not save it, as in {sc.q('A car plant carries heavy fixed costs')}", "result": "PASS"},
            "2": {"evidence": f"Each chapter opens a new loop: {sc.q('Start with Ford')} then {sc.q('So why didn')} then {sc.q('Closing a factory isn')}", "result": "PASS"},
            "3": {"evidence": f"Ford's stated reasons and the reported charges come before the conditional {sc.q('If other European carmakers start')}", "result": "PASS"},
            "4": {"evidence": f"The opening contradiction is resolved by the close {sc.q('It ended because ambition')}", "result": "PASS"},
            "5": {"evidence": f"Viewers leave with a signal to watch, {sc.q('The next factory decision')}, the creator's way of following a story over time.", "result": "PASS"},
            "6": {"evidence": "Documentary English with short sentences, every figure attributed, a fair objection chapter and no anchor phrasing or generic calls to action.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (1, ["ford-1", "ford-8"], "announcement", "2026-12-01"),
            ("On the first of December, Ford announced", ["ford-1", "ford-10"], "announcement", "2026-12-01"),
            ("About 2,300 jobs will", ["ford-2"], "announcement", "2026-12-01"),
            ("Ford has built vehicles in Cologne for almost a century.", ["ford-14", "ford-7"], "historical fact", "1930"),
            ("And Ford itself says it invested", ["ford-14", "ford-8"], "historical fact", "2024-06-04", {"domain": "finance", "finance_type": "historical result"}),
            ("The company says sustained losses", ["ford-3"], "company-reported result", "2026-12-01"),
            ("It points to high labour", ["ford-3"], "company-reported result", "2026-12-01"),
            ("Ford says European carmakers face", ["ford-3"], "company-reported result", "2026-12-01",
             {"domain": "national_comparison", "comparability": "Ford's own qualitative statement about Chinese manufacturers' operating costs versus European carmakers; no figures are compared",
              "reporting_periods": "statement of 1 Dec 2026"}),
            ("Jim Baumbick", ["ford-11"], "announcement", "2026-12-01"),
            ("The electric cars built there", ["ford-15", "ford-8", "ford-14"], "historical fact", "2024-09-25"),
            ("Ford's own filings show that Model e", ["ford-13", "ford-9"], "historical fact", "2026-09-30", {"domain": "finance", "finance_type": "historical result"}),
            ("In a filing, Ford says it expects", ["ford-12", "ford-4"], "forecast", "2026-12-01", {"domain": "finance", "finance_type": "projection"}),
            ("About 500 million", ["ford-12", "ford-4"], "forecast", "2026-12-01", {"domain": "finance", "finance_type": "projection"}),
            ("Up to 1.6 billion of it is cash", ["ford-12", "ford-4"], "forecast", "2026-12-01", {"domain": "finance", "finance_type": "projection"}),
            ("Ford says parts and component", ["ford-5"], "announcement", "2026-12-01"),
            ("Its vehicle and environmental testing", ["ford-5", "ford-6"], "announcement", "2026-12-01"),
            ("Ford will stop building cars in Cologne in June 2028.", ["ford-1"], "announcement", "2026-12-01"),
            ("Ford says severance will follow", ["ford-1"], "announcement", "2025"),
        ]),
        "chapters": [
            {"title": "A factory rebuilt for the future", "starts_with": "Ford rebuilt its Cologne factory",
             "recording_guidance": "Composed curiosity; land the central question slowly.", "loop": "How does the future leave a future-ready factory behind?"},
            {"title": "What Ford actually said", "starts_with": "Start with Ford's own explanation.",
             "recording_guidance": "Authoritative; slow down on 'significantly lower cost'.", "loop": "If the problem is cost, why didn't EVs fix it?"},
            {"title": "Why the electric bet didn't save it", "starts_with": "So why didn't the electric conversion",
             "recording_guidance": "Explanatory; use the hands for 'full or half empty'.", "loop": "What does it cost to stop?"},
            {"title": "The bill and what stays", "starts_with": "Closing a factory isn't cheap either.",
             "recording_guidance": "Serious and plain through the figures; warmer on what stays.", "loop": "Is this just one company's mistake?"},
            {"title": "The objection and the verdict", "starts_with": "The strongest objection is that this",
             "recording_guidance": "Fair through the objection; slow and direct for the verdict.", "loop": "Watch the next European factory decision."},
        ],
        "description": "Ford announced on 1 Dec 2026 that it will end vehicle production at its Cologne Niehl plant in June 2028, affecting about 2,300 jobs, after converting the plant to build electric cars. Why didn't the electric bet save it? This documentary walks through Ford's own reasons (European losses, labour, energy and regulatory costs, and lower-cost Chinese rivals), the economics of fixed costs, the expected charges, what stays in Cologne, the strongest objection and what to watch next. Sources: Ford, CNBC, Electrek.",
        "hashtags": ["#Ford", "#AutoIndustry", "#ElectricVehicles", "#Manufacturing", "#Germany"],
        "counterarguments": [{"objection": "This is one company's strategic mistake, not an industry problem.",
                              "evidence": "Acknowledged in the script; Ford's stated reasons (energy, labour, regulation, Chinese competition) apply to every carmaker in Europe, but nothing here proves an industry-wide failure."}],
        "limitations": ["Business Wire original not opened (403); charges confirmed in Ford's 8-K (SEC EDGAR); 'mostly in 2028' is from CNBC",
                        "Electrek gives 1931 and nearly EUR 2 billion; Ford's own 2024 page says founded 1930 and a $2 billion investment, so the script says 'almost a century' and uses Ford's figure", "The fixed-cost explanation is general economic context, not a Ford statement",
                        "Outcome for workers beyond the 2025 severance plan unknown", "Freshness margin: Business Wire/Yahoo time 10:45 UTC is 37 minutes inside the window; Ford's 8-K gives 30 Nov as the date of the earliest event, the public announcement is 1 Dec"],
        "independence_note": "CNBC and Electrek independently reported the closure and its reasons; CNBC adds the charge figures.",
        "future": {"proven": "Ford will end vehicle production at Cologne Niehl in June 2028, affecting about 2,300 positions, with charges of up to $2.2 billion expected.",
                   "unsolved": "What replaces car production at the site, and how the affected workers fare under the agreed severance plan.",
                   "next_milestone": "Ford's fourth-quarter 2026 results, with about $500 million of the charges, and the redevelopment task force's plan.",
                   "success_looks_like": "A negotiated transition and a clear plan for the Niehl site.",
                   "could_prevent": "Labour disputes or a failure to find new uses for the site."},
        "renewals": renewals(sc, [("So the real question is this.", "turning point"), ("And then it names a rival directly.", "contradiction"),
                                  ("So why didn't the electric conversion", "turning point"), ("A car plant carries heavy fixed costs", "mechanism reveal"),
                                  ("Ford's own filings show that Model e", "surprising number"), ("Closing a factory isn't cheap either.", "unexpected obstacle"),
                                  ("In other words, Ford is choosing", "meaningful consequence"), ("Not everything leaves Cologne, though.", "result that challenges expectations"),
                                  ("The strongest objection is that this", "contradiction"), ("If other European carmakers start", "meaningful consequence")]),
        "research_brief": brief_from_md("ford-cologne-niehl-ends-car-production", "The creator explains the economics behind industrial headlines and follows them as they spread."),
        "revision_log": [{"weakness": "A '10,000 euro per-vehicle cost gap' figure appeared only in a search aggregator", "change": "Not used; only Ford's qualitative statement is quoted"},
                         {"weakness": "Draft ending said electric cars 'didn't fail', an oversimplification", "change": "Rewritten around ambition and the cost gap Ford itself named"}],
    }


# ======================================================================================================== DOC 2 Amazon Discovery Labs
def doc_2() -> dict:
    sc = Script("doc_2")
    return {
        "id": "doc_2", "kind": "youtube", "number": 2, "date": DATE,
        "version": "v1 (written to V9.1; no discoveries claimed; funding figures attributed to TNW)",
        "topic": "Amazon Discovery Labs: up to $100 million for robot labs where AI chooses the next experiment",
        "event_date": "2026-12-01 (AWS re:Invent announcement); TNW report 2026-12-02",
        "evidence_file": "amazon-discovery-labs-lila.evidence.json", "series": "Science Fiction Becoming Reality",
        "freshness": {"development_type": "new announcement", "published_at": "2026-12-02T09:47:00Z",
                      "development": "Amazon announced Amazon Discovery Labs with Lila Sciences at AWS re:Invent on 1 Dec 2026 (page dated 1 Dec, time not printed); TNW reported it at 09:47 UTC on 2 Dec, inside the window.",
                      "evidence": ["adl-1", "adl-2"],
                      "editorial_reason": "Amazon's in-window announcement puts real money behind AI-run robotic labs, turning 'AI that does science' from a slogan into a programme with named targets."},
        "titles": ["Amazon Is Paying Robots to Do Science. Will It Work?", "Inside Amazon's $100 Million Bet on Self-Driving Labs",
                   "Can an AI-Run Lab Discover a New Material?"],
        "thumbnail_text": "ROBOTS DOING SCIENCE?",
        "central_question": "Can a lab run by a machine actually discover something useful, or does it just guess faster?",
        "rate_wpm": 135, "clean": sc.clean,
        "performance": {"opening_expression": "Intrigued, a slight lean in.",
                        "opening_energy": "Medium, curious.",
                        "emotional_progression": "Intrigue → patient explanation of old-style discovery → energy at the loop → wonder at the quantum target → scrutiny of Lila → sober business detail → fair scepticism → clear test.",
                        "emphasis": ["up to 100 million", "every next experiment", "useful", "quantum computers", "science that runs itself", "real-world", "Nothing", "real data centre"],
                        "pauses": ["after the central question", "before 'Now the strongest objection.'", "before the final two lines"],
                        "pace": "About 135 words a minute; slower on the loop and the test.",
                        "eye_contact": "Lens for questions and the verdict; notes for the four targets.",
                        "closing_expression": "Direct, a small confident nod.", "closing_delivery": "Plain and memorable; two short lines."},
        "annotated": annotate(sc, {1: "[Curious]", "So here's the question worth asking.": "[Brief pause]", "To see why anyone would try this": "[Reflective]",
                                   "Amazon describes its answer as a loop": "[Increase energy]", "And the most unusual target": "[Surprised]",
                                   "So who is Lila?": "[Investigative]", "Amazon has also set a high bar": "[Authoritative]",
                                   "Now the strongest objection.": "[Serious]", "So what is actually proven?": "[Slow down]",
                                   "Look for what ended up": "[Hold eye contact]"}),
        "hooks": hooks([
            ("Amazon's new bet, worth up to 100 million dollars: labs where an AI picks every next experiment.", [9, 9, 8, 9, 8, 7, 8, 9]),
            ("Up to $100 million, four problems, and robots running the experiments.", [7, 7, 8, 7, 6, 5, 7, 8]),
            ("Amazon says an AI will pick the experiments and Lila's robots will run them.", [7, 8, 9, 7, 6, 5, 8, 8]),
            ("Teaching a robot lab to choose its own next experiment is the hard part.", [7, 7, 7, 8, 7, 5, 7, 8]),
            ("Amazon wants new materials, and it's asking a machine to find them.", [8, 8, 8, 8, 7, 6, 8, 8]),
            ("Amazon has committed up to $100 million to AI-run labs.", [6, 8, 9, 6, 5, 5, 8, 7]),
            ("The next coolant in your cloud provider's data centre might be found by a robot.", [7, 7, 6, 7, 7, 6, 7, 7]),
            ("A startup wants science to run itself, and Amazon is funding the test.", [8, 8, 7, 8, 7, 6, 8, 8]),
            ("One of Amazon's targets is a flaw that breaks quantum computers.", [8, 8, 7, 8, 8, 6, 8, 8]),
            ("For centuries, chemists chose the next experiment. Now an AI will.", [8, 8, 5, 8, 7, 6, 8, 8], "'for centuries' and 'now an AI will' overstate the programme"),
            ("The slowest part of discovery isn't the experiment. It's the decision.", [8, 8, 7, 9, 8, 6, 8, 9]),
            ("AI has discovered new materials for Amazon.", [9, 8, 1, 7, 5, 6, 9, 3], "false: nothing has been discovered yet"),
            ("The secret is a loop: the AI proposes, the robots test, the AI learns.", [7, 8, 9, 7, 6, 5, 7, 8]),
            ("Nothing has been discovered yet, and the money is only a ceiling.", [6, 8, 9, 7, 6, 5, 8, 7]),
            ("If this loop finds one useful material, labs may never work the same way.", [7, 8, 6, 8, 6, 6, 8, 8], "'never the same' overstates"),
        ]),
        "winner_reason": "Highest acceptable total (67/80). It states the money, the mechanism and the novelty in one sentence, with 'up to' kept. A hook claiming discoveries was rejected as false; the 'slowest part' idea is used in chapter two.",
        "topic_scores": topic([
            (8, "Announced at re:Invent on 1 Dec 2026; TNW's in-window report 09:47 UTC 2 Dec."),
            (8, "AI moving from text to physical experiments affects science and industry worldwide."),
            (8, "A cloud giant funding autonomous materials labs is new."),
            (7, "Wonder at machine-run science, balanced by scepticism."),
            (9, "Can a machine discover? The documentary is built on that question."),
            (7, "Lila's CEO and Amazon's chief scientist give human voices to the ambition."),
            (8, "The propose-test-learn loop explained step by step."),
            (7, "Up to $100 million, four targets, $550 million raised, second half of 2027."),
            (8, "Amazon's announcement opened; TNW independently reported it."),
            (8, "'Robots doing science' is highly shareable when framed honestly."),
            (8, "Robotic labs, samples and data centres are very visual."),
            (8, "The first real discovery is a natural follow-up to promise viewers."),
            (9, "Fits the creator: separating AI ambition from AI results."),
        ]),
        "rules": rules(sc, {
            1: ([1], "Opens on an AI deciding experiments, not on a product name or conference."),
            2: ([1], "Bold but sourced: up to $100 million for AI-and-robot labs, from Amazon's announcement."),
            3: (["Kommy Weldemariam", "Its chief executive, Geoffrey"], "Authority from Amazon's chief scientist for sustainability and Lila's CEO."),
            4: ([1, "TNW reports that it has raised"], "Specific numbers: up to $100 million and Lila's reported $550 million raised."),
            5: (["So here's the question worth asking.", "Can a lab run by a machine"], "Central question posed early and answered in the verdict."),
            6: (["Its chief executive, Geoffrey"], "Human protagonist: Lila's chief executive, Geoffrey von Maltzahn."),
            7: (["That idea, science that runs itself"], "The ambition named plainly: science that runs itself, as Lila's chief executive describes it."),
            8: (["The slowest part isn't the test itself."], "The difficulty: the long chain of human decisions between experiments."),
            9: (["Amazon has also set a high bar", "Nothing has been discovered yet."], "Stakes: success means materials that work at scale, and none exist yet."),
            10: (["First, an AI model proposes", "Then Lila's robotic labs run it.", "Then the result goes back"], "Mechanism: propose, run, feed back, in a continuous loop."),
            11: (["And the most unusual target"], "Revelation: one target is the material flaws behind quantum computer errors."),
            12: (["Amazon describes its answer as a loop", "Other companies are due to get access"], "Verified facts: the programme's design and access plan, from Amazon's own announcement."),
            13: (["If this loop produces"], "Conditional future: if it yields a material Amazon uses, labs become a tool."),
            14: (["Don't count how many", "Look for what ended up"], "Payoff: answers the central question with a clear test, real use, not experiment counts."),
            15: (["Look for what ended up"], "Earned follow: viewers get a reusable test for every AI-science claim."),
        }),
        "gates": {
            "1": {"evidence": f"Coverage reported the money; this documentary explains the loop and sets a test for success, as in {sc.q('Amazon has also set a high bar')}", "result": "PASS"},
            "2": {"evidence": f"Loops renew through {sc.q('So who is Lila?')} and {sc.q('Now the strongest objection.')} after the central question.", "result": "PASS"},
            "3": {"evidence": f"The described programme and targets come first; prediction is conditional, {sc.q('If this loop produces')}", "result": "PASS"},
            "4": {"evidence": f"The opening question (discovery or faster guessing?) is answered by {sc.q('Look for what ended up')}", "result": "PASS"},
            "5": {"evidence": f"The close {sc.q("Don't count how many")} gives viewers the creator's own test for AI science claims.", "result": "PASS"},
            "6": {"evidence": "Documentary English with short sentences, attributed figures, a fair objection chapter, and no anchor phrases or generic calls to action.", "result": "PASS"},
        },
        "claims": claims(sc, [
            (1, ["adl-1", "adl-2"], "announcement", "2026-12-01"),
            ("Amazon announced it at its AWS re:Invent", ["adl-1", "adl-2"], "announcement", "2026-12-01"),
            ("It's new physical materials", ["adl-3"], "announcement", "2026-12-01"),
            ("First, an AI model proposes", ["adl-4"], "announcement", "2026-12-01"),
            ("Then Lila's robotic labs run it.", ["adl-4"], "announcement", "2026-12-01"),
            ("Then the result goes back", ["adl-4"], "announcement", "2026-12-01"),
            ("Amazon has named four problems", ["adl-3"], "announcement", "2026-12-01"),
            ("And the most unusual target", ["adl-3"], "announcement", "2026-12-01"),
            ("According to TNW, the company was founded", ["adl-6", "adl-10"], "historical fact", "2023"),
            ("TNW reports that it has raised", ["adl-11", "adl-10", "adl-6"], "historical fact", "2026-12-02", {"domain": "finance", "finance_type": "historical result"}),
            ("Its chief executive, Geoffrey", ["adl-7"], "announcement", "2026-12-01"),
            ("Kommy Weldemariam", ["adl-8"], "announcement", "2026-12-01"),
                        ("Other companies are due to get access", ["adl-5"], "forecast", "2026-12-01"),
            ("Amazon has published no numbers", ["adl-4", "adl-1"], "announcement", "2026-12-01"),
        ]),
        "chapters": [
            {"title": "An AI that chooses the experiment", "starts_with": "Amazon's new bet",
             "recording_guidance": "Curious; land the central question and hold the lens.", "loop": "Discovery, or faster guessing?"},
            {"title": "Why discovery is slow", "starts_with": "To see why anyone would try this",
             "recording_guidance": "Reflective, slower; this is the context chapter.", "loop": "What if the decisions were automated?"},
            {"title": "The loop and the targets", "starts_with": "Amazon describes its answer as a loop",
             "recording_guidance": "Lift energy on the loop; a beat of surprise at quantum computers.", "loop": "Who built these robot labs?"},
            {"title": "Lila and the rules of success", "starts_with": "So who is Lila?",
             "recording_guidance": "Investigative; separate Amazon's words from TNW's and Reuters' reporting clearly.", "loop": "Has anything been found?"},
            {"title": "The objection and the test", "starts_with": "Now the strongest objection.",
             "recording_guidance": "Fair and serious; slow down for the final test.", "loop": "Watch for the first material in real use."},
        ],
        "description": "Amazon announced Amazon Discovery Labs at AWS re:Invent on 1 Dec 2026: up to $100 million for labs where an AI proposes the next experiment and Lila Sciences' robots run it. This documentary explains why materials discovery is slow, how the propose-test-learn loop works, the four launch targets (data-centre cooling, lower-carbon fuels, heat-sealable packaging coatings and quantum-computer material flaws), who Lila is, what counts as success, the strongest objection and the test to apply. Sources: Amazon, Lila Sciences, TNW, Reuters.",
        "hashtags": ["#AI", "#Amazon", "#MaterialsScience", "#Robotics", "#AutonomousLabs"],
        "counterarguments": [{"objection": "Nothing has been discovered; up to $100 million is a ceiling and no throughput is published.",
                              "evidence": "Stated in the script; Amazon's page gives no experiment counts and nothing has been found yet."}],
        "limitations": ["No discoveries yet; up to $100 million is a commitment ceiling, not spend", "No throughput numbers published",
                        "Lila's funding, valuation and founding details come from TNW (Tier 2), not Lila's filings",
                        "Andy Perkins' reported statement that discoveries will belong to Amazon was dropped from the script: the Reuters original could not be opened (TNW and a Tier-3 site only)", "The context about how discovery is usually done is general background, not from today's sources"],
        "independence_note": "TNW (Tier 2) independently reported the programme and cites a Reuters interview; no independent lab results exist yet.",
        "future": {"proven": "A commitment of up to $100 million, a partnership with Lila Sciences' robotic labs and four named launch targets.",
                   "unsolved": "Whether the loop produces a material that works at full scale.",
                   "next_milestone": "Outside companies' access in the second half of 2027, and the first validated material.",
                   "success_looks_like": "A new coolant, fuel or coating that Amazon actually deploys.",
                   "could_prevent": "Materials that work in the lab but not at scale, or labs that cannot test the right properties."},
        "renewals": renewals(sc, [("To see why anyone would try this", "turning point"), ("The slowest part isn't the test itself.", "result that challenges expectations"),
                                  ("Amazon describes its answer as a loop", "mechanism reveal"), ("And the most unusual target", "surprising number"),
                                  ("So who is Lila?", "turning point"), ("TNW reports that it has raised", "surprising number"),
                                  ("Other companies are due to get access", "meaningful consequence"), ("Now the strongest objection.", "contradiction"),
                                  ("A loop that runs fast in the wrong direction", "unexpected obstacle"), ("If this loop produces", "meaningful consequence")]),
        "research_brief": brief_from_md("amazon-discovery-labs-lila", "The creator separates AI ambition from AI results in science, and follows promises until they produce something real."),
        "revision_log": [{"weakness": "Draft said robots 'don't stop at night', which no source states", "change": "Removed the line from the script"},
                         {"weakness": "Draft claimed AI science had been 'promised for years' with slow results, an unsourced generalisation", "change": "Objection rewritten around the verifiable fact that nothing has been discovered yet"}],
    }


def package_json() -> dict:
    cand = []
    for f in ("candidates_A.json", "candidates_B.json"):
        p = PKG / "research" / f
        if p.exists():
            data = json.loads(p.read_text(encoding="utf-8"))
            cand += data if isinstance(data, list) else data.get("candidates", [])
    return {
        "date": DATE, "spec": "V9.1 (editorial/v9-policy.md)", "research_window": WINDOW,
        "test_run": "Isolated end-to-end test of config/scheduled_task_prompt.md on branch claude/v9-1-e2e-test; replaces the earlier 2 Dec package on this branch only",
        "recommended": "reel_1",
        "recommendation_reason": "The Canada breach is the best-corroborated story of the day (government primary plus three independent outlets), it is squarely about AI's real-world impact, and the script models the creator's strongest habit: separating what AI is suspected of from what is proven.",
        "ranking": [{"rank": 1, "id": "reel_1", "why": "three independent outlets plus a government primary; AI-security angle with honest limits"},
                    {"rank": 2, "id": "reel_2", "why": "clear, visual record with a useful twist (the low speed); company-reported"},
                    {"rank": 3, "id": "reel_3", "why": "strong reframing of AI's power bottleneck; primary-only, tenant unnamed"},
                    {"rank": 4, "id": "reel_4", "why": "battery deal with honest target framing; partner unnamed, no timeline"},
                    {"rank": 5, "id": "reel_5", "why": "vendor speed claim at a prepared site; approximate timestamp, same event as the earlier Kyber story"}],
        "documentaries": ["doc_1", "doc_2"],
        "dropped": [{"slug": "tyvak-lide-5g-cubesat", "reason": "company-only claims, no numbers, publication time uncertain (page shows date only)"},
                    {"slug": "proception-pro-1", "reason": "single trade outlet; company pages do not show the figures; not verified"}],
        "candidate_pool_size": len(cand),
        "notes": "Candidate pools: research/candidates_A.json and candidates_B.json. Scores are editorial judgements, not predictions.",
    }


def main() -> int:
    out = PKG / "content"
    out.mkdir(exist_ok=True)
    for fn in (reel_1, reel_2, reel_3, reel_4, reel_5, doc_1, doc_2):
        d = fn()
        (out / f"{d['id']}.json").write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (PKG / "package.json").write_text(json.dumps(package_json(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("content written:", sorted(p.name for p in out.glob("*.json")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
