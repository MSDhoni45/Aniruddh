# E2E test report: V9.1 scheduled-run instructions

- **Run:** `2026-12-02-scheduled-153816`, an isolated end-to-end test of `config/scheduled_task_prompt.md`.
- **Branch:** `claude/v9-1-e2e-test`, created from `origin/claude/daily-ai-tech-research-script-taab6w` at `99c532d`.
- **Not touched:** nothing was pushed to production or `main`, no notification was sent, and no scheduled task was created, changed or deleted.

**Result: PASS with findings.** Steps 1-5 and 7-9 completed. Step 6 is optional and was not run.

The package has:
- five ranked reels and two documentaries, all APPROVED FOR RECORDING by the validator (exit 0);
- fresh research for this run's window, with nothing copied from the earlier 2 Dec package;
- an independent sentence-by-sentence fact-check, whose 1 error and 14 warnings were fixed before the final validation.

## Timings (IST, 2 Dec 2026)

| Time | Event |
|---|---|
| 15:37:59 | Step 1: fetch and checkout of the production branch, `pip install` |
| 15:38:16 | Step 2: `runlog start`. Research window 2026-12-01 15:38 → 2026-12-02 15:38 IST |
| 15:39:35 | Brief written and research agents A and B launched (commit a06536d) |
| ~15:46 / ~15:48 | Agents A and B finished (445 s and 540 s): 8 verified stories, 29 candidates |
| 15:59:16 | Scripts and builder done; first validator run (commit 792dd64): 0/7 approved |
| ~16:01 | Evidence top-up agent finished (287 s): 10 sources added, Model e error found |
| 16:04:32 | Validator exit 0, 7/7 approved (commit f2232d1) |
| ~16:06 | Fact-check agent finished (154 s): 1 ERROR, 14 WARN |
| 16:08:41 | Fixes applied, validator exit 0, package committed and pushed (commit f966ebb) |
| 16:08:47 | `runlog end` (READY, delivery "not attempted") |

The total from `runlog start` to `runlog end` was about 30.5 minutes. `runlog start` flagged `late_start: true`, because the test ran at 15:38, not at the scheduled 08:41.

## Steps

| # | Step | Result | Evidence |
|---|---|---|---|
| 1 | Fetch the production branch, `pip install -e .` | PASS | `git fetch` and `checkout -B` exit 0; `pip install -q -e .` exit 0. The test branch was then created from that commit (99c532d). |
| 2 | `creatoros runlog start --trigger scheduled --note "e2e-test"` | PASS | Exit 0 (not 5). It printed the run_id, the window (10:08:16Z → 10:08:16Z), commit 99c532d and the source audit (all 8 groups WORKING), and wrote `daily/2026-12-02/source_access.json`. |
| 3 | Thin session: research handed to fresh subagents with `research/_BRIEF.md` | PASS | Two research subagents were used, plus a third for the evidence top-up. They produced 16 `<slug>.md` and `.evidence.json` files and pools `candidates_A.json` (13) and `candidates_B.json` (16). Every quote came from a fetched page; the access fields are honest (`opened` or `search-index`). |
| 4 | Freshness hard gate | PASS | All 5 reels and 2 documentaries have `published_at` inside the window, and `daily_problems()` reported none. Rejected as out of window: Claude lattice attack, Soket AI, AWS Project C2, Moon-soil potatoes, Cygnus capture and others (see the candidate pools). |
| 5 | Package, validator to exit 0, then a fresh fact-check subagent with fixes | PASS | `python3 V9_Technology_Content/08_TOOLS/validate_scripts.py --package daily/2026-12-02/v9_1`, final exit 0. The first run blocked all 7 (evidence levels, hook clause length, gate quotes, sentence length), and these were revised. Fact-check findings were fixed and the validator re-run to exit 0. |
| 6 | V10 production handoff (optional) | NOT RUN | It is optional and never blocks delivery. The video stays AWAITING ORIGINAL RECORDING. |
| 7 | Update `daily/LATEST_V9_1.md`; commit; push | PASS (test branch) | LATEST points to `2026-12-02/v9_1/TODAY_V9_1.md`. `git pull --rebase` and `git push origin claude/v9-1-e2e-test` exited 0 (f966ebb). Per the test override, nothing went to production. |
| 8 | `creatoros runlog notify-check`, then `runlog end` | PASS (override) | `notify-check` **exit 7** (`already_notified: true`, previous run `2026-12-02-manual-125208` at 07:58:35Z). No notification was sent. `runlog end --run-id 2026-12-02-scheduled-153816 --status READY --delivery "not attempted" --channel push --warning ...` exit 0, writing `run_report.json` and `logs/runs.jsonl`. |
| 9 | Reply: run line, full `TODAY_V9_1.md`, delivery stages | PASS | Given in the session reply. |

### Validator final output (exit 0)
```
reel_1: APPROVED | 94 spoken words | ~42.7 s
reel_2: APPROVED | 95 spoken words | ~43.1 s
reel_3: APPROVED | 94 spoken words | ~43.6 s
reel_4: APPROVED | 91 spoken words | ~41.1 s
reel_5: APPROVED | 93 spoken words | ~42.3 s
doc_1: APPROVED | 711 spoken words | ~335.0 s
doc_2: APPROVED | 661 spoken words | ~312.8 s
package files regenerated
```
All durations are estimates, not measured.

### What the fact-check and evidence top-up changed

- **doc_1 (ERROR):** the draft said Model e "lost $2.8 billion in the third quarter". That came from Electrek, and is wrong. Ford's 10-Q shows Q3 2026 EBIT of −$1,058M, while −$2,754M is the nine-month figure. The script now says "about 2.8 billion dollars … first nine months".
- **doc_1 (ERROR):** the draft said "The remaining 1.6 billion…". Per the 8-K, up to $1.6B is the *cash* portion of the up-to-$2.2B charges, not the remainder after $500M. This is fixed.
- **doc_1:** Electrek's 1931 / "95 years" conflicts with Ford's own page, which says the plant was founded in 1930. The script now says "almost a century", and the conflicting hooks were rejected.
- **reel_1 (recommended):** the old hook said "Canada suspects AI helped them". Canada has not attributed NEXCOL itself to AI; the minister says the breach was found while the government was responding to activity that appears to use AI-enabled tools. The hook, captions and cover were rewritten. The 4,600-affected figure is Tier-2 only, so it was taken out of the script and kept only in the LinkedIn caption with attribution.
- **reel_3:** "Mining machines can be moved…" implied a former mining site, which is not sourced. It now reads "Chips can be shipped. A live grid connection can't."
- **reel_4:** "six of the top ten" is now attributed to Factorial.
- **reel_5:** now says "as little as fourteen days" and "AI data centre module".
- **doc_2:** "first year" became "to start with", and the Perkins ownership quote was dropped because the Reuters original could not be opened.

## Ambiguities and failures in the instructions

1. **The test-run log is not separate from production.** The branch was created from production, so `logs/runs.jsonl` already held production's 2 Dec runs.
   - `notify-check` therefore returned exit 7 because of an earlier production run, so step 8's send path could not be exercised.
   - `runlog status` reported `verdict: FAILED, problem: true` from those inherited records.
   - The override said the test branch's log is separate from production, but in practice it is a copy, not an empty log.
2. **`runlog stages` is per-date, not per-run.** After this run it reported `pushed: YES (99c532d …)`, which is production's pre-test commit, not f966ebb. It also reported `notification_requested: YES` from the earlier manual run, although this run requested nothing. Run-specific evidence is in `run_report.json` (delivery "not attempted"). The stages output would mislead a creator-facing reply.
3. **Delivery value not listed in the prompt.** Step 8 lists only `--delivery requested|failed`. The CLI also accepts `"not attempted"`, which the RUNBOOK documents and which the exit-7 path needs. The prompt should say what to record when exit 7 means no send.
4. **"Copy the previous day's brief" (step 3) is ambiguous on a same-day re-run.** Today's brief already existed, so it was copied with the window changed.
5. **Step 3 gives no instruction for the earlier package.** Replacing a package that already exists for the date (re-run, `creatoros switch`, or archive) is not covered. The test removed the old `research/`, `content/`, `scripts/` and the two stale `AUDIT_*.md` files on the test branch; git history keeps them.
6. **A validator pass is not a fact check.** Exit 0 was reached before the step-5 fact-check, which then found 2 factual errors in doc_1 and an overclaim in the recommended reel's hook. Running the fact-check after validation is necessary, and the prompt's order (validate, then fact-check, then re-validate) worked. A wrong Tier-2 figure (Electrek's Model e loss) also passed the evidence-level rules until a primary was opened.
7. **The evidence-level rules force extra sourcing for documentaries.** History and finance lines need a primary source opened, so one extra subagent run (about 5 minutes) was needed. The prompt's "keep the session thin" budget does not account for this second pass.
8. **Approximate timestamps.** NVIDIA's release (reel_5) and Amazon's page show a date but no time. reel_5 uses an approximate 17:00Z, and doc_2 uses TNW's verified in-window time. Ford's in-window margin is 37 minutes (Business Wire 10:45Z), and its 8-K gives 30 Nov as the earliest event date. All of this is recorded in the limitations.
9. **The validator regenerates package files but leaves stale ones.** It does not remove files from an earlier package with the same date, such as the old `AUDIT_*.md`, so they had to be removed by hand.
