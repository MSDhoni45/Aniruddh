"""Builds daily/2026-11-29/package.json under GCI-8 (package scheme v12; scoring v7) for run 2026-11-29-manual-221740.
Template for the non-editorial fields: the archived V5.0 package (previous_college-board-ai-breach-css-profile/package.json).
Run: python3 daily/2026-11-29/build_package.py daily/2026-11-29/package.json"""
import copy
import json
import sys

BASE = "/home/user/Aniruddh/influnexus-creator-os/"
PREV = BASE + "daily/2026-11-29/previous_college-board-ai-breach-css-profile/package.json"
TPL = json.load(open(PREV))
W = {"start_utc": "2026-11-28T16:47:40+00:00", "end_utc": "2026-11-29T16:47:40+00:00",
     "start_ist": "2026-11-28T22:17:40+05:30", "end_ist": "2026-11-29T22:17:40+05:30", "hours": 24}
RET = "2026-11-29T16:50:00+00:00"

# ---------------------------------------------------------------- sources (all opened directly with curl, 16:30-16:55 UTC)
NASA_LAUNCH = "https://www.nasa.gov/blogs/spacestation/2026/11/29/cygnus-xl-cargo-craft-launches-atop-falcon-9-rocket-to-resupply-crew/"
NASA_COV = "https://www.nasa.gov/news-release/nasa-sets-coverage-for-northrop-grumman-crs-25-launch-prelaunch/"
NASA_OVW = "https://www.nasa.gov/missions/station/nasas-northrop-grumman-crs-25-mission-overview/"
NASA_1124 = "https://www.nasa.gov/blogs/spacestation/2026/11/24/crew-awaits-thanksgiving-day-delivery-as-another-cargo-craft-nears-launch/"
NASA_FACTS = "https://www.nasa.gov/international-space-station/space-station-facts-and-figures/"
NASA_A13 = "https://www.nasa.gov/missions/apollo/apollo-13-the-successful-failure/"
NASA_LM = "https://www.nasa.gov/history/50-years-ago-the-apollo-lunar-module/"
NG_NG25 = "https://www.northropgrumman.com/what-we-do/space/missions/nasa-commercial-resupply-mission-ng-25"
NG_CYG = "https://www.northropgrumman.com/what-we-do/space/spacecraft/cygnus"
SPACECOM = "https://www.space.com/space-exploration/launches-spacecraft/spacex-falcon-9-launch-cygnus-xl-cargo-spacecraft-crs-ng-25"


def E(url, date, outlet, kind="primary"):
    return {"url": url, "kind": kind, "access": "opened", "date": date, "outlet": outlet}


EV = {
 "launch": E(NASA_LAUNCH, "2026-11-29", "NASA Space Station blog, 29 Nov 2026 11:19 a.m. EST: Cygnus XL Cargo Craft Launches Atop Falcon 9 Rocket to Resupply Crew"),
 "cov": E(NASA_COV, "2026-11-18", "NASA news release, 18 Nov 2026: NASA Sets Coverage for Northrop Grumman CRS-25 Launch, Prelaunch"),
 "ovw": E(NASA_OVW, "2026-11-24", "NASA, 24 Nov 2026: NASA's Northrop Grumman CRS-25 Mission Overview"),
 "b1124": E(NASA_1124, "2026-11-24", "NASA Space Station blog, 24 Nov 2026: Crew Awaits Thanksgiving Day Delivery as Another Cargo Craft Nears Launch"),
 "facts": E(NASA_FACTS, "2024-07-16", "NASA: Space Station Facts and Figures (updated 16 Jul 2024)", "reference"),
 "a13": E(NASA_A13, "2020-04-06", "NASA history: Apollo 13, The Successful Failure (6 Apr 2020)", "reference"),
 "lm": E(NASA_LM, "2018-01-22", "NASA history: 50 Years Ago, The Apollo Lunar Module (22 Jan 2018)", "reference"),
 "ng25": E(NG_NG25, "2026-11-10", "Northrop Grumman: NASA Commercial Resupply Mission NG-25 (page dated 10 Nov 2026)"),
 "cyg": E(NG_CYG, "2026-11-10", "Northrop Grumman: Cygnus Spacecraft (page dated 10 Nov 2026)"),
 "spacecom": E(SPACECOM, "2026-11-29", "Space.com (Mike Wall), 29 Nov 2026, updated 11 a.m. ET with the successful launch", "news"),
}


def CL(i, text, sup, ev, event_date, classification, corroboration, limitations, risk="high", sattr=None, **kw):
    c = {"id": i, "text": text, "status": "CONFIRMED", "in_script": True, "central": True, "retrieved_at": RET,
         "event_date": event_date, "risk": risk, "evidence": ev, "supporting_evidence": sup,
         "primary_source": ev[0]["url"], "source_title": ev[0]["outlet"], "supporting_source": ev[-1]["url"],
         "source_date": ev[0]["date"], "confidence": "HIGH", "access": "opened", "quote": False, "wording_verified": True,
         "classification": classification, "corroboration": corroboration, "limitations": limitations}
    if sattr:
        c["attribution"], c["script_attribution"] = sattr, sattr
    c.update(kw)
    return c


claims = [
 CL("c1", "Cygnus XL is not designed to return: NASA says it will stay at the station until May 2027, then depart with several thousand pounds of disposal items and burn up during re-entry",
    "NASA (18 Nov): 'The spacecraft is scheduled to remain at the orbiting laboratory until May 2027, then depart with several thousand pounds of disposal items and other unneeded cargo, burning up harmlessly during re-entry.' Space.com (29 Nov): 'will stay docked to the ISS until May 2027, when it will be loaded up with thousands of pounds of trash and sent to burn up in Earth's atmosphere ... Only Dragon is reusable.'",
    [EV["cov"], EV["spacecom"]], "2027-05", "announcement",
    "Space.com's independent launch report (29 Nov 2026) gives the same May 2027 departure and burn-up plan.",
    "A plan, not an outcome: the departure date can move; 'May 2027' is NASA's schedule as of 18-29 Nov 2026."),
 CL("c2", "Northrop Grumman's Cygnus XL, the larger, more cargo-capable Cygnus, launched on Sunday 29 Nov 2026 carrying about 11,000 pounds of science and cargo",
    "NASA (29 Nov): 'At 10:47 a.m. EST, approximately 11,000 pounds of scientific investigations and cargo launched to the International Space Station aboard Northrop Grumman's Cygnus XL spacecraft'. NASA overview (24 Nov): 'the third flight of the company's Cygnus XL, the larger, more cargo-capable version of the company's solar-powered spacecraft.' Space.com: 'launched more than 5 tons of cargo ... Everything went well.'",
    [EV["launch"], EV["ovw"], EV["spacecom"]], "2026-11-29", "demonstrated achievement",
    "Space.com (29 Nov) independently reports the 10:47 a.m. EST liftoff and 'more than 5 tons of cargo'; Northrop Grumman's NG-25 page gives the same 11,000 pounds.",
    "Cargo mass is NASA's approximate figure; Space.com says Cygnus XL carries 'about 30%' more than the previous version, NASA only 'more cargo-capable', so no percentage is used on air."),
 CL("c3", "The spacecraft is named the S.S. James 'Jim' A. Lovell, after the Apollo 13 commander",
    "NASA (18 Nov): 'Northrop Grumman named the spacecraft the S.S. James “Jim” A. Lovell in honor of the former NASA astronaut. Lovell flew four missions, including ... the Apollo 13 mission around the Moon.' Northrop Grumman: 'Meet NG-25: The S.S. James “Jim” A. Lovell'. Space.com: 'It's called the S.S. James \"Jim\" A. Lovell'.",
    [EV["ng25"], EV["cov"], EV["spacecom"]], "2026-11-29", "announcement",
    "NASA's release and Space.com's 29 Nov report independently confirm the name.",
    "None material; naming is the company's own decision.", risk="low"),
 CL("c4", "On Apollo 13 (April 1970), after an oxygen tank exploded, the crew survived using the lunar module Aquarius as a lifeboat; the lunar module was built by Grumman",
    "NASA (Apollo 13, The Successful Failure): 'the explosion of oxygen tank number two ... The immediate response plan was to enter what was known as “lifeboat mode.” Here, the lunar module, Aquarius became central ... Aquarius' full oxygen tank and descent engine both proved critical in keeping the crew alive and returning them to Earth.' NASA (Apollo Lunar Module): 'Lunar Module (LM), built by the Grumman Corporation in Bethpage, NY'. Northrop Grumman: 'the crew used the Northrop Grumman-built lunar module as a lifeboat'.",
    [EV["a13"], EV["lm"], EV["ng25"]], "1970-04-13", "historical fact",
    "Two NASA history pages (independent of the company) confirm the lifeboat role and that Grumman built the lunar module; Northrop Grumman's page says the same.",
    "Historical; 'Grumman' was Grumman Aircraft Engineering Corporation, which later became part of Northrop Grumman (company page wording 'Northrop Grumman-built').", risk="low"),
 CL("c5", "Cygnus is uncrewed and flies an autonomous rendezvous to a station that travels at about five miles per second",
    "Northrop Grumman (Cygnus): 'guidance and navigation components that allow for fully autonomous rendezvous operations'. Space.com: 'Northrop Grumman's robotic Cygnus XL freighter'. NASA facts: 'traveling at a speed of five miles per second, orbiting Earth about every 90 minutes.'",
    [EV["cyg"], EV["facts"], EV["spacecom"]], "2026-11-29", "demonstrated achievement",
    "NASA's station facts (speed) and Space.com (robotic freighter) independently support the two halves; autonomy is Northrop Grumman's description of its own avionics.",
    "'Five miles a second' is NASA's rounded figure; the final metres are flown under crew and ground oversight before capture.", risk="low"),
 CL("c6", "After it arrives, astronauts capture Cygnus with the station's Canadarm2 robotic arm, then ground controllers install it on the Unity module",
    "NASA overview: 'astronauts aboard the space station will use the Canadarm2 to grapple the spacecraft before ground controllers robotically install it to the Unity module's Earth-facing port'. Space.com: 'will capture Cygnus using the station's Canadarm2 robotic arm'.",
    [EV["ovw"], EV["spacecom"]], "2026-12-01", "announcement",
    "Space.com (29 Nov) describes the same capture plan independently.",
    "The capture has not happened yet; it is the planned procedure."),
 CL("c7", "The 29 Nov launch went to plan and Cygnus XL was deployed into orbit on schedule",
    "NASA (29 Nov): 'approximately 11,000 pounds of scientific investigations and cargo launched ... aboard Northrop Grumman's Cygnus XL'. Space.com (29 Nov): 'Everything went well ... the rocket's upper stage deployed Cygnus XL into low Earth orbit a little less than 15 minutes after liftoff, also on schedule.'",
    [EV["launch"], EV["spacecom"]], "2026-11-29", "demonstrated achievement",
    "NASA's launch post and Space.com's independent report agree.",
    "Solar-array deployment and later engine burns were not confirmed in the sources read at 16:55 UTC; the script claims only orbit."),
 CL("c8", "If all goes to plan, astronauts Jessica Watkins and Luke Delaney will capture Cygnus on Tuesday 1 Dec 2026",
    "NASA (29 Nov): 'NASA astronauts Jessica Watkins and Luke Delaney will capture Cygnus using the station's Canadarm2 robotic arm at approximately 2:35 a.m.' (Tuesday, Dec. 1). Space.com: 'The Cygnus will arrive at the ISS on Tuesday (Dec. 1), if all goes according to plan.'",
    [EV["launch"], EV["spacecom"]], "2026-12-01", "forecast",
    "NASA's schedule and Space.com's report agree on Tuesday 1 Dec.",
    "A schedule: rendezvous problems or station priorities can delay capture; re-check before recording."),
 CL("c9", "The station has a crew of seven (Expedition 75), whom Cygnus helps supply alongside other cargo ships",
    "NASA (24 Nov): 'the seven Expedition 75 crew members stayed busy on Tuesday'. NASA facts: 'An international crew of seven people live and work'. Space.com: 'Cygnus XL is one of four robotic resupply vehicles that currently service the ISS'. NASA overview: 'In addition to food, supplies, and equipment for the crew'.",
    [EV["b1124"], EV["facts"], EV["spacecom"]], "2026-11-24", "official statistic",
    "Space.com (29 Nov) confirms Cygnus is one of four resupply vehicles; crew size from two NASA pages.",
    "Crew size changes with handovers; the script says 'helps supply' because Progress, HTV-X and Dragon also resupply the station."),
]

script = ("This spaceship is built never to come home.\n\n"
          "Northrop Grumman's bigger Cygnus XL launched with about 11,000 pounds of supplies.\n\n"
          "It's named after Jim Lovell, whose Apollo 13 crew survived in Grumman's lunar module.\n\n"
          "Unpiloted, it must reach a station moving five miles a second.\n\n"
          "It flies itself close; then a robotic arm grabs it.\n\n"
          "It reached orbit on time; if all goes well, the catch is Tuesday.\n\n"
          "Next May, it leaves full of trash and burns up.\n\n"
          "Lovell's lifeboat brought three home; this one helps supply seven crew.\n\n"
          "I break down launch engineering; I'm tracking Tuesday's catch.")
hook = "This spaceship is built never to come home."
CR = ("accuracy", "clarity", "curiosity", "specificity", "emotional", "comprehension")
HK = [  # (text, GCI-8 technique, V7 approach, scores)
 (hook, "bold claim + payoff", "contradiction", (10, 9, 9, 7, 8, 9)),
 ("11,000 pounds just left Florida, and none of it returns.", "numerical claim + payoff", "unexpected consequence", (6, 8, 8, 9, 6, 8)),
 ("NASA's newest delivery carries an Apollo 13 name.", "credibility + numbers", "major product reveal", (9, 8, 7, 7, 7, 8)),
 ("No pilot, and the station moves five miles a second.", "impossible challenge + solution", "surprising capability", (9, 8, 8, 8, 6, 8)),
 ("A lifeboat company now builds space garbage trucks.", "contradiction", "contradiction", (6, 7, 8, 5, 7, 7)),
 ("Sunday's launch went perfectly. That was the easy part.", "achievement", "surprising capability", (8, 8, 8, 4, 6, 8)),
 ("Everything you eat in orbit arrives like this.", "personal relevance", "practical discovery", (6, 7, 7, 4, 6, 8)),
 ("Northrop Grumman built a bigger Cygnus to carry more.", "ambition", "major product reveal", (9, 8, 5, 6, 4, 8)),
 ("This cargo ship carries a hidden Apollo 13 story.", "discovery", "unexpected consequence", (9, 8, 8, 6, 7, 8)),
 ("Apollo 13's lifeboat and this ship share a builder.", "historical comparison", "unexpected consequence", (8, 8, 8, 7, 7, 8)),
 ("The best spaceship here is the one that burns up.", "counterintuitive result", "contradiction", (8, 8, 9, 5, 7, 8)),
 ("We picture astronauts docking. Here, an arm catches it.", "prediction versus reality", "unusual demonstration", (8, 8, 7, 6, 5, 8)),
 ("Nobody steers this ship to the space station.", "hidden mechanism", "surprising capability", (8, 8, 8, 5, 6, 8)),
 ("Only one ISS cargo ship is reusable. Not this one.", "unexpected limitation", "contradiction", (9, 8, 7, 7, 5, 8)),
 ("Moon bases will need deliveries like Tuesday's catch.", "future consequence", "important warning", (6, 7, 6, 4, 5, 7)),
 ("A ship named for a survivor is designed to burn.", "contradiction", "contradiction", (9, 8, 9, 6, 8, 8)),
]
hooks = [{"text": t, "technique": tech, "structure": tech, "approach": a, **dict(zip(CR, sc))} for t, tech, a, sc in HK]

# ---------------------------------------------------------------- candidates (V7 scoring); the winner first
KEYS = ("broad_relevance", "surprise", "usefulness", "social_momentum", "visual", "consequence", "discussion", "timeliness")
HEAD = ("Northrop Grumman's Cygnus XL cargo ship, named the S.S. Jim Lovell after Apollo 13's commander, launched on a Falcon 9 "
        "with about 11,000 pounds for the space station; capture planned for Tuesday 1 Dec")


def cand(headline, cat, pub, src, claim, status, scores, hold=None, conf="MEDIUM", **kw):
    vs = {"CONFIRMED": "VERIFIED", "INDEPENDENTLY REPORTED": "PARTLY VERIFIED", "COMPANY-CLAIMED": "PARTLY VERIFIED",
          "PRELIMINARY": "UNVERIFIED", "SPECULATIVE": "UNVERIFIED"}[status]
    d = {"headline": headline, "category": cat, "topic_type": "BREAKING", "published_at": pub, "original_source": src,
         "main_claim": claim, "verification_status": vs, "why_it_matters": claim[:200], "potential_hook": headline[:100],
         "target_audience": "global technology audience", "uncertainty": kw.pop("uncertainty", "not verified beyond the report"),
         "evidence_confidence": conf, "already_covered": False, "claim_status": status, "latest_development": claim,
         "audience_relevance": "global technology audience", "practical_usefulness": kw.pop("usefulness", "limited"),
         "visual_potential": kw.pop("visual_potential", "headline and screenshot graphics"),
         "potential_controversy": kw.pop("controversy", "none noted"),
         "x_signal": {"status": "NOT VERIFIED", "posts": [], "discussion_evidence": [src]},
         "scores": dict(zip(KEYS, scores))}
    if hold:
        d["hold_reason"] = hold
    d.update(kw)
    return d


NOTRUN = "not verified to RUNBOOK step 2 in this run (ranked below the leader for the GCI-8 layers; read from feeds and front pages only)"
winner = cand(HEAD, "SPACE", "2026-11-29T16:19:16+00:00", NASA_LAUNCH,
              "Cygnus XL (NG-25) launched 29 Nov 2026 10:47 a.m. EST on a Falcon 9 with about 11,000 lb; named S.S. James 'Jim' A. Lovell; capture by Canadarm2 planned 1 Dec; it will burn up on re-entry after May 2027.",
              "CONFIRMED", (7, 7, 4, 3, 9, 6, 6, 10), conf="HIGH",
              uncertainty="Capture is scheduled, not done; solar-array deployment not yet confirmed in the sources read.",
              usefulness="Explains how the station is supplied and why cargo ships are disposable",
              visual_potential="NASA launch footage and photos (public domain, NASA media guidelines), Canadarm2 capture imagery, Apollo 13 archive",
              controversy="none",
              signals=[{"platform": "primary", "url": NASA_LAUNCH, "title": "NASA: Cygnus XL Cargo Craft Launches Atop Falcon 9 Rocket to Resupply Crew",
                        "retrieved_at": RET, "access": "DIRECTLY OBSERVED", "engagement": {"basis": "unknown"}},
                       {"platform": "news", "url": SPACECOM, "title": "Space.com: SpaceX Falcon 9 rocket launches private Cygnus XL cargo craft to the ISS",
                        "retrieved_at": RET, "access": "DIRECTLY OBSERVED", "engagement": {"basis": "unknown"}}])
winner["x_signal"]["discussion_evidence"] = [SPACECOM, "https://www.nasaspaceflight.com/2026/11/crs-ng-25-launch/"]

IE = "https://interestingengineering.com/"
SD = "https://www.sciencedaily.com/releases/2026/11/"
new = [
 cand("Plant-root-inspired adhesive with AI-read wireless sensor cuts microvascular anastomosis from 39 to under 9 minutes in rats (Science)",
      "HEALTHCARE & BIOTECH", "2026-11-29T14:52:00+00:00", IE + "science/plant-adhesive-trims-blood-vessel-repair",
      "Army Medical University (Chongqing) and University of Manitoba team: microneedle-interlocking adhesive joins 1 mm rat arteries 78% faster; battery-free sensor flags narrowing.",
      "INDEPENDENTLY REPORTED", (6, 8, 5, 2, 7, 7, 6, 4),
      hold="Science paper published before the window (12 Nov per a search excerpt of a Chinese report); the 29 Nov article is a re-report, not a new development; paper not opened; animal study only"),
 cand("Rubber-like semiconductor stretches 100% and survives 1,000 cycles without cracking", "SCIENCE", "2026-11-29T13:49:00+00:00",
      IE + "science/stretchable-rubberlike-semiconductor-1000-cycles", "Lab material for stretchable electronics; article page redirected and was not read.",
      "INDEPENDENTLY REPORTED", (4, 6, 3, 2, 5, 5, 4, 7), hold="article could not be opened (redirected to a section page); paper not identified"),
 cand("Autonomous crane control reaches 60 port machines, 26 container moves an hour", "ROBOTICS", "2026-11-29T12:00:00+00:00",
      IE + "transportation/autane-autonomous-control-port-cranes", "Company-reported deployment figures for automated port cranes.",
      "COMPANY-CLAIMED", (4, 5, 3, 2, 6, 5, 4, 7), hold="company-reported figures only; COMPANY-CLAIMED is not eligible"),
 cand("JUNO's 12-storey neutrino detector 700 m underground wins a structural engineering supreme award", "SCIENCE", "2026-11-29T14:44:00+00:00",
      IE + "culture/juno-neutrino-detector-wins-structural-awards-supreme-award", "Engineering award for China's JUNO detector.",
      "INDEPENDENTLY REPORTED", (5, 6, 2, 2, 8, 4, 4, 6), hold="article could not be opened (redirected to a section page); award body's own announcement not found or opened; award date unverified"),
 cand("Rocket, an Indian rival to Lovable and Replit, is shutting down", "AI", "2026-11-29T15:36:00+00:00",
      "https://techcrunch.com/2026/11/29/rocket-an-indian-rival-to-lovable-and-replit-is-shutting-down/",
      "AI app-builder startup closing (TechCrunch).", "INDEPENDENTLY REPORTED", (5, 5, 4, 2, 3, 5, 6, 8),
      hold=NOTRUN + "; single report and no ambition-to-result arc for the 15 layers"),
 cand("A single injection could lubricate joints and fight osteoarthritis for weeks", "HEALTHCARE & BIOTECH", "2026-11-29T08:26:00+00:00",
      SD + "261128010154.htm", "Preclinical joint-lubricant injection (university release).", "PRELIMINARY", (6, 6, 5, 2, 4, 6, 5, 7),
      conf="LOW", hold="preclinical; press-release repost only; paper not opened"),
 cand("Earth's plate-tectonic engine may have switched on 2.5 billion years ago", "SCIENCE", "2026-11-28T23:15:00+00:00",
      SD + "261128193114.htm", "Geology study (university release).", "PRELIMINARY", (4, 6, 1, 2, 4, 4, 4, 7),
      conf="LOW", hold="press-release repost only; paper not opened; not a technology story"),
]

old = [copy.deepcopy(c) for c in TPL["candidates"]]
old = [c for c in old if "Cygnus" not in c["headline"]]          # the earlier pre-launch listing is now the winner
for c in old:
    if c["headline"].startswith("College Board"):
        c["hold_reason"] = ("GCI-8 (from 29 Nov 22:2x IST): cannot carry the ambition and impossible-challenge layers with verified "
                            "sources (no documented attacker goal or engineering obstacle); delivered earlier today as the V5.0 package, now archived")
    else:
        c.setdefault("hold_reason", NOTRUN)
cands = [winner] + new + old

# ---------------------------------------------------------------- package
p = copy.deepcopy(TPL)
for k in ("quality_v11", "ending_gate", "story_engine", "quality_limitation", "fallback_reason", "rejected_drafts",
          "material_update_of", "scrutiny", "creator_request", "verification_report", "quality_v8"):
    p.pop(k, None)
LAYERS = {
 "pattern_interruption": ([1], "Opens on a contradiction: a spaceship deliberately built not to return."),
 "bold_claim": ([1], "States outright that the ship is designed never to come home; NASA's disposal plan backs it.", ["c1"]),
 "credibility": ([2, 3], "Names the builder and the mission's NASA-confirmed cargo, then the Apollo 13 record from NASA history.", ["c2", "c4"]),
 "numerical_specificity": ([2, 4], "About 11,000 pounds of supplies; a station moving five miles a second.", ["c2", "c5"]),
 "curiosity_gap": ([1, 3], "Why build a ship never to return, and why name it after Lovell? Both open loops resolve in sentences 7-8."),
 "protagonist": ([2], "Northrop Grumman's Cygnus XL team and the ship itself carry the story; Lovell is the human thread."),
 "ambition": ([2], "A bigger, more cargo-capable Cygnus built to haul more to the station per flight."),
 "impossible_challenge": ([4], "No pilot aboard, yet it must meet a target moving five miles every second."),
 "conflict_stakes": ([3, 4], "Survival stakes from Apollo 13, and the hard physics of catching a fast-moving station."),
 "mechanism": ([5], "How it works: autonomous approach, then capture by the station's robotic arm."),
 "unexpected_revelation": ([3, 7], "The Apollo 13 lifeboat came from the same company line; and the ship leaves full of trash to burn up."),
 "verified_result": ([6], "It reached orbit on schedule (NASA and Space.com).", ["c7"]),
 "future_prediction": ([6], "Conditional: 'if all goes well', capture on Tuesday."),
 "payoff": ([8], "Lovell's lifeboat brought three people home; his namesake's job is to keep seven people supplied, then disappear."),
 "follower_conversion": ([9], "A distinctive promise (launch engineering explained) plus a tracked follow-up on Tuesday's capture."),
}
editorial = {
 "kind": "short",
 "payoff": "Some of spaceflight's most important machines are built to disappear: Lovell's lifeboat brought three people home, and the ship carrying his name keeps a crew of seven supplied, then burns up with their trash.",
 "hook_promise": "Why a brand-new spaceship is deliberately built never to come home, and what that has to do with Apollo 13.",
 "payoff_decided_before_hook": True,
 "layers": {k: {"sentences": v[0], "how": v[1], **({"claims": v[2]} if len(v) > 2 else {})} for k, v in LAYERS.items()},
 "curiosity_renewals": [{"sentence": 3, "type": "turning point"}, {"sentence": 4, "type": "unexpected obstacle"},
                        {"sentence": 7, "type": "result that challenges expectations"}],
 "future": {"proven": "Cygnus XL launched on 29 Nov 2026 and reached orbit on schedule (NASA, Space.com).",
            "unsolved": "The rendezvous and capture have not happened yet; solar-array deployment was not confirmed in the sources read.",
            "next_milestone": "Canadarm2 capture by Jessica Watkins and Luke Delaney, about 2:35 a.m. EST Tuesday 1 Dec 2026 (13:05 IST).",
            "success_looks_like": "Capture and installation on Unity's Earth-facing port, then about 11,000 pounds unloaded for the crew.",
            "could_prevent": "A rendezvous or engine problem, a station scheduling conflict, or weather-free but orbital-traffic delays could push the capture."},
 "series": "How They Actually Did It",
 "return_reason": "I explain the engineering behind launches and technology headlines in under a minute, then come back with what actually happened.",
 "next_loop": {"opens": "Did Tuesday's robotic-arm capture of Cygnus XL go to plan?", "tracked": True},
 "gates": {
  "uniqueness": {"pass": True, "evidence": "Most launch coverage reports liftoff; sentences 3, 7 and 8 connect the Apollo 13 lifeboat and the ship's planned burn-up into one insight about disposable machines."},
  "curiosity_continuity": {"pass": True, "evidence": "The loop opened in sentence 1 is renewed by the name twist (3), the no-pilot obstacle (4) and the trash revelation (7) before closing in 8."},
  "proof_before_prediction": {"pass": True, "evidence": "Sentence 6 states the verified orbit result first and only then the conditional 'if all goes well' Tuesday capture; every fact maps to claims c1-c9."},
  "hook_payoff_alignment": {"pass": True, "evidence": "The hook promises a ship built never to come home; sentences 7-8 explain it burns up with trash and why that matters, contrasting Lovell's lifeboat."},
  "audience_loyalty": {"pass": True, "evidence": "Sentence 9 gives a specific identity (launch engineering explained) and a tracked follow-up on Tuesday's capture, registered with next_loop.tracked true."},
  "professional_storytelling": {"pass": True, "evidence": "Short spoken sentences, a human thread (Lovell), a controlled reveal order (name, challenge, mechanism, result, twist) and closure in sentence 8."}},
 "revision_log": [
  {"weakness": "First draft ran 153 words and about 69 seconds, far over the 45-second limit, with the oxygen-tank backstory and crew names spelled out.",
   "change": "Cut to 98 words and 44.8 seconds: merged the name and Apollo 13 lines, moved crew names to the caption, kept every attribution."},
  {"weakness": "Draft said 'this ship keeps seven crew supplied', implying Cygnus alone sustains the station.",
   "change": "Rewrote to 'helps supply seven crew', since Progress, HTV-X and Dragon also resupply the station (Space.com)."},
  {"weakness": "Ambition layer was only implied by the name 'XL'.",
   "change": "Added 'bigger' in sentence 2, backed by NASA's 'larger, more cargo-capable version', and dropped an unsupported '30% more' figure."}],
 "spoken_review": "Read aloud twice at a natural pace: sentence 3 needs a breath before 'whose'; 'Unpiloted' lands better with a short pause after it; the semicolons in 5, 6 and 8 work as half-second beats; nothing trips.",
 "limitations": ["Capture is scheduled for 1 Dec 2026 and has not happened; re-check NASA's station blog before recording.",
                 "NASASpaceflight.com and Spaceflight Now returned HTTP 403, so the independent launch confirmation is Space.com alone.",
                 "x.com was not read; X signal NOT VERIFIED and engagement metrics UNKNOWN.",
                 "Northrop Grumman's 'autonomous rendezvous' is the company's description of its own avionics."],
 "window_mode": "last_24h",
}
p.update({
 "date": "2026-11-29", "slug": "cygnus-xl-jim-lovell-launch", "keys": ["cygnus-xl", "ng-25", "iss-cargo", "jim-lovell"],
 "topic": HEAD, "category": "SPACE", "topic_type": "BREAKING",
 "announced_at": "29 Nov 2026, 10:47 a.m. EST launch (21:17 IST); NASA launch post 11:19 a.m. EST; Space.com update 11 a.m. ET",
 "event_date": "2026-11-29", "story_id": "2026-11-29-cygnus-xl-lovell", "company": "Northrop Grumman", "generated_at": RET,
 "research_window": W, "window_expansion_reason": None, "content_format": "E", "format": "G", "pillar": "future_tech_robotics",
 "why_selected": "The strongest in-window story that honestly carries all 15 GCI-8 layers: a real launch inside the window (NASA and Space.com opened), a named protagonist and documented ambition (the larger Cygnus XL), a genuine engineering challenge and mechanism (autonomous rendezvous and robotic-arm capture), a verified result and a dated next milestone.",
 "why_short": "A brand-new spaceship named after Apollo 13's commander launched; it is built to deliver, then burn up.",
 "why_beats_alternatives": ("The College Board breach (earlier today's V5.0 package) cannot carry the ambition and impossible-challenge layers with "
   "verified sources. The plant-root surgical adhesive is a strong story but its Science paper predates the window and was not opened. "
   "JUNO's award and the stretchable semiconductor articles could not be opened. Cygnus XL launched inside the window, its primary and "
   "independent sources were opened, and every layer maps to a verified fact."),
 "why_this_story": ("Cygnus XL launched at 10:47 a.m. EST on 29 Nov (21:17 IST) with about 11,000 pounds for the station; Northrop Grumman named it "
   "after Jim Lovell, whose Apollo 13 crew survived in Grumman's lunar module. It flies itself to a station moving five miles a second, is "
   "caught by a robotic arm, and will burn up with the crew's trash in 2027. A concrete engineering story with a human thread. X signal not "
   "verified; covered by NASA and Space.com."),
 "evidence_confidence": "HIGH", "confidence": "HIGH",
 "verified_development": ("NASA's station blog (29 Nov, 11:19 a.m. EST) reports the 10:47 a.m. EST launch of about 11,000 pounds aboard Cygnus XL on a "
   "Falcon 9 and a Canadarm2 capture by Jessica Watkins and Luke Delaney at about 2:35 a.m. on Tuesday 1 Dec; Space.com (29 Nov) reports that "
   "everything went well and Cygnus reached orbit on schedule. NASA's release names the ship S.S. James 'Jim' A. Lovell and says it will "
   "burn up during re-entry after leaving in May 2027."),
 "disclosure": "Disclosure: written by Claude, an Anthropic model. The story does not involve Anthropic or Claude. Not sponsored.",
 "research_summary": ("A sweep of the 24-hour window (28 Nov 22:17 to 29 Nov 22:17 IST) read ScienceDaily, Interesting Engineering, TechCrunch, "
   "The Verge, Ars Technica, IEEE Spectrum, MIT Technology Review, Nature, MIT News, NASA, Space.com, Spaceflight Now and NASASpaceflight "
   "feeds, plus the earlier 23-candidate pool, giving 30 candidates; Black Friday deals, military and war stories were excluded. GCI-8 needs "
   "a protagonist, ambition, real challenge, mechanism and verified result. Cygnus XL's launch fits: NASA's launch post, mission overview "
   "and release, Northrop Grumman's pages, NASA history pages and Space.com were all opened directly. The surgical-adhesive paper predates "
   "the window; College Board lacks the ambition and challenge layers."),
 "primary_sources": [{"label": "NASA Space Station blog, 29 Nov 2026: Cygnus XL Cargo Craft Launches Atop Falcon 9 Rocket to Resupply Crew", "url": NASA_LAUNCH},
                     {"label": "NASA, 18 Nov 2026: NASA Sets Coverage for Northrop Grumman CRS-25 Launch, Prelaunch", "url": NASA_COV},
                     {"label": "NASA, 24 Nov 2026: Northrop Grumman CRS-25 Mission Overview", "url": NASA_OVW},
                     {"label": "Northrop Grumman: NASA Commercial Resupply Mission NG-25", "url": NG_NG25},
                     {"label": "Northrop Grumman: Cygnus Spacecraft", "url": NG_CYG}],
 "supporting_sources": [{"label": "Space.com (Mike Wall), 29 Nov 2026: SpaceX Falcon 9 rocket launches private Cygnus XL cargo craft to the ISS", "url": SPACECOM},
                        {"label": "NASA history: Apollo 13, The Successful Failure", "url": NASA_A13},
                        {"label": "NASA history: 50 Years Ago, The Apollo Lunar Module", "url": NASA_LM},
                        {"label": "NASA: Space Station Facts and Figures", "url": NASA_FACTS},
                        {"label": "NASA Space Station blog, 24 Nov 2026 (crew of seven; capture plan)", "url": NASA_1124}],
 "key_facts": ["Liftoff 10:47 a.m. EST, 29 Nov 2026, Falcon 9, SLC-40, with about 11,000 pounds (NASA).",
               "Cygnus XL is the larger, more cargo-capable Cygnus; NG-25 is its third flight (NASA overview).",
               "Named S.S. James 'Jim' A. Lovell (NASA, Northrop Grumman, Space.com).",
               "Apollo 13's crew survived using the Grumman-built lunar module Aquarius as a lifeboat (NASA history).",
               "Capture by Canadarm2 planned ~2:35 a.m. EST Tue 1 Dec by Jessica Watkins and Luke Delaney (NASA).",
               "Departs May 2027 with disposal items and burns up during re-entry (NASA)."],
 "uncertainties": ["Capture is a schedule, not a result.", "Solar-array deployment was not confirmed in the sources read at 16:55 UTC.",
                   "Space.com calls this the fourth Cygnus XL flight; NASA's overview says the third. The script uses neither."],
 "excluded_claims": ["'About 30% more cargo' (Space.com only; NASA says 'more cargo-capable'): not used.",
                     "Flight number of Cygnus XL (sources disagree): not used.",
                     "Experiment details (Ohalo III crop chamber, miBrains fluid system): accurate but cut for length; in the caption only."],
 "context": "Cygnus XL is one of four robotic resupply vehicles serving the station, with Progress, HTV-X and Dragon; only Dragon is reusable (Space.com).",
 "script": script, "hook": hook, "hooks": hooks, "revisions": 3, "editorial": editorial,
 "practical_takeaway": {"who_can_use": "Anyone curious how the space station is supplied", "what_it_does": "Explains a cargo launch, capture and disposal",
   "availability": "Capture coverage on NASA+ from 1:10 a.m. EST Tue 1 Dec (NASA)", "price": "not applicable",
   "difference": "Connects the hardware to Apollo 13 history with verified sources",
   "limitations": "Capture not yet happened", "why_it_matters": "Long missions depend on routine, disposable logistics"},
 "audience_check": {"why_care_today": "It launched hours ago and the capture is two days away.",
   "affects_life_or_work": "Indirectly: research on board covers cancer, muscle loss and crops.",
   "can_they_use_it": "They can watch the capture live on NASA's coverage.",
   "surprising": "A new spaceship is built to burn up, and it carries Apollo 13's commander's name.",
   "demonstrable": "NASA launch and capture imagery shows every step.",
   "clear_consequence": "The crew gets about 11,000 pounds of supplies and science.",
   "would_share": "Space fans and Apollo 13 fans will pass on the lifeboat link.",
   "right_audience": "Global audience curious about how technology really works."},
 "script_checks": {k: {"pass": True, "why": v} for k, v in {
   "hook_clarity": "Eight words, a plain contradiction anyone understands instantly.",
   "factual_accuracy": "Every sentence maps to claims c1-c9, each with a primary source opened and independent corroboration.",
   "natural_delivery": "Short spoken sentences with semicolon beats; read aloud twice.",
   "narrative_coherence": "One story: a ship built to deliver and disappear, framed by Lovell's lifeboat.",
   "audience_relevance": "Apollo 13 is globally known and the capture is days away.",
   "practical_takeaway": "Viewers can watch Tuesday's capture and understand what they are seeing.",
   "ending_quality": "Ends on the lifeboat contrast, then a specific tracked follow-up.",
   "no_redundancy": "Each sentence adds a new fact, obstacle, result or insight.",
   "no_jargon": "Canadarm2 is said as 'a robotic arm'; no acronyms on air.",
   "no_unsupported_implications": "Capture is conditional; 'helps supply' avoids implying Cygnus alone sustains the crew."}.items()},
 "recording_guidance": {"hook_emphasis": "Lean on 'never'.", "important_pause": "A beat after 'Unpiloted'.",
   "final_tone": "Warm, quietly impressed; no hype."},
 "learning_applied": "No Instagram performance data is connected or recorded yet, so today's choice follows GCI-8 unchanged.",
 "recording": {"tone": "Curious, warm, precise.", "opening_expression": "Slight head tilt and a small frown on 'never'.",
   "emphasis": ["never", "11,000 pounds", "Jim Lovell", "five miles a second", "burns up", "three home"],
   "pauses": ["after 'Unpiloted'", "before 'Next May'", "before the last line"],
   "pronunciation": ["Cygnus: SIG-nus", "Lovell: luh-VELL", "Grumman: GRUM-un"]},
 "visuals": ["NASA launch imagery of NG-25 (NASA media, credited)", "NASA archive photo of Apollo 13's lunar module Aquarius (credited)",
             "Own graphic: station speed five miles a second"],
 "visual_suggestions": ["NASA photo or video of the 29 Nov Falcon 9 / Cygnus XL launch (NASA media usage guidelines; credit NASA)",
   "NASA archive image of Apollo 13's Aquarius lunar module (credit NASA)",
   "NASA imagery of an earlier Cygnus being captured by Canadarm2 (credit NASA; label as an earlier mission)",
   "Own graphic: '5 MILES / SECOND' with a moving station dot",
   "Own graphic: calendar 'TUE 1 DEC: CAPTURE' and 'MAY 2027: BURN-UP'"],
 "backups": [], "backup_shortfall_reason": "No other in-window candidate was verified to RUNBOOK step 2 and able to carry all 15 GCI-8 layers.",
 "editing": {"opening_visual": "Creator to camera; text 'BUILT NEVER TO COME HOME'", "key_moments": ["Jim Lovell name", "five miles a second", "burns up"],
   "broll": ["NASA NG-25 launch imagery", "Apollo 13 Aquarius archive", "earlier Cygnus capture by Canadarm2 (labelled)"],
   "on_screen_text": ["NEVER COMING HOME", "S.S. JIM LOVELL", "5 MILES / SECOND", "TUE: THE CATCH"], "demonstrations": ["none (no invented demos)"],
   "stats": ["11,000 lb", "5 miles per second", "May 2027"], "rhythm": "One fact per shot; pause on the lifeboat line",
   "caption_emphasis": ["never", "Lovell", "burns up"], "sound": "Low, warm space-ambient bed"},
 "audience": {"stop_scroll": "A spaceship built never to come home is a contradiction.", "watch_to_end": "The Apollo 13 link and why it burns up.",
   "share": "Apollo 13 fans will forward the lifeboat connection.", "save": "Tuesday's capture time is worth keeping.",
   "comment": "People will share what they know about Apollo 13 or Cygnus.", "follow": "Engineering stories told through people, with tracked follow-ups."},
 "limitations": ["x.com was not read for this story; X signal NOT VERIFIED; engagement UNKNOWN.",
                 "NASASpaceflight.com and Spaceflight Now returned HTTP 403; hnrss 502; Interesting Engineering article links for JUNO and the semiconductor redirected to section pages.",
                 "Only the leader was verified to RUNBOOK step 2; other candidates come from feeds and front pages."],
 "instagram": {"cover_headline": "Built never to come home",
   "caption": "Northrop Grumman's Cygnus XL launched on 29 Nov with about 11,000 pounds for the space station. It's named after Jim Lovell, whose Apollo 13 crew survived in Grumman's lunar module. If all goes well, astronauts catch it with a robotic arm on Tuesday; in May 2027 it leaves full of trash and burns up. Sources: NASA, Space.com.",
   "hashtags": ["#Space", "#NASA", "#Engineering", "#Apollo13"]},
 "linkedin": {"caption": ("Northrop Grumman's Cygnus XL launched on 29 November with about 11,000 pounds of science and supplies for the International "
   "Space Station. It flies an autonomous rendezvous to a station moving five miles a second, is captured by the Canadarm2 robotic arm, and "
   "in May 2027 leaves with the crew's disposal items to burn up on re-entry. It is named after Jim Lovell, whose Apollo 13 crew survived in "
   "Grumman's lunar module. The lesson for any operations team: the most important systems are often the reliable, unglamorous ones designed "
   "to do one job well and then get out of the way."),
   "business_relevance": "Reliable, disposable logistics is what keeps a high-value operation running.",
   "discussion_prompt": "Which unglamorous system keeps your organisation running?"},
 "x": {"post": "Cygnus XL launched 29 Nov with ~11,000 lb for the ISS. It's named after Jim Lovell, whose Apollo 13 crew survived in Grumman's lunar module. Capture planned Tuesday; in May 2027 it burns up with the crew's trash."},
 "youtube": {"title": "Built Never to Come Home: The S.S. Jim Lovell", "description": "Sources: NASA launch post and CRS-25 release (Nov 2026); Space.com (29 Nov 2026); NASA Apollo 13 history.",
   "keywords": ["Cygnus XL", "Jim Lovell", "Apollo 13", "ISS cargo"]},
 "growth": {"watch": "A contradiction, a human thread, then the reveal.", "share": "Apollo 13 is universally known.",
   "follow": "Engineering explained, with tracked follow-ups.", "segment": "Space, engineering and history fans worldwide.",
   "underperform": "Cargo launches can feel routine without the Lovell angle."},
 "x_signals": [], "candidates": cands,
 "candidate_shortfall_reason": "30 candidates in the 24-hour window (US Thanksgiving weekend); Black Friday deals, war and military items were excluded, and many are press-release reposts or previews (LOW).",
 "factcheck": {"story": HEAD, "date": "2026-11-29", "claims": claims},
 "access_limits": ["NASA, Northrop Grumman and Space.com pages opened directly; NASASpaceflight.com and Spaceflight Now 403; x.com not read."],
 "verification": "tiered",
})

# ---------------------------------------------------------------- V9/V10 production fields
sys.path.insert(0, BASE + "src")
from creatoros.scripts import lint
from creatoros.editing.align import script_sentences
sents = script_sentences(script)
durs = [lint.estimate_seconds(x, "v12")["seconds"] for x in sents]
total = lint.estimate_seconds(script, "v12")["seconds"]
k = total / sum(durs)
OWN = "Creator footage (own)"
NASA_LIC = "NASA imagery, credited on screen (public-record; NASA media usage guidelines)"
ROWS = [
 ("talking-head", "Creator to camera, chest-up, slight head tilt", "BUILT NEVER TO COME HOME", "Text punches in", "Cut", "Low hit", OWN),
 ("b-roll", "NASA imagery of the 29 Nov 2026 Falcon 9 / Cygnus XL (NG-25) launch from Cape Canaveral", "CYGNUS XL · ~11,000 LB", "Slow push-in; label", "Cut", "Rumble swell", NASA_LIC),
 ("split", "Left: creator; right: NASA archive photo of Apollo 13's lunar module Aquarius", "S.S. JIM LOVELL", "Name card slides in", "Slide", "Soft whoosh", "Creator footage (own) + NASA archive image, credited (public-record)"),
 ("graphic", "Own graphic: station dot circling Earth with a speed counter", "5 MILES / SECOND", "Counter ticks up", "Cut", "Tick", "Own graphics (data: NASA)"),
 ("b-roll", "NASA imagery of an earlier Cygnus being grappled by Canadarm2, labelled 'earlier mission'", "THE ARM CATCHES IT", "Highlight circle on the arm", "Cut", "Mechanical click", NASA_LIC),
 ("graphic", "Own graphic: 'IN ORBIT ✓' then 'TUE 1 DEC: CAPTURE?'", "IN ORBIT · TUESDAY", "Check mark, then question mark", "Cut", "Soft ping", "Own graphics (data: NASA, Space.com)"),
 ("b-roll", "NASA imagery of a Cygnus departing the station (earlier mission, labelled)", "MAY 2027: BURNS UP", "Slow drift out", "Cross-dissolve", "Low whoosh", NASA_LIC),
 ("talking-head", "Creator to camera, slower, warm", "3 HOME · 7 SUPPLIED", "Music dips", "Cut", "None", OWN),
 ("talking-head", "Creator to camera, small smile", "TUESDAY: THE CATCH", "End card hold 1 s", "Cut to end card", "Soft resolve", OWN),
]
assert len(ROWS) == len(sents), (len(ROWS), len(sents))
sb, t = [], 0.0
for (tr, foot, ost, mg, trans, sfx, lic), sent, d in zip(ROWS, sents, durs):
    e = round(t + d * k, 1)
    sb.append({"line": sent, "start_s": round(t, 1), "end_s": e, "treatment": tr, "footage": foot, "on_screen_text": ost,
               "motion_graphics": mg, "transition": trans, "sfx": sfx, "source_licensing": lic})
    t = e
p["storyboard"] = sb
p["recording_v9"] = {"opening_expression": "Slight head tilt and a small frown on 'never', as if it makes no sense.",
  "emphasis": ["never", "bigger", "Jim Lovell", "five miles a second", "robotic arm", "burns up", "three home"],
  "pauses": ["after 'Unpiloted'", "before 'Next May'", "before the last line"],
  "pronunciation": ["Cygnus: SIG-nus", "Lovell: luh-VELL", "Grumman: GRUM-un", "11,000: eleven thousand"],
  "framing": "Vertical 9:16, chest-up medium close-up, eyes on the upper third; headroom for text; plain background.",
  "pace": "Natural and clear (about 140 words per minute); slow down on the lifeboat line.",
  "gestures": "Open palm pushing away on 'never'; hand sweep on 'five miles a second'; closing hand on 'grabs it'; soft nod on 'three home'."}
p["music"] = {"style": "Warm, spacious ambient electronic bed, about 80-90 BPM, no lyrics",
  "track_suggestion": "Search your licensed library for 'calm space ambient pulse' (YouTube Audio Library free, or Epidemic Sound / Artlist if subscribed). No specific track is claimed as licensed.",
  "licensing": "Use only a track your account is licensed to use on Instagram; keep the licence record",
  "opening_cue": "Bed starts under the first word, low", "beat_changes": ["Lift on the launch line", "Drop to near-silence on 'Unpiloted'", "Swell on 'burns up'"],
  "sfx": ["Low hit on the hook", "Rumble on the launch", "Mechanical click on the arm", "Soft resolve at the end"],
  "dialogue_music_balance": "Dialogue normalised to about -14 LUFS; music around -27 dB under speech, up to about -20 dB in gaps",
  "ending_cue": "Clean resolve on 'catch', 1 s tail"}
p["distribution"] = {"cover_headline": "Built never to come home",
  "thumbnail_concept": "Creator beside a Cygnus image with a small Apollo 13 patch; bold 'NEVER COMING HOME'",
  "posting_angle": "A routine cargo launch told through Apollo 13's commander and the ship's planned burn-up",
  "engagement_question": "Would you name a spaceship that burns up after a hero who made it home?"}
p["production_handoff"] = {"pipeline": ["GitHub editing tools", "saved references", "creative analysis", "transcript-based storyboard", "editing", "audio restoration", "music", "color grading", "4K rendering", "QC"],
  "output_resolution": "2160x3840",
  "audio": "Denoise and de-reverb dialogue, gentle compression, normalise to -14 LUFS with -1.5 dB true peak; tighten pauses over 0.45 s without clipping words",
  "captions": "Word-level burned-in captions from captions.txt, 2-5 words per line; highlight 'never', 'Lovell' and 'burns up'; keep clear of the bottom UI",
  "broll_list": ["NASA NG-25 launch imagery (credited)", "NASA Apollo 13 Aquarius archive (credited)",
                 "NASA earlier-Cygnus Canadarm2 capture and departure imagery (credited, labelled 'earlier mission')", "Own graphics: speed counter, calendar"],
  "notes": "Use NASA imagery only (no SpaceX or Northrop Grumman logos implying endorsement); label any earlier-mission footage; no invented renders."}
json.dump(p, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
print("ok", len(cands), len(sents), total)
