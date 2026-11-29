"""Builds daily/2026-11-29/package.json (Storytelling V5.0 / scheme v11 on V10) from the 28 Nov package as a template.
Run: python3 daily/2026-11-29/build_package.py daily/2026-11-29/package.json"""
import json, sys, copy, re

BASE = "/home/user/Aniruddh/influnexus-creator-os/"
TPL = json.load(open(BASE + "daily/2026-11-28/package.json"))
POOL = json.load(open(BASE + "daily/2026-11-29/research_pool.json"))
W = {"start_utc": "2026-11-28T15:59:25+00:00", "end_utc": "2026-11-29T15:59:25+00:00",
     "start_ist": "2026-11-28T21:29:25+05:30", "end_ist": "2026-11-29T21:29:25+05:30", "hours": 24}
RET = "2026-11-29T16:20:00+00:00"
KEYS = ("broad_relevance", "surprise", "usefulness", "social_momentum", "visual", "consequence", "discussion", "timeliness")
VS = {"CONFIRMED": "VERIFIED", "INDEPENDENTLY REPORTED": "PARTLY VERIFIED", "COMPANY-CLAIMED": "PARTLY VERIFIED",
      "PRELIMINARY": "UNVERIFIED", "SPECULATIVE": "UNVERIFIED"}
CB = "https://newsroom.collegeboard.org/securityupdate"
BC = "https://www.bleepingcomputer.com/news/security/college-board-confirms-data-breach-after-unauthorized-password-changes/"
CBS = "https://www.cbsnews.com/news/college-board-cyberattack-financial-aid-accounts/"
SAT = "https://satsuite.collegeboard.org/sat/dates-deadlines"
HOLD = {
    1: "explainer roundup; most bans predate the window; only one primary source (Wageningen) opened",
    2: "published 79 minutes before the window; Durov's 'massive scale' is a company claim; 9to5Mac's vulnerability counts not checked on Apple's pages",
    3: "regional (Japan); the company statement was linked but not opened",
}
NOTRUN = "not verified to RUNBOOK step 2 in this run (ranked below the verified leader; read from feeds/front pages only)"


def iso(s):
    m = re.search(r"\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2})?Z?)?", str(s))
    return (m.group(0).replace("Z", "+00:00") if "T" in m.group(0) else m.group(0)) if m else "2026-11-29"


CAT = {"ai": "AI", "automotive": "TRANSPORT & EVS", "aviation": "AVIATION", "consumer": "CONSUMER TECH", "cyber": "CYBERSECURITY",
       "developer": "EMERGING TECH", "fun": "CREATOR TECH", "math": "SCIENCE", "physics": "SCIENCE", "quantum": "EMERGING TECH",
       "space": "SPACE", "web": "EMERGING TECH"}


def cat(s):
    s = str(s).lower()
    return next((v for k, v in CAT.items() if s.startswith(k)), "EMERGING TECH")


def status(s):
    for k in ("CONFIRMED", "INDEPENDENTLY REPORTED", "COMPANY-CLAIMED", "PRELIMINARY", "SPECULATIVE"):
        if str(s).upper().startswith(k):
            return k
    return "SPECULATIVE"


cands = []
for i, c in enumerate(POOL["candidates"]):
    st = status(c["claim_status"])
    sc = {k: int(c["scores"][k]) for k in KEYS}
    sig = []
    hn = str((c.get("audience_signals") or {}).get("hn", "")) if isinstance(c.get("audience_signals"), dict) else ""
    m = re.search(r"OBSERVED ([\d,]+) points / ([\d,]+) comments \(item (\d+)\)", hn)
    if m:
        sig.append({"platform": "news", "url": f"https://news.ycombinator.com/item?id={m.group(3)}", "title": "Hacker News thread",
                    "retrieved_at": "2026-11-29T15:50:00+00:00", "access": "DIRECTLY OBSERVED",
                    "engagement": {"basis": "observed", "points": int(m.group(1).replace(",", "")),
                                   "comments": int(m.group(2).replace(",", ""))}})
    if sc["social_momentum"] > 6 and not sig:
        sc["social_momentum"] = 6          # above 6 needs observed numbers
    d = {"headline": c["headline"][:200], "category": cat(c.get("category")), "topic_type": "BREAKING",
         "published_at": iso(c["published_at"]), "original_source": c["original_source"].split(" ")[0],
         "main_claim": str(c["main_claim"])[:300], "verification_status": VS[st], "why_it_matters": str(c.get("notes") or c["main_claim"])[:200],
         "potential_hook": c["headline"][:100], "target_audience": "global technology audience",
         "uncertainty": str(c.get("notes") or "see research_pool.json")[:300],
         "evidence_confidence": "HIGH" if st == "CONFIRMED" else "LOW" if st in ("PRELIMINARY", "SPECULATIVE") else "MEDIUM",
         "already_covered": False, "claim_status": st, "latest_development": str(c["main_claim"])[:300],
         "audience_relevance": "global technology audience", "practical_usefulness": str(c["main_claim"])[:200],
         "visual_potential": "headline/screenshot graphics", "potential_controversy": "none noted",
         "x_signal": {"status": "NOT VERIFIED", "posts": [], "discussion_evidence": [c["original_source"].split(" ")[0]]},
         "scores": sc}
    if sig:
        d["signals"] = sig
    if i:
        d["hold_reason"] = HOLD.get(i, NOTRUN)
    cands.append(d)
w = cands[0]
HEAD = ("College Board (SAT maker) says attackers used AI tools to find a weak signup page; new accounts and the CSS Profile "
        "financial-aid form switched off days before aid deadlines and the 5 Dec SAT")
w.update({"headline": HEAD, "category": "CYBERSECURITY", "published_at": "2026-11-28T17:45:59+00:00", "original_source": CB,
          "new_development": "28 Nov 2026 12:45 ET (inside the window): College Board told BleepingComputer the attackers used AI-powered tools to find a vulnerability in the signup page for professional accounts; CBS News (28 Nov, 15:23 ET) quoted a spokesperson that the affected subset is small. College Board's own update page is dated 27 Nov 8:30 PM EST, just before the window.",
          "visual_potential": "College Board update page (credited), creator to camera, own calendar graphic Dec 1 / Dec 5",
          "potential_controversy": "The AI attribution is College Board's preliminary assessment; scope and the vendor incident are under investigation",
          "uncertainty": "Number of affected users unknown; whether sensitive financial data was accessed unknown; attacker unknown",
          "x_signal": {"status": "NOT VERIFIED", "posts": [], "discussion_evidence": [BC, CBS]},
          "signals": [{"platform": "primary", "url": CB, "title": "College Board: Security Incident Updates", "retrieved_at": RET,
                       "access": "DIRECTLY OBSERVED", "engagement": {"basis": "unknown"}},
                      {"platform": "news", "url": BC, "title": "BleepingComputer: College Board confirms data breach after unauthorized password changes",
                       "retrieved_at": RET, "access": "DIRECTLY OBSERVED", "engagement": {"basis": "unknown"}}]})


def E(url, date, outlet, kind="primary"):
    return {"url": url, "kind": kind, "access": "opened", "date": date, "outlet": outlet}


EV_CB = E(CB, "2026-11-27", "College Board Newsroom: Security Incident Updates (updated 27 Nov 2026 8:30 PM EST)")
EV_BC = E(BC, "2026-11-28", "BleepingComputer (Lawrence Abrams), 28 Nov 2026 12:45 PM ET", "news")
EV_CBS = E(CBS, "2026-11-28", "CBS News (Cara Tabachnick), 28 Nov 2026 3:23 PM ET", "news")
EV_SAT = E(SAT, "2026-11-29", "College Board SAT Suite: SAT dates and deadlines")


def CL(i, text, sup, ev, attr=None, sattr=None, date="2026-11-28"):
    c = {"id": i, "text": text, "status": "CONFIRMED", "in_script": True, "central": True, "retrieved_at": RET, "event_date": date,
         "risk": "high", "evidence": ev, "supporting_evidence": sup, "primary_source": ev[0]["url"], "source_title": ev[0]["outlet"],
         "supporting_source": ev[-1]["url"], "source_date": ev[0]["date"], "confidence": "HIGH", "access": "opened",
         "quote": False, "wording_verified": True}
    if attr:
        c["attribution"], c["script_attribution"] = attr, sattr
    return c


claims = [
 CL("c1", "College Board says the attackers used sophisticated AI tools, and told BleepingComputer the tools found a vulnerability in the signup page for professional accounts (preliminary assessment)",
    "College Board: 'Our preliminary assessment is that this activity involved sophisticated AI tools that have recently been leveraged to gain access to the systems of other major institutions worldwide.' BleepingComputer: 'College Board told BleepingComputer that the threat actors used AI-powered tools to discover a vulnerability in the signup page for professional accounts'.",
    [EV_CB, EV_BC], attr="College Board", sattr="College Board says", date="2026-11-27"),
 CL("c2", "Around Thanksgiving (26 Nov 2026) students reported emails saying their College Board passwords had been changed; College Board says the access let the actors initiate password resets in some cases",
    "BleepingComputer: 'students reported unexpected password changes on Thanksgiving'; a student 'had received an email from College Board ... notifying him that his account password had been changed'. College Board: 'to initiate password resets in some cases.'",
    [EV_BC, EV_CB]),
 CL("c3", "New College Board accounts cannot be created and CSS Profile, used for financial aid applications, is temporarily unavailable",
    "College Board: 'new accounts cannot be created, and CSS Profile is temporarily unavailable.' CBS: 'The CSS Profile, an online application used by colleges and scholarship programs to award non-federal institutional aid, is also temporarily unavailable'.",
    [EV_CB, EV_CBS], date="2026-11-27"),
 CL("c4", "Some financial aid application deadlines fall as early as December 1, and the SAT is on December 5, 2026",
    "BleepingComputer: 'With some financial aid application deadlines approaching as early as December 1'; 'just ahead of the December 5 SAT exam'. College Board SAT dates page lists 'Dec. 5, 2026'.",
    [EV_SAT, EV_BC], attr="BleepingComputer, College Board SAT dates", sattr="some aid deadlines", date="2026-12-05"),
 CL("c5", "College Board says the affected subset of users is small and it has no evidence of improper access to its repository of test scores",
    "CBS: 'A spokesperson for the College Board told CBS News ... the subset of users impacted is small.' College Board: 'we have no evidence of improper access to our repository of test scores and content.'",
    [EV_CB, EV_CBS], attr="College Board", sattr="It says", date="2026-11-27"),
]

script = ("The SAT's maker says AI found the hole.\n\n"
          "College Board says attackers used AI tools to find a weak signup page.\n\n"
          "On Thanksgiving, students got emails saying their passwords had changed.\n\n"
          "So it switched off new accounts and CSS Profile, a financial aid form.\n\n"
          "Bad timing: some aid deadlines start December 1, and the SAT is December 5.\n\n"
          "It says only a small group was affected, with no evidence test scores were accessed.\n\n"
          "My read: AI doesn't break the front door.\n\n"
          "It finds the one weak side door.\n\n"
          "So change your password, and watch for CSS Profile's return.")
hook = "The SAT's maker says AI found the hole."
CR = ("accuracy", "clarity", "curiosity", "specificity", "emotional", "comprehension")
HK = [
 (hook, "bold claim + payoff", "surprising capability", (10, 9, 9, 8, 8, 9)),
 ("AI tools found one weak page at the SAT's maker.", "hidden mechanism", "surprising capability", (9, 8, 8, 8, 6, 8)),
 ("Millions of students use it. AI found a gap.", "numbered claim + payoff", "unexpected consequence", (7, 8, 8, 6, 7, 8)),
 ("The company behind the SAT shut down its aid form.", "extraordinary achievement + consequence", "unexpected consequence", (9, 9, 7, 8, 7, 9)),
 ("Applying for college aid this week? Read this first.", "personal relevance", "important warning", (9, 9, 8, 5, 8, 9)),
 ("Hackers didn't break in. AI found the side door.", "contradiction + evidence", "contradiction", (7, 8, 9, 6, 8, 8)),
 ("Days before the SAT, its maker turned off sign-ups.", "historical contrast", "unexpected consequence", (9, 8, 8, 8, 7, 8)),
 ("Your password email on Thanksgiving may not be spam.", "personal relevance", "important warning", (7, 8, 8, 6, 8, 8)),
 ("AI security tools cut both ways.", "counterintuitive discovery", "contradiction", (8, 7, 6, 3, 5, 7)),
 ("A signup page just became a financial aid problem.", "unexpected comparison", "unexpected consequence", (8, 8, 8, 6, 7, 8)),
 ("Per College Board, AI tools did the searching here.", "credibility + numbered claim + payoff", "surprising capability", (9, 7, 7, 7, 5, 7)),
 ("Attackers wanted in. A signup page let them.", "protagonist + ambition", "contradiction", (8, 8, 8, 5, 6, 8)),
 ("Finding weak pages used to take time. Not anymore.", "impossible challenge + unexpected solution", "surprising capability", (6, 8, 8, 4, 6, 8)),
 ("The next big breach may start on a signup page.", "future consequence", "important warning", (6, 8, 8, 5, 7, 8)),
 ("We expected AI to protect logins. Here it probed one.", "prediction vs current reality", "contradiction", (7, 7, 8, 5, 6, 7)),
 ("Scientists warned AI would speed up hacking.", "scientific breakthrough", "important warning", (5, 8, 6, 4, 5, 8)),
]
hooks = [{"text": t, "structure": s, "approach": a, **dict(zip(CR, sc))} for t, s, a, sc in HK]

p = copy.deepcopy(TPL)
for k in ("fallback_reason", "rejected_drafts", "quality_limitation", "material_update_of", "scrutiny", "creator_request",
          "verification_report", "quality_v8"):
    p.pop(k, None)
p.update({
 "date": "2026-11-29", "slug": "college-board-ai-breach-css-profile", "keys": ["college-board-breach", "ai-assisted-cyberattack", "css-profile-outage"],
 "topic": HEAD, "category": "CYBERSECURITY", "topic_type": "BREAKING", "announced_at": "27 November 2026, 8:30 PM EST (College Board update); details 28 Nov 2026 (BleepingComputer, CBS News)",
 "event_date": "2026-11-27", "story_id": "2026-11-29-college-board-ai-breach", "company": "College Board", "generated_at": RET,
 "research_window": W, "window_expansion_reason": None, "content_format": "A",
 "why_selected": "The strongest verified story in the window: an AI-assisted intrusion, as described by the organisation itself, hitting a service millions of students depend on days before aid deadlines and the SAT; primary and two independent reports opened.",
 "why_short": "The SAT's maker says AI tools found a weak signup page; aid form and new accounts are offline before deadlines.",
 "why_beats_alternatives": ("WIRED's smart-glasses crackdown guide is an explainer whose bans mostly predate the window. Telegram/Durov's iPhone warning "
   "had the strongest observed X engagement but fell 79 minutes before the window and its numbers were not checked on Apple's pages. "
   "New Balance Japan is regional and its statement was not opened. The College Board story is in the window, confirmed by the "
   "organisation and two independent outlets, and has real stakes and a practical action."),
 "why_this_story": ("College Board, which runs the SAT and reaches more than 7 million students a year, says attackers used sophisticated AI tools "
   "and that they found a weak signup page. New accounts and the CSS Profile aid form are offline days before some aid deadlines (Dec 1) and the "
   "Dec 5 SAT. It is relevant to students and families everywhere and shows how AI changes attacks. Audience signal: no social engagement was "
   "observed for it (X metrics not verified); BleepingComputer and CBS News covered it on 28 Nov."),
 "evidence_confidence": "HIGH", "confidence": "HIGH",
 "verified_development": ("College Board's security update (27 Nov 2026, 8:30 PM EST) says unauthorized activity, which its preliminary assessment "
   "links to sophisticated AI tools, reached the systems used to create accounts and submit CSS Profile, exposing basic account information for a "
   "subset of users and allowing some password resets; new accounts and CSS Profile are offline; no evidence of access to test scores. On 28 Nov it "
   "told BleepingComputer that AI-powered tools found a vulnerability in the signup page for professional accounts, and told CBS News the affected "
   "subset is small."),
 "disclosure": "Disclosure: written by Claude, an Anthropic model. The story mentions AI tools in general; no AI company is named. Not sponsored.",
 "research_summary": ("A sweep of the 24-hour window (28-29 Nov, Thanksgiving weekend) read Hacker News front pages, X, The Verge, Ars Technica, "
   "WIRED, 9to5Mac, BleepingComputer, Space.com and ScienceDaily and found 23 candidates; Black Friday deals dominated. The leader, College "
   "Board's security update, was opened directly with BleepingComputer and CBS News reports from 28 Nov: attackers reached account-creation and "
   "CSS Profile systems, College Board's preliminary assessment says sophisticated AI tools were involved, and it told BleepingComputer the tools "
   "found a weak signup page. New accounts and CSS Profile are offline before Dec 1 aid deadlines and the Dec 5 SAT. Runners-up: "
   "WIRED's smart-glasses guide (explainer, mostly pre-window) and Telegram's iPhone warning (just before the window)."),
 "primary_sources": [{"label": "College Board Newsroom: Security Incident Updates (27 Nov 2026)", "url": CB},
                     {"label": "College Board SAT Suite: SAT dates and deadlines", "url": SAT}],
 "supporting_sources": [{"label": "BleepingComputer, 28 Nov 2026: College Board confirms data breach after unauthorized password changes", "url": BC},
                        {"label": "CBS News, 28 Nov 2026: College Board hit by cyberattack during college application season", "url": CBS}],
 "key_facts": ["College Board's preliminary assessment: the activity involved sophisticated AI tools (27 Nov update).",
               "It told BleepingComputer AI-powered tools found a vulnerability in the signup page for professional accounts (28 Nov).",
               "Students reported unexpected password-change emails on Thanksgiving; College Board says resets were initiated in some cases.",
               "New accounts cannot be created; CSS Profile is temporarily unavailable.",
               "Some aid deadlines as early as Dec 1 (BleepingComputer); SAT on Dec 5, 2026 (College Board).",
               "Small subset affected (spokesperson to CBS); no evidence of access to the test-score repository."],
 "uncertainties": ["The AI attribution is College Board's preliminary assessment, not independently confirmed.",
                   "How many users were affected is not disclosed.",
                   "A separate third-party vendor incident affecting stored aid information is under investigation (vendor not named).",
                   "Which 'other major institutions' were hit is not stated.",
                   "Service status was last checked at 16:20 UTC on 29 Nov; re-check before recording."],
 "excluded_claims": ["Any claim that data was stolen or that financial or tax data was accessed (not established).",
                     "Which AI tools were used or who the attackers are (unknown).",
                     "CBS's mention of breaches at federal agencies (not verified here)."],
 "context": "CSS Profile is used by colleges and scholarship programmes to award non-federal institutional aid (CBS News).",
 "script": script, "hook": hook, "hooks": hooks, "revisions": 3,
 "quality_limitation": "College Board has not said how the AI tools found the flaw, so the mechanism layer stays thin (6/10); I will not invent one.",
 "practical_takeaway": {"who_can_use": "Students, families and counsellors with College Board accounts",
   "what_it_does": "Explains the incident and what is offline", "availability": "New accounts and CSS Profile offline as of 29 Nov",
   "price": "not applicable", "difference": "Organisation's own statement plus two independent reports",
   "limitations": "Scope unknown; AI attribution preliminary", "why_it_matters": "Aid deadlines and the SAT are days away"},
 "audience_check": {"why_care_today": "The services are offline right now, days before deadlines.",
   "affects_life_or_work": "Millions of students apply for aid and take the SAT through College Board.",
   "can_they_use_it": "Yes: change the password, beware phishing, check deadlines with colleges.",
   "surprising": "The organisation itself says AI tools were used to find the weak point.",
   "demonstrable": "The update page and a simple deadline calendar show it.",
   "clear_consequence": "Students cannot create accounts or submit CSS Profile for now.",
   "would_share": "Parents and students will send it to friends applying this year.",
   "right_audience": "Students, parents and anyone curious how AI changes hacking."},
 "script_checks": {k: {"pass": True, "why": v} for k, v in {
   "hook_clarity": "Eight words; the SAT is globally known and 'AI found the hole' is instantly clear.",
   "factual_accuracy": "Every sentence maps to c1-c5; the AI claim is attributed; sentences 7-8 are framed as my read.",
   "natural_delivery": "Short spoken sentences, dates said plainly.",
   "narrative_coherence": "One story: an AI-found weak page shuts a student service at the worst time.",
   "audience_relevance": "Students and families everywhere know the SAT.",
   "practical_takeaway": "Change the password and watch for CSS Profile's return.",
   "ending_quality": "Ends on a concrete action after the insight, not a forced question.",
   "no_redundancy": "Each sentence adds a fact, the stakes, the reassurance or the insight.",
   "no_jargon": "CSS Profile is explained as a financial aid form.",
   "no_unsupported_implications": "Does not say data was stolen; the scope and AI claim are attributed."}.items()},
 "recording_guidance": {"hook_emphasis": "Lean on 'AI found the hole'.", "important_pause": "A beat after 'Bad timing'.",
   "final_tone": "Calm, practical; no fear."},
 "learning_applied": "No Instagram performance data is connected or recorded yet, so today's choice uses the documented Storytelling V5.0 rubric unchanged.",
 "recording": {"tone": "Calm, curious, practical.", "opening_expression": "Raised eyebrows on 'AI found the hole'.",
   "emphasis": ["AI found the hole", "Thanksgiving", "December 1", "December 5", "side door"],
   "pauses": ["after 'Bad timing'", "before 'My read'"],
   "pronunciation": ["SAT: say the letters S-A-T", "CSS Profile: C-S-S Profile"]},
 "visuals": ["College Board security update page (credited)", "Own calendar graphic: Dec 1 aid deadlines, Dec 5 SAT"],
 "visual_suggestions": ["Screenshot of College Board's 'Security Incident Updates' page with the 27 Nov date (credit College Board)",
   "Screenshot of BleepingComputer's 28 Nov headline (credit BleepingComputer)",
   "Own calendar graphic: Dec 1 (some aid deadlines) and Dec 5 (SAT)",
   "Own simple door animation for 'front door / side door' (clearly illustrative)"],
 "pillar": "ai_breakthroughs", "format": "A", "backups": [],
 "backup_shortfall_reason": "No other in-window candidate was verified to the same standard over the holiday weekend.",
 "editing": {"opening_visual": "Creator to camera; 'AI FOUND THE HOLE' text", "key_moments": ["AI tools found a weak signup page", "Dec 1 / Dec 5"],
   "broll": ["College Board update page", "BleepingComputer headline", "own calendar and door graphics"],
   "on_screen_text": ["AI FOUND THE HOLE", "CSS PROFILE: OFFLINE", "DEC 1 · DEC 5"], "demonstrations": ["none (no invented demos)"],
   "stats": ["Dec 1", "Dec 5"], "rhythm": "One fact per shot; pause on the insight", "caption_emphasis": ["AI", "side door", "change your password"],
   "sound": "Low tense-curious bed"},
 "audience": {"stop_scroll": "The SAT plus 'AI found the hole' is unexpected.", "watch_to_end": "What is offline and what to do.",
   "share": "Families applying this year will forward it.", "save": "The action steps are worth keeping.",
   "comment": "People will share whether they got the password email.", "follow": "Clear explanations of how AI changes everyday security."},
 "limitations": ["X post metrics were not read for this story; X signal NOT VERIFIED.",
                 "Reddit 403; hnrss 502; phys.org 429; newscientist 406 (research subagent access log).",
                 "Only the leader was verified to RUNBOOK step 2; other candidates are from feeds and front pages."],
 "instagram": {"cover_headline": "AI found the hole in the SAT's maker",
   "caption": "College Board, the company behind the SAT, says attackers used AI tools to find a weak signup page. New accounts and the CSS Profile aid form are offline, with some aid deadlines on Dec 1 and the SAT on Dec 5. It says few users were hit and it has no evidence test scores were accessed. Change your password.",
   "hashtags": ["#Cybersecurity", "#AI", "#SAT", "#CollegeAdmissions"]},
 "linkedin": {"caption": ("College Board says attackers used sophisticated AI tools in an intrusion disclosed on 27 November, and told "
   "BleepingComputer the tools found a vulnerability in a signup page for professional accounts. New accounts and CSS Profile, the "
   "form many colleges use for institutional aid, are offline days before some aid deadlines and the 5 December SAT. The lesson for "
   "any organisation: AI can make it cheaper to find one weak entry point, so the attack surface you have not reviewed "
   "matters as much as the front door you have."),
   "business_relevance": "AI-assisted discovery raises the cost of neglected entry points.",
   "discussion_prompt": "When did your team last review every signup and reset page you run?"},
 "x": {"post": "College Board says attackers used AI tools to find a weak signup page. New accounts and the CSS Profile aid form are offline, days before some Dec 1 aid deadlines and the Dec 5 SAT."},
 "youtube": {"title": "AI Found the Hole: The SAT Maker's Breach", "description": "Sources: College Board security update (27 Nov 2026); BleepingComputer and CBS News (28 Nov 2026).",
   "keywords": ["College Board", "AI cyberattack", "CSS Profile"]},
 "growth": {"watch": "A clear claim, stakes, then an insight.", "share": "Relevant to every family applying to college.",
   "follow": "Explains how AI changes security.", "segment": "Students, parents, tech-curious viewers.",
   "underperform": "Security stories without visuals can feel abstract."},
 "x_signals": [], "candidates": cands,
 "candidate_shortfall_reason": "23 candidates in the 24-hour window over the US Thanksgiving weekend; Black Friday deal posts were excluded, and many others are previews, conjectures or user reports (LOW).",
 "factcheck": {"story": HEAD, "date": "2026-11-29", "claims": claims},
 "access_limits": ["College Board pages, BleepingComputer and CBS News opened directly; X metrics not read; Reddit 403."],
 "verification": "tiered",
 "quality_v11": {"hook_strength": 9, "credibility_accuracy": 9, "curiosity_retention": 8, "conflict_stakes": 9, "cause_effect": 9,
                 "mechanism_explanation": 6, "distinctive_perspective": 8, "payoff_quality": 8, "follower_conversion": 7},
 "ending_gate": {k: {"pass": True, "why": v} for k, v in {
   "question_answered": "The hook's 'AI found the hole' is explained: a weak signup page, per College Board.",
   "claim_supported": "Organisation's own page plus BleepingComputer and CBS News, all opened.",
   "mechanism_understandable": "How it happened is simple: tools found one weak page; deeper details are not public and not invented.",
   "result_accurate": "Says small group, no evidence on test scores, services offline; nothing about stolen data.",
   "implication_credible": "The side-door point is framed as my read, not as a reported fact.",
   "payoff_meaningful": "Viewers learn why one weak page matters and what to do now.",
   "ending_complete": "Ends with a clear action after the insight; no cliffhanger.",
   "reason_to_remember": "A memorable front-door/side-door idea about AI and security.",
   "future_curiosity_connected": "Watching for CSS Profile's return links to the next milestone."}.items()},
 "story_engine": {
   "verification_brief": {
     "what_happened": "Unauthorized access to College Board's account-creation and CSS Profile systems exposed basic account information for a subset of users and allowed some password resets; new accounts and CSS Profile were switched off.",
     "who_is_responsible": "Unknown; no group has claimed it.",
     "original_claim": "College Board's preliminary assessment that sophisticated AI tools were involved; AI-powered tools found a vulnerability in a professional-account signup page (to BleepingComputer).",
     "primary_source": CB,
     "when": "Password-change emails around Thanksgiving, 26 Nov 2026; update page 27 Nov 8:30 PM EST; further details 28 Nov.",
     "independent_evidence": "BleepingComputer (28 Nov, student reports of password changes) and CBS News (28 Nov, spokesperson statement).",
     "demonstrated": "Services switched off; password resets occurred (student reports and College Board).",
     "experimental": "None; the AI attribution is a preliminary company assessment.",
     "operational_status": "New accounts and CSS Profile unavailable when checked 29 Nov 16:20 UTC.",
     "obstacles": "Scope unknown; separate vendor incident under investigation; deadlines close.",
     "realistic_implications": "Students may need deadline extensions; phishing risk; organisations must review neglected entry points.",
     "next_milestone": "CSS Profile and account creation restored, deadline guidance from colleges, and the 5 Dec SAT going ahead."},
   "statement_types": [
     {"statement": "attackers used AI tools to find a weak signup page", "type": "company claim", "framed_as_such": True},
     {"statement": "students got emails saying their passwords had changed", "type": "verified fact"},
     {"statement": "new accounts and CSS Profile switched off", "type": "verified fact"},
     {"statement": "aid deadlines from December 1; SAT December 5", "type": "verified fact"},
     {"statement": "only a small group affected; no evidence test scores accessed", "type": "company claim", "framed_as_such": True},
     {"statement": "AI finds the one weak side door", "type": "speculation", "framed_as_such": True}],
   "layers": {
     "pattern_interruption": "used: the SAT's maker plus 'AI found the hole' in sentence 1",
     "bold_claim": "used: sentence 1, attributed",
     "credibility": "used: College Board's own statement (sentence 2)",
     "numerical_specificity": "used: December 1 and December 5 (sentence 5)",
     "curiosity_gap": "used: what hole, and what happened next",
     "human_relevance": "used: students locked out of the aid form before deadlines",
     "protagonist": "skipped: no named person; the organisation and students carry the story",
     "impossible_challenge": "skipped: no 'impossible' objective in this story",
     "conflict_stakes": "used: deadlines and the SAT days away (sentence 5)",
     "mechanism": "used: AI tools found a weak signup page (sentence 2); deeper detail not public",
     "unexpected_revelation": "used: the organisation itself names AI tools",
     "verified_result": "used: services off, small group, no evidence on test scores (sentences 4, 6)",
     "prediction_uncertainty": "skipped: no credible forecast to add; uncertainty carried by 'says'",
     "payoff": "used: sentences 7-8, the side-door insight",
     "follower_conversion": "used: practical action plus a memorable insight (sentence 9)"},
   "payoff": "AI doesn't need to break the front door; it finds the one weak side door, which is why one signup page shut down a service students need.",
   "promise": "how AI found a hole at the SAT's maker and what it means for you",
   "payoff_sentence": 8,
   "insight": "Most coverage says 'data breach'; the point is that AI makes finding the one neglected entry point cheap, so a minor signup page became a financial-aid outage.",
   "evidence_vs_interpretation": "Evidence: College Board's statements and the two reports. Interpretation (my read): the front-door/side-door lesson.",
   "micro_hooks": [{"sentence": 3, "type": "turning point"}, {"sentence": 5, "type": "meaningful consequence"},
                   {"sentence": 6, "type": "result that challenges expectations"}],
   "next_loop": {"opens": "watch for when CSS Profile comes back and how colleges handle the deadlines", "tracked": False},
   "series": "What Nobody Is Explaining", "audience_promise": "I connect technology with real-world consequences",
   "next_milestone": "CSS Profile and new accounts restored; college deadline guidance; 5 Dec 2026 SAT",
   "experiment": {"variable": "hook structure", "variant": "bold claim + payoff (attributed company claim)"}},
})

# ---- V9/V10 production fields (storyboard timings from the tool's own pace estimate) ----
sys.path.insert(0, BASE + "src")
from creatoros.scripts import lint
from creatoros.editing.align import script_sentences
sents = script_sentences(script)
durs = [lint.estimate_seconds(x, "v11")["seconds"] for x in sents]
total = lint.estimate_seconds(script, "v11")["seconds"]
k = total / sum(durs)
OWN = "Creator footage (own)"
ROWS = [
 ("talking-head", "Creator to camera, chest-up, raised eyebrows", "AI FOUND THE HOLE", "Text punches in word by word", "Cut", "Soft hit", OWN),
 ("screen", "Screenshot of College Board's 'Security Incident Updates' page, dated 27 Nov 2026, 'sophisticated AI tools' highlighted", "COLLEGE BOARD SAYS: AI TOOLS", "Slow push-in; highlight box", "Slide left", "Click", "College Board website screenshot, credited on screen (editorial-press)"),
 ("b-roll", "Screenshot of BleepingComputer's 28 Nov headline about unauthorized password changes", "PASSWORD CHANGED EMAILS · THANKSGIVING", "Notification-style card", "Cut", "Notification ping", "BleepingComputer screenshot, credited on screen (editorial-press)"),
 ("graphic", "Own graphic: two switches, 'NEW ACCOUNTS' and 'CSS PROFILE', flip to OFF", "CSS PROFILE: OFFLINE", "Switches flip off", "Cut", "Switch click", "Own graphics (data: College Board)"),
 ("graphic", "Own calendar graphic: Dec 1 (some aid deadlines) and Dec 5 (SAT) circled", "DEC 1 · DEC 5", "Calendar dates circle in", "Cut", "Tick", "Own graphics (data: BleepingComputer, College Board)"),
 ("split", "Left: creator; right: CBS News quote card 'the subset of users impacted is small' (credited)", "SMALL GROUP · NO EVIDENCE ON SCORES", "Quote card slides in", "Cross-dissolve", "Soft whoosh", "Creator footage (own) + CBS quote card, credited (editorial-press)"),
 ("talking-head", "Creator to camera, slower, lean in", "MY READ", "Music dips", "Cut", "None", OWN),
 ("graphic", "Own simple animation: a locked front door, then a small side door opening (clearly illustrative)", "THE WEAK SIDE DOOR", "Door animation", "Cut", "Door creak (licensed library)", "Own graphics"),
 ("talking-head", "Creator to camera, small smile, direct", "CHANGE YOUR PASSWORD", "End card hold 1 s", "Cut to end card", "Soft resolve", OWN),
]
assert len(ROWS) == len(sents), (len(ROWS), len(sents))
sb, t = [], 0.0
for (tr, foot, ost, mg, trans, sfx, lic), sent, d in zip(ROWS, sents, durs):
    e = round(t + d * k, 1)
    sb.append({"line": sent, "start_s": round(t, 1), "end_s": e, "treatment": tr, "footage": foot, "on_screen_text": ost, "motion_graphics": mg,
               "transition": trans, "sfx": sfx, "source_licensing": lic})
    t = e
p["storyboard"] = sb
p["recording_v9"] = {"opening_expression": "Raised eyebrows and a slight lean in on 'AI found the hole'.",
  "emphasis": ["AI found the hole", "weak signup page", "Thanksgiving", "December 1", "December 5", "side door"],
  "pauses": ["after 'Bad timing'", "before 'My read'", "before the last line"],
  "pronunciation": ["SAT: S-A-T", "CSS Profile: C-S-S Profile", "College Board: two words, even stress"],
  "framing": "Vertical 9:16, chest-up medium close-up, eyes on the upper third; headroom for text; plain background.",
  "pace": "Natural and clear (about 140 words per minute); slow down on 'My read'.",
  "gestures": "Point to temple on 'AI found'; open palms on 'switched off'; count two fingers on the dates; mime a door on 'side door'."}
p["music"] = {"style": "Low, curious-tense electronic bed, about 90-100 BPM, no lyrics",
  "track_suggestion": "Search your licensed library for 'minimal tense tech pulse' (YouTube Audio Library free, or Epidemic Sound / Artlist if subscribed). No specific track is claimed as licensed.",
  "licensing": "Use only a track your account is licensed to use on Instagram; keep the licence record",
  "opening_cue": "Bed starts under the first word, low", "beat_changes": ["Small lift on 'Thanksgiving'", "Hit on the dates", "Near-silence on 'My read'"],
  "sfx": ["Soft hit on the hook", "Notification ping on the email line", "Switch clicks", "Soft resolve at the end"],
  "dialogue_music_balance": "Dialogue normalised to about -14 LUFS; music around -27 dB under speech, up to about -20 dB in gaps",
  "ending_cue": "Clean resolve on 'return', 1 s tail"}
p["distribution"] = {"cover_headline": "AI found the hole in the SAT's maker",
  "thumbnail_concept": "Creator beside a locked door graphic with a small open side door; bold 'AI FOUND THE HOLE'",
  "posting_angle": "How AI changes attacks, through a story every student family recognises, with a practical step",
  "engagement_question": "Did you get a College Board password email this week?"}
p["production_handoff"] = {"pipeline": ["GitHub editing tools", "saved references", "creative analysis", "transcript-based storyboard", "editing", "audio restoration", "music", "color grading", "4K rendering", "QC"],
  "output_resolution": "2160x3840",
  "audio": "Denoise and de-reverb dialogue, gentle compression, normalise to -14 LUFS with -1.5 dB true peak; tighten pauses over 0.45 s without clipping words",
  "captions": "Word-level burned-in captions from captions.txt, 2-5 words per line; highlight 'AI', the dates and 'side door'; keep clear of the bottom UI",
  "broll_list": ["College Board security update page (screenshot, credited)", "BleepingComputer headline (screenshot, credited)",
                 "CBS News quote card (credited)", "Own graphics: switches, calendar, door animation"],
  "notes": "No stock hacker footage, no invented demos; credit every screenshot on screen."}
json.dump(p, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
print("ok", len(cands))
