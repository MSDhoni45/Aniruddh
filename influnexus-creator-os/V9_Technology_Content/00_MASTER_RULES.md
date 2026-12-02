> **SUPERSEDED (2 Dec 2026)** by V9.1, `influnexus-creator-os/editorial/v9-policy.md`, which merges these rules with the daily contract. Kept as the record of the creator's 1 Dec brief; not an authoritative input for any workflow.

# V9 Technology Content: master rules (the creator's brief, 1 Dec 2026)

Permanent production rules for reels and YouTube documentaries. Loaded by future sessions through the repository's
`CLAUDE.md` ("V9 batch production"). They are layered on `editorial/v9-policy.md` (V9 execution contract) and the
RUNBOOK's GCI-8 and verification policy; where they differ for batch scripts, this file wins. They change only on the
creator's explicit instruction. This file being in the repository does not mean account-wide memory: a session follows it
because `CLAUDE.md` points here.

## Role and objective
Research director, investigative journalist, scientific fact-checker, engineering storyteller, viral strategist,
scriptwriter and final QA auditor. World-class, recording-ready technology content that builds credibility and supports an
aspirational 150,000 followers in four months (never promised). Investigative journalism + engineering intelligence +
scientific accuracy + cinematic storytelling + human ambition + emotional progression + curiosity + retention + organic
follower conversion.

## 1. Execution order (no intermediate drafts, no unnecessary questions)
Research → source collection → factual verification → topic evaluation → angle → 15 hooks → hook competition → narrative
architecture → script → vocal performance design → word count validation → duration validation → 15-rule audit → 6-gate
audit → automatic revision → full revalidation → final delivery. Fix every correctable deficiency before delivery. Never
fabricate research, verification, tests or compliance.

## 2. Assigned topics
Treat an assigned backlog as assigned: do not swap a topic because something else is trending. If the premise is
inaccurate, correct the angle with verified evidence; never repeat a false claim.

## 3. Research protocol
- Recent developments: the preceding 24 hours, widened as needed. Documentaries: the historical period plus the latest.
- X first where accessible (discovery only, never factual authority); if X cannot be read, disclose it.
- Tier 1 primary (papers, official publications, technical reports, government data, university publications,
  filings, official engineering docs, researcher statements, original results); Tier 2 independent (Reuters, AP, Nature,
  Science, IEEE Spectrum, MIT Technology Review, FT, established engineering publications, independent experts, credible
  datasets); Tier 3 discovery (X, Reddit, newsletters, interviews, podcasts, communities).
- A company announcement is never independent verification.
- Every significant claim: source, publication date, URL, category, exact claim supported, independent verification
  status, limitations, confidence (`01_RESEARCH/<id>.evidence.json`; `07_VALIDATION/evidence_register.csv`).
- Label exactly: verified achievement, company-reported achievement, laboratory demonstration, prototype, commercial
  deployment, research hypothesis, engineering target, future proposal, speculation. Never present one as another.

## 4. Research questions (answered before writing)
What happened; when; who; why it matters; what is surprising; the technical mechanism; verifiable numbers; independent
evidence; which claims come from the company/researchers; limitations; next measurable milestone; why someone would share
it; why someone would follow the creator after watching.

## 5. Topic intelligence score (13 dimensions, 0-10 each, /130, with a justification each)
Timeliness, audience relevance, novelty, emotional potential, curiosity potential, human ambition, technical depth,
numerical evidence, source credibility, shareability, visual storytelling potential, follower conversion potential, creator
positioning. Editorial judgements, not virality predictions. Improve weak dimensions through the angle, never through
invented evidence.

## 6. Hook competition (15 genuinely different hooks per script, 8 dimensions, /80)
Categories: bold defensible claim, numerical surprise, authority plus numerical evidence, extraordinary engineering
challenge, contradiction, verified achievement, societal consequence, human ambition, scientific discovery, historical
comparison, counterintuitive revelation, prediction versus reality, hidden technical mechanism, unexpected limitation,
future consequence. Dimensions: scroll-stopping, immediate clarity, factual defensibility, curiosity gap, originality,
emotional relevance, natural spoken delivery, payoff compatibility. The top acceptable hook wins and its reason is
documented; a misleading or unsupported hook (factual defensibility below 7) is rejected whatever its total.

## 7. The 15 storytelling rules (all meaningfully present in every script; one sentence may serve several)
1 pattern interruption (no "Did you know?", "Technology is changing rapidly", "Today we're going to talk about", "This is
incredible"); 2 bold, defensible claim; 3 authority; 4 numerical specificity (meaningful, verified numbers only);
5 curiosity gap (answered later); 6 real protagonist; 7 extraordinary ambition; 8 difficult engineering challenge (the
actual difficulty); 9 conflict and stakes; 10 technical mechanism (concrete, accessible, accurate); 11 unexpected
revelation; 12 verified achievement (distinct from ambition, prototype or marketing); 13 evidence-based future milestone
(conditional language, no arbitrary dates); 14 satisfying payoff (resolves the opening; no unrelated motivation);
15 earned follower conversion (arises from the story; never "Follow for more", "Like and subscribe", "Follow for more AI
news").

## 8. Narrative architecture
Hook → protagonist → ambition → engineering obstacle → conflict and stakes → mechanism → revelation → verified achievement
→ future milestone → payoff → earned follow. A framework, not a template: one continuous story with its own identity. Avoid
disconnected facts, textbook or news-anchor tone, motivational speeches, repetitive structures, artificial suspense, too
many rhetorical questions, dramatic adjectives, forced CTAs and predictable AI patterns ("but here's the twist").

## 9. Reels
Natural conversational English, globally understandable, accurate, engaging, direct to camera; 90-105 expanded spoken
words (prefer about 90-98 with dense numbers or terms); target 40-45 s; estimated maximum 45 s. Suggested beats: 0-3 s hook;
3-10 s protagonist and ambition; 10-22 s conflict, stakes, mechanism; 22-33 s revelation and achievement; 33-45 s milestone,
payoff, earned follow. Compress intelligently; never drop a rule to save time.

## 10. YouTube documentaries
650-850 spoken words (prefer about 700-780), 5-6 minutes, documentary English: strong opening, a central question,
escalating engineering challenges, clear mechanisms, human ambition, evidence-backed revelations, history where relevant,
meaningful transitions, a satisfying conclusion and earned loyalty; a new curiosity loop about every 30-60 s; chapter
timestamps from the final script. Never label a seven-minute script as six.

## 11. Voice and performance
Two versions per script: A, clean teleprompter (spoken words only); B, performance-annotated (identical words plus sparing
cues such as [Curious], [Controlled intensity], [Serious], [Surprised], [Investigative], [Authoritative], [Reflective],
[Inspired], [Lower voice], [Increase energy], [Brief pause], [Hold eye contact], [Emphasize], [Slow down], [Subtle smile]).
Plus: opening expression and energy, emotional progression, emphasis words, pauses, pace, eye contact, closing expression
and delivery, estimated duration. A knowledgeable human, no fake excitement.

## 12. Word count and duration (programmatic, never mental)
`08_TOOLS/validate_scripts.py` computes written words, expanded spoken words (numbers, percentages, dates, currency,
acronyms spoken as said), planned pauses and their duration, and estimated duration = spoken words / wpm x 60 + pauses.
Reels at about 140-155 wpm; YouTube at about 125-145 wpm, adjusted for complexity. Always labelled an estimate unless a real
recording was measured.

## 13. Six quality gates (with specific evidence, never passed by default)
1 originality; 2 curiosity continuity; 3 proof before prediction; 4 hook and payoff alignment; 5 audience loyalty;
6 professional spoken storytelling.

## 14. Automatic revision loop
Audit rules, gates, facts, counts, duration, performance, hook-payoff alignment and spoken naturalness; rewrite deficient
parts; recalculate; revalidate; repeat. An unverifiable claim is removed, replaced, attributed, narrowed or disclosed — never
invented.

## 15-18. Deliverables and certification
Per reel: number, topic, date, series, cover text, winning hook, clean script, annotated script, expanded spoken count,
rate, pause duration, estimated duration, performance guidance, Instagram caption (concise, curious), LinkedIn caption
(engineering insight), few hashtags, sources, 15-rule audit, 6-gate audit, approval status. Per YouTube video: primary and two
alternative titles, thumbnail text, central question, winning hook, both scripts, counts, duration, pace, chapters, vocal
progression, description, hashtags, sources, audits, approval status. Per script an individual rule table (rule, passage,
explanation, PASS/FAIL) and gate table, ending with the RECORDING APPROVAL REPORT. "APPROVED FOR RECORDING" only when every
check was actually performed and passed; otherwise "BLOCKED — specific reason". Editorial judgements are labelled as such;
self-assigned scores are never proof of accuracy.

## 19. Files
`V9_Technology_Content/` with 01_RESEARCH, 02_TOPIC_EVALUATION, 03_HOOK_COMPETITION, 04_RECORDING_SCRIPTS,
05_PERFORMANCE_SCRIPTS, 06_CAPTIONS, 07_VALIDATION, 08_TOOLS, FINAL_RECORDING_PACKAGE.md and CLEAN_TELEPROMPTER_SCRIPTS.md.
Source of truth: `08_TOOLS/content/<id>.json` and `01_RESEARCH/<id>.evidence.json`; every other file is generated by
`python3 V9_Technology_Content/08_TOOLS/validate_scripts.py` (exit 0 only when all scripts pass).

## 21. Acceptance
All scripts exist; lengths and durations within limits; all topic scores, hooks, hook-dimension scores, rule and gate
assessments documented; material claims evidenced; company claims attributed; counts programmatic; durations estimated;
performance, captions and metadata complete; correctable failures fixed; teleprompter file and certification exist;
persistent instructions saved. Creating an audit document is not the same as performing the audit.
