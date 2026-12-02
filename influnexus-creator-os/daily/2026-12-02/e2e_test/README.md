# V9.1 isolated end-to-end test (2 Dec 2026)

- **What was tested:** a fresh cloud session ran the approved scheduled-run instructions verbatim, from `config/scheduled_task_prompt.md` at commit 99c532d.
- **Branch:** `claude/v9-1-e2e-test`, final commit 9590ec9. Production and `main` were untouched, and no notification was sent.
- **Result:** PASS with findings. The full report is in `E2E_TEST_REPORT.md` (copied from the test branch).
- **Re-checked independently:** the main session re-ran `validate_scripts.py --package daily/2026-12-02/v9_1` on the test branch's package, with exit 0 and 7/7 approved.
- **Findings fixed afterwards on production:**
  - `runlog stages --run-id` now reports per run.
  - Step 8 now records "not attempted" when `notify-check` exits 7.
  - A re-run now archives the existing package first.
  - The validator now requires a `timestamp_source` for every freshness timestamp. The test's reel 5 had used an approximate time.
- **What this does NOT test:** the scheduler itself. The stored task "Influnexus daily brief" is still disabled with its 18 Nov instructions, and it could not be updated from this session.
