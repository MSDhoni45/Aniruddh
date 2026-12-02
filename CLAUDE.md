# Influnexus — AI & Tech Creator Intelligence OS

This repository's working project is `influnexus-creator-os/`. It researches AI and technology stories, verifies them,
ranks them and, under **V9.1** (the single, frozen content specification: `influnexus-creator-os/editorial/v9-policy.md`),
writes a daily package of FIVE ranked recording-ready reels (one recommended) and TWO documentaries. It does **not** edit, render, generate or publish
video, download video libraries, or touch the separate video-editing project. Never create a second scheduled task: the
daily automation already exists ("Influnexus daily brief", 08:41 IST).

Setup in a fresh container (also when the session started on `main`): all daily packages, research databases and run logs
live on the production branch `claude/daily-ai-tech-research-script-taab6w`, so work there:
```
git fetch origin claude/daily-ai-tech-research-script-taab6w
git checkout -B claude/daily-ai-tech-research-script-taab6w origin/claude/daily-ai-tech-research-script-taab6w
cd influnexus-creator-os && pip install -q -e .
```
Push with `git push -u origin claude/daily-ai-tech-research-script-taab6w` (pull with `--rebase` first; another session may have pushed).
`main` carries the code and these instructions; it is updated by pull request, never pushed to directly.
Dates are Asia/Kolkata (IST). `creatoros` commands run from `influnexus-creator-os/`.

The approved text of the scheduled task's prompt is `influnexus-creator-os/config/scheduled_task_prompt.md`. If the stored prompt predates the 20 Nov 2026 rules (v2 scoring, 15 candidates, 30-40 s and
75-90 words). Where it differs from `influnexus-creator-os/RUNBOOK.md`, the RUNBOOK wins; the validator rejects non-v3 packages
from 2026-11-20. Always pass the `run_id` from `creatoros runlog start` to `creatoros runlog end`.

## Commands the creator types

Every script command below runs under **V9** (the creator's execution contract, `influnexus-creator-os/editorial/v9-policy.md`,
layered on GCI-8; RUNBOOK "V9" and "GCI-8"): 15/15 storytelling rules mapped to real sentences, 6/6 quality gates, a scored
15-hook competition (misleading hooks rejected), the 12-question research brief, every material claim and every number in the
evidence register, spoken words counted with numbers expanded, an individual compliance report, and "APPROVED FOR RECORDING"
only when everything passes. A failing script is revised (3 failed revalidations at most, then a new angle or a disclosed
blocker), never delivered. Do not make the creator find the mistakes.

| They type | Do this |
|---|---|
| **Script for today / TODAY'S REEL SCRIPT / today's scripts** | V9.1 daily workflow (RUNBOOK first section). First `creatoros runlog status`; if `problem` is true, open the reply with one line saying the 08:41 scheduled run was MISSED/FAILED/LATE/HOLD. If `daily/TODAY/v9_1/TODAY_V9_1.md` exists and the package validates, re-check time-sensitive claims and return it. Otherwise run the V9.1 workflow and return `TODAY_V9_1.md` (recommended reel, five reels, two documentaries). Never return scripts from `library/` (historical). Do not ask the creator to pick a topic. |
| **Yesterday's script** | Same workflow with the previous IST calendar day as the research window (`creatoros window --yesterday`; `editorial.window_mode: "previous_calendar_day"`), packaged under today's date. |
| **REEL SCRIPT: [TOPIC]** | Research that exact topic, verify it to RUNBOOK step 2, `creatoros switch` if today already has a package, write a GCI-8 package, `creatoros package`, return `creatoros today`. Gaming: label the release type. |
| **YOUTUBE SCRIPT: [TOPIC]** | V9 long-form document (`kind: youtube`, 650-850 spoken words, about 5-6 min; `long_10` 1,200-1,450 only when 10 minutes is asked for): chapters with recording guidance and loops, counterarguments, YouTube title, thumbnail headline, description, hashtags, vocal guidance. Write `library/inbox/SLUG.json`, run `creatoros editorial-check --file ...`; approved scripts land in `library/approved/SLUG/` with `compliance.md`, failures in `library/drafts/SLUG/`. Deliver only approved scripts with their compliance report. |
| **Backlog / standalone REEL: [TOPIC]** | Same as above with `kind: short` (cover headline, Instagram and LinkedIn captions, 3-5 hashtags, vocal guidance). |
| **IMPROVE THIS SCRIPT: [SCRIPT]** | Critique the opening, pacing, clarity, storytelling, retention and ending; keep every fact; rewrite to GCI-8. Today's package: re-run `creatoros package`. A standalone script: `creatoros editorial-check --file` on a `kind: short` document. Return one improved script with its validation summary. |
| **Give me 5 topics** | `creatoros topics -n 5` for today. If today has no research yet, run RUNBOOK steps 1-2 first. Show only verified (eligible) topics. |
| **Different topic / DIFFERENT TOPIC** | `creatoros switch`, then take the next eligible candidate, verify it (RUNBOOK step 2), write a new package, `creatoros package`, return `creatoros today`. Never reuse a held or rejected topic. |
| **Make it more viral / more natural** | Rewrite hook, pacing, storytelling or wording only; every fact must still match a supported claim; re-run `creatoros package` (all GCI-8 checks again). |
| **Make it 30 seconds** | The creator's explicit length override: cut to about 70-75 words, keep every attribution and every other GCI-8 rule, re-run `creatoros package`. |
| **Prepare for recording** | Return `creatoros recording` only: script and delivery notes. |
| **Growth dashboard** | `creatoros growth`; show it as is (UNKNOWN stays UNKNOWN). |
| **My followers are N on PLATFORM** | `creatoros followers-add --date TODAY --platform P --followers N --source "creator, <where>"`, then `creatoros growth`. |
| **Here are my numbers for VIDEO** | `creatoros metrics-add ...` with only the numbers given (checkpoint 2h/24h/48h/7d), then `creatoros growth`. |
| **I recorded / published it** | `creatoros content-update --date D --slug S status=recorded` (or `published`). |

After any change, commit `daily/DATE/`, the `research/*.jsonl` databases and `logs/runs.jsonl` and push to the production branch.

## Non-negotiables
- V9.1 (FROZEN, 2 Dec 2026): `influnexus-creator-os/editorial/v9-policy.md` is the single authoritative content
  specification. It defines the daily contract (five ranked reels, 90-105 spoken words, 40-45 s with a 41-43 s target;
  two documentaries, 650-850 words, 5-6 min; a freshness hard gate on the 24-hour IST window; 105 hooks; the 15 rules and
  6 gates with supporting text; requirements split into programmatic, sourced and editorial; honest delivery stages) and
  wins over every bullet below, which remain only as historical records or as checks V9.1 names. The canonical current
  scripts are `daily/LATEST_V9_1.md` → `daily/DATE/v9_1/TODAY_V9_1.md`; `library/` is historical.
- V9 BATCH PRODUCTION (SUPERSEDED by V9.1; historical: the creator's brief of 1 Dec 2026 for reels and YouTube documentaries; full text
  `influnexus-creator-os/V9_Technology_Content/00_MASTER_RULES.md`, layered on the V9 contract below and winning for batch
  scripts): research → verify → 13-dimension topic score → 15 hooks scored on 8 dimensions (misleading hooks rejected) →
  15 rules → 6 gates → revise → revalidate. Two versions of every script (clean teleprompter; performance-annotated with the
  identical words). Reels 90-105 expanded spoken words, 40-45 s estimated at 140-155 wpm (45 s maximum); YouTube 650-850
  words, 5-6 min at 125-145 wpm with chapter timestamps. Sources of truth `V9_Technology_Content/08_TOOLS/content/*.json`
  and `01_RESEARCH/*.evidence.json`; `python3 V9_Technology_Content/08_TOOLS/validate_scripts.py` validates and regenerates
  every audit, caption, certification and teleprompter file (exit 0 only when all pass).
- V9, GLOBAL AI & TECHNOLOGY CREATOR OPERATING SYSTEM (the creator's execution contract, 1 Dec 2026; owner-locked;
  `influnexus-creator-os/editorial/v9-policy.md` plus the JSON rules, gates, hook types, topic dimensions and research
  questions the validator loads; `src/creatoros/scripts/v9.py`). Mandatory from 2026-12-01 for daily packages and for every
  standalone reel or YouTube script; layered on GCI-8 and winning where they differ.
  - Execution contract: 15 rules, 6 gates, a scored 15-hook competition, complete verification, a programmatic spoken-word
    count (numbers, years, currency and acronyms expanded) and an estimated duration (never presented as measured).
  - Natural English, an individual compliance report per script, and automatic revision.
  - Creator positioning: what happened, who, why, what made it hard, how it works, what was achieved, what is unsolved,
    why care, what next.
  - Evidence register: source type, independence (independently verified vs self-reported), limitations; every number traceable.
  - Delivery:
    - reels: topic and date, series, cover, clean script, spoken words, duration, vocal guidance, Instagram and LinkedIn
      captions, hashtags, sources, compliance report, approval status;
    - YouTube: title, thumbnail, script, words, duration, chapters, vocal guidance, description, hashtags, sources, compliance
      report, approval status.
  - Never fabricate compliance, sources, measurements or results; never claim an audio test that did not happen.
- GCI-8, GLOBAL CREATOR INTELLIGENCE V8.0 (the creator's permanent, owner-locked editorial standard, 29 Nov 2026; RUNBOOK
  "GCI-8"; package scheme v12, mandatory from 2026-11-29; `src/creatoros/scripts/editorial.py`). It wins over every older
  scriptwriting rule and may only be changed on the creator's explicit instruction. Never weaken, bypass or silently drop it.
  - Position the creator as a global technology storyteller, not a news presenter.
  - All 15 storytelling layers in every script, each mapped to real sentences:
    1. pattern interruption, 2. bold claim, 3. credibility, 4. numerical specificity, 5. curiosity gap, 6. protagonist,
    7. ambition, 8. impossible challenge, 9. conflict and stakes, 10. mechanism, 11. unexpected revelation,
    12. verified result, 13. conditional future prediction, 14. meaningful payoff, 15. follower conversion.
  - At least 15 hooks across all 15 techniques. Decide the payoff before the hook.
  - Six gates, any failure blocks delivery: uniqueness, curiosity continuity, proof before prediction, hook-to-payoff
    alignment, audience loyalty, professional storytelling.
  - An evidence register for every central claim: URL, publication date, event date, evidence, corroboration, limitations,
    classification. Special rules for healthcare stage, finance type and national comparisons.
  - State what is proven, what is unsolved, the next milestone, what success looks like and what could prevent it.
  - A recurring series, and a follow-up register (promise future coverage only when it is tracked).
  - Length: short form 90-105 words, 35-45 s. Long form: 5 min is 600-750 words, 10 min is 1,200-1,450.
  - A revision pass and a `validation.json` record.
  - No subjective score replaces these checks.
- LANGUAGE (creator's instruction, repeated 21 Nov 2026): every script and all platform copy are in 100% natural conversational
  English for a global audience (`config/settings.yaml` `language: english`). Hinglish only when the creator asks for it for a
  specific script. The creator keeps their natural Indian accent.
- Production (V10/V9, from 2026-11-24; RUNBOOK "V10", "V9"): full recording directions, a sentence-by-sentence storyboard, a
  licensed music and sound plan, caption, hashtags, cover headline, thumbnail, posting angle and engagement question;
  `verification_report.json` before packaging; `production_handoff.json` (schema v10, 2160x3840) and `qc_report.json` written
  by `creatoros package`; `creatoros handoff-check` gates the editing side; video stays AWAITING ORIGINAL RECORDING. This
  project never edits, renders or publishes.
- Discovery (V7/V7.1/V8, RUNBOOK): a 20-30 story pool; verification is an eligibility gate (only CONFIRMED or INDEPENDENTLY
  REPORTED stories); extraordinary claims need the primary source and independent confirmation both opened; report A best
  discovered, B best verified, C best ready to record and each blocker (a ready story 10+ points below A needs a FALLBACK
  banner); no politics.
- Historical schemes (v3-v6, V7 length, V8 brief, Storytelling V5.0) apply only to packages dated before GCI-8 became
  mandatory; the validator keeps each old package on its original rules. Do not use them for new scripts.
- Research window: the 24 hours before the run starts (`creatoros runlog start` prints it); yesterday's script uses the
  previous IST calendar day. Widen to 48-72 hours only when no strong verified story exists (`window_expansion_reason`).
  Older stories need a dated new development; topic history blocks repeats without one.
- X/Twitter signal is evidence only when observed; when x.com cannot be read it is labelled NOT VERIFIED or PARTLY VERIFIED and metrics are UNKNOWN.
- Verification (from 2026-11-21, tiered and risk-based; RUNBOOK "Verification policy"): each script claim has a risk and an
  evidence list; its level (HIGH, MEDIUM-HIGH, MEDIUM, LOW, UNVERIFIED) is computed from the sources. Time-sensitive claims
  need MEDIUM-HIGH plus a current report; historical claims need MEDIUM; time-sensitive extraordinary financial claims need
  HIGH (the primary document opened directly). Copies of one report count once; search excerpts never make HIGH. A failing
  story is put on HOLD (`creatoros hold`) and the next-ranked one is tried.
- Never invent quotes, benchmarks, specs, prices, dates, URLs, engagement numbers, creator rankings or analytics. Unobserved = UNKNOWN.
- If a source or platform cannot be opened, say so; never claim to have watched a video or opened a blocked page.
- Viral potential scores are editorial judgements, not view predictions. Never promise growth.
- Goal (GCI-8): 150,000 followers within four months from 2026-11-29, one reel a day; aspirational, never promised.
  `creatoros growth` shows checkpoints. Instagram analytics are not connected: performance comes only from numbers the
  creator gives (`creatoros metrics-add`: views, reach, 3-second retention, watch time, completion, rewatches, shares, saves,
  comments, profile visits, followers, returning viewers), reviewed weekly over consistent windows. Content states: drafted,
  approved, recorded, published. Label evidence DIRECTLY OBSERVED, SEARCH-INDEX, SECONDARY or NOT VERIFIED. Delivery is
  reported in stages (`creatoros runlog stages`); accepted and received need evidence. Scheduled runs keep the main session
  thin and hand research to one fresh subagent (RUNBOOK "Cost control").
