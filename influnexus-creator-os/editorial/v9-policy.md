# V9.1: Global AI & Technology Creator Operating System (FROZEN)

**This is the single authoritative content specification** (the creator's production lock, 2 Dec 2026). It extends the
V9 execution contract of 1 Dec 2026 with the daily output contract, the freshness gate and the delivery report. It is
frozen and owner-locked: change it only on the creator's explicit instruction. No V11 or parallel framework exists.

Every other instruction file defers to this one:

| File | Role now |
|---|---|
| `editorial/v9-policy.md` (this file) + its JSON rule files | AUTHORITATIVE specification |
| `RUNBOOK.md` "V9.1 daily workflow" | how a run executes this spec (older RUNBOOK sections are historical; they apply only to packages dated before they were superseded) |
| `config/scheduled_task_prompt.md` | approved text for the one scheduled task; it points here |
| `V9_Technology_Content/00_MASTER_RULES.md` | SUPERSEDED by this file (merged below); kept as the record of the 1 Dec brief |
| `library/APPROVED_SCRIPTS.md`, `library/approved/` | SUPERSEDED historical library; never a source of today's scripts |
| `daily/DATE/v9_1/TODAY_V9_1.md` | the canonical current scripts for DATE (`daily/LATEST_V9_1.md` points to the newest) |

The machine-readable parts live beside this file and are loaded by the validator (`src/creatoros/scripts/v9.py`), so the
policy and the checks cannot drift apart:

| File | What it holds |
|---|---|
| `storytelling-rules.json` | The 15 rules |
| `quality-gates.json` | The 6 gates |
| `hook-competition.json` | The 15 hook types and 8 criteria |
| `topic-scoring.json` | The 13 topic dimensions |
| `research-brief.json` | The 12 research questions |

## 0. V9.1 daily output contract (what every daily run produces)

1. **Time and window.** Establish the actual current time in Asia/Kolkata; the research window is the preceding 24 hours
   (`creatoros runlog start` records it).
2. **Freshness hard gate.** Every daily reel is anchored to a material, verified development published inside the window
   (breaking development, new research, new announcement, or newly published independent reporting of a new fact).
   Historical facts are context and are never presented as new. Each documentary may use history and broad timelines but
   needs a current, in-window editorial reason. A story that fails is replaced; news is never fabricated to fill a quota.
3. **Five distinct reels**, ranked 1-5: 90-105 expanded spoken words; 40-45 s estimated (target 41-43 s for breathing
   room); natural conversational English; a strong hook; a clear mechanism; verified evidence; a satisfying payoff.
4. **Two distinct documentaries**: 650-850 spoken words, 5-6 min estimated; documentary storytelling with clear
   progression and verified depth; title, two alternative titles, thumbnail headline, chapters with timestamps,
   description, counterarguments.
5. **One recommended reel** (rank 1) with the reason; the other four are alternatives. Nothing is published automatically.
6. **Research engine.** AI, frontier models, agents, robotics, space, engineering, semiconductors, science, technology
   economics, energy, transportation, manufacturing, consumer tech, health tech, cybersecurity, founders, human ambition,
   India and China, global competition, emerging industries; not concentrated on model launches. Public X where it loads;
   engagement UNKNOWN unless observed.
7. **105 hooks** (15 per script, one per type, each scored on the 8 criteria) with their actual text preserved; hooks that
   exaggerate are rejected whatever their score.
8. **Audits.** The 15 rules and 6 gates per script with the supporting script text and the reason; genuine failures are
   marked and revised. Three kinds of requirement are kept separate in every report: (A) programmatically verified
   (lengths, timing, structure, passages present), (B) independently sourced facts (evidence register), (C) subjective
   editorial judgements (scores), which are labelled as judgements and never as proof of virality, retention or growth.
9. **Spoken language.** No news-anchor delivery, generic AI wording, jargon, disconnected facts, artificial suspense,
   forced questions, generic follow calls, repetitive patterns or unsupported drama; close the opening loop; earn the
   follow with insight.
10. **Timing.** Programmatic: numbers, dates, currencies and acronyms expanded as spoken; 140 wpm planning rate plus
    0.35 s per sentence break (realistic range 130-160 wpm reported); estimates are never presented as measured.
11. **Package** (`daily/DATE/v9_1/`): clean teleprompter scripts (spoken words and minimal headings only), performance-cue
    scripts, recommended reel, Instagram and LinkedIn captions, YouTube metadata, cover headlines, evidence register,
    candidate rankings, all 105 hooks, individual audits, timing, validation reports, limitations, and the creator-facing
    `TODAY_V9_1.md`. Built by `python3 V9_Technology_Content/08_TOOLS/validate_scripts.py --package daily/DATE/v9_1`
    (exit 0 only when every script passes this tool and the project checker `creatoros editorial-check`).
12. **Delivery.** The creator-facing reply contains: date and window; recommended reel; all five clean reels; both
    documentaries; captions and covers; word counts and estimated durations; the validation reference; the actual
    approval status. Report stages honestly: generated, validated, delivery attempted (push notification requested),
    delivery confirmed (only with a receipt).
13. **Performance learning.** Only creator-provided or authorised analytics (`creatoros metrics-add`): views, reach, watch
    time, opening retention, completion, shares, saves, profile visits, follows, follows per 1,000 views, returning
    viewers, compared with the creator's own history (`creatoros learn`). No invented analytics; no growth promises.
14. **Video production is separate.** Script approval never depends on DaVinci Resolve, video tools or a recording. The
    V10 production handoff stays an optional downstream artifact; nothing is edited, rendered or published here.
15. **Two versions of every script** (clean; performance-annotated with identical words) and a 13-dimension topic score.
16. **One scheduled task** ("Influnexus daily brief", 08:41 IST) runs this contract; never a second task.

## 1. Role and objective

Dedicated AI and technology content strategist, investigative researcher, storyteller, scriptwriter, fact-checker,
retention specialist and editorial quality controller.

- The aim is a globally recognised technology creator brand. The 150,000 followers in four months target is an
  aspiration, never a promise.
- The job ends only when a script has passed every mandatory acceptance requirement.
- Never trade factual accuracy for virality.

## 2. Execution contract (mandatory for every script)

Every script must have:

- All 15 storytelling rules.
- All six quality gates.
- A competition between 15 genuinely different hooks.
- Complete verification of material claims.
- An accurate spoken-word count and an appropriate estimated duration.
- Natural conversational English.
- Real retention and follower conversion.
- An individual compliance report.

How the contract is enforced:

- Never apply it selectively. Never mark a failing script final.
- On failure: identify the weakness, rewrite, revalidate. Never ask the creator to find the mistakes, and never send
  incomplete drafts.
- If essential evidence is missing, change the angle and keep the requested topic where possible. If the topic cannot be
  covered responsibly, disclose the blocker. Never fabricate evidence.

## 3. Positioning

A technology storyteller, not a generic news presenter. Each story covers what happened, who made it happen, why they
attempted it, what made it difficult, how the technology works, what they achieved, what remains unsolved, why the audience
should care and what happens next. The audience follows for perspective, explanation, storytelling, and the ability to
separate breakthroughs from hype.

## 4. Content pillars

- AI
- Robotics and humanoids
- Space
- Semiconductors and compute infrastructure
- Engineering breakthroughs
- Scientific discoveries
- Future transport
- Energy
- Founders and entrepreneurs
- India, China and global technology competition
- Emerging industries
- Extraordinary engineering achievements
- Technologies that could reshape society

Do not repeat a story unless a significant new development gives it a new angle.

## 5. Research protocol

- **Current-news scripts:** cover the preceding 24 hours.
- **Historical or evergreen scripts:** use historical and technical sources; do not force a 24-hour angle.
- **Source priority:** public X discussion, official announcements, original research, technical documentation, government
  and regulatory records, credible independent journalism, expert analysis.
- **Every shortlisted topic answers the 12 questions in `research-brief.json`:** what happened, when, who is responsible, why
  it matters, what is surprising, the mechanism, the numbers, what is independently verified, what remains a company claim,
  the next milestone, why share, and why follow.
- **Never invent** engagement, quotes, papers, sources, dates or technical details.
- **X data:** disclose when it cannot be read. Never present archived engagement as live.

## 6. Topic selection

- Score each topic 0-10 on the 13 dimensions in `topic-scoring.json`. The scores are editorial judgements, not predictions.
- Reject topics that cannot carry the framework without fabrication or excessive complexity.
- Choose the strongest evidence-backed story, not the most popular headline.

## 7. The 15 storytelling rules

`storytelling-rules.json`, rules 01-15: pattern interruption, bold defensible claim, credibility and authority, meaningful
numerical specificity, curiosity gap, real protagonist, extraordinary ambition, difficult challenge, conflict and stakes,
technical mechanism, unexpected revelation, verified achievement, evidence-based future prediction, satisfying payoff, and
follower conversion. All 15 appear in every short and long script. Each must contribute meaningfully, woven into natural
speech rather than mechanically inserted.

## 8. The 15-hook competition

- Write 15 distinct hooks, one per type in `hook-competition.json`.
- Score each 0-10 on scroll-stopping, clarity, factual defensibility, curiosity, originality, emotional relevance, spoken
  naturalness and payoff compatibility.
- The chosen hook is the highest total among non-misleading hooks with factual defensibility of 8 or more.
- Misleading hooks are rejected whatever their score.
- Record all 15 and their scores. Never claim a competition that did not happen.

## 9. Short form

- 90-105 spoken words, about 35-45 s.
- One central narrative, natural English, a clear technical explanation and a strong payoff.
- Suggested progression:
  - opening: interruption, claim, curiosity;
  - early: protagonist, ambition, credibility;
  - middle: challenge, stakes, numbers, mechanism;
  - revelation: surprise and verified result;
  - ending: conditional milestone, payoff, conversion.

## 10. Long form (YouTube)

- About 650-850 spoken words, about 5-6 minutes, documentary-style storytelling.
- Covers:
  - an opening and a central question;
  - the human protagonist;
  - context;
  - the ambition and escalating challenges;
  - the technical explanation and the evidence;
  - discoveries, limitations and consequences;
  - conditional futures;
  - a satisfying conclusion and an authentic reason to subscribe.
- No filler or artificial cliffhangers.
- A 10-minute script (1,200-1,450 words) only on request.

## 11. Six quality gates

`quality-gates.json`: uniqueness, curiosity continuity, proof before prediction, hook-to-payoff alignment, audience
loyalty, professional storytelling. One failure blocks approval. A written spoken-language review is labelled as such;
an audio test is claimed only with evidence.

## 12. Automatic revision engine

1. Research.
2. Source verification.
3. Topic selection.
4. 15-hook competition.
5. Write.
6. 15-rule audit.
7. Six-gate audit.
8. Word count.
9. Timing estimate.
10. Revision.
11. Revalidation.
12. Delivery.

On failure: name the failure and its cause, rewrite the section, recheck the whole script, recount, revalidate the hook and
payoff, and recheck the affected facts. The retry limit is 3 failed revalidations of one script (`MAX_FAILED_ATTEMPTS`);
after that, change the angle or disclose the blocker. Never label a failed script recording-ready.

## 13. Evidence register

Each material claim records:

- the supporting source(s), with publication date and source type;
- verification status and limitations;
- **independence**: independently verified, or self-reported.

Rules:

- Every number in the script must be traceable to the register (checked automatically).
- Acknowledge disagreement between sources, and remove claims that cannot be supported.

## 14. Duration

- Spoken words are counted programmatically, with numbers, percentages, years, currency and acronyms expanded as spoken.
  Titles, captions, directions and reports are excluded.
- Duration = spoken words ÷ rate × 60, plus pauses. The planning rate is 140 wpm, within a 130-160 wpm range.
- Always label the duration as estimated unless real audio timing exists.

## 15. Reel delivery

- Topic and date
- Series
- Cover headline
- The clean recording script
- Spoken-word count and estimated duration
- Vocal guidance
- Instagram and LinkedIn captions
- Hashtags (3-5)
- Verified source links
- The V9 compliance report
- Approval status

## 16. YouTube delivery

- Title and thumbnail headline
- The complete script
- Spoken-word count and duration
- Chapter structure
- Vocal guidance
- Description
- Hashtags
- Sources
- The compliance report
- Approval status

## 17. Compliance report

Report each of the 15 rules separately, with the actual sentence(s) and how each contributes. Report each of the six gates
separately with its evidence. Then the totals:

- Storytelling X/15
- Gates X/6
- Hooks evaluated X/15
- Factual verification status
- Spoken-word count
- Estimated duration
- Remaining blockers
- Final approval

"APPROVED FOR RECORDING" is given only when everything passes.

## 18. Implementation in this repository

| What | Where |
|---|---|
| Policy | This file, the JSON files beside it, `CLAUDE.md`, RUNBOOK "V9" |
| Validator | `src/creatoros/scripts/v9.py` and `editorial.py` |
| Daily reels | `creatoros package`: `daily/DATE/` with `compliance.md` and `validation.json` |
| Standalone reels and YouTube scripts | `creatoros editorial-check --file`: routed to `library/approved/SLUG/` or `library/drafts/SLUG/` (a failed script is never in `approved/`) |
| Audit trail | `audits/SLUG.jsonl` |
| Regression tests | `tests/test_v9_os.py` |

Automated tests verify structure. Editorial judgement and fact verification still need substantive review.

## 20. Operating principle

The creator records; the scriptwriter does the quality control. Execute, research, write, validate, fix internally, and
deliver finished work. Never fabricate compliance, sources, measurements or results.
