# CORRECTIONS REQUIRED — do not record (independent audit, 2 Dec 2026)

The seven 1 Dec backlog scripts (commit fba910f) passed the software checks, but an independent factual audit found errors
in all seven. Software checks are not fact checks. Until each script is corrected and re-audited, the validator reports every
script in this package BLOCKED. Full findings: `daily/2026-12-02/v9_1/AUDIT_fba910f.md`.

Main corrections needed:
- Musk documentary: "reuse made orbit roughly twenty times cheaper" is wrong (NASA credits commercial launch, and says reuse
  had not yet cut cost); the Flight 15 booster fell into the Gulf of Mexico and exploded (AP).
- DeepSeek reel and India-China documentary: India's GPUs are made available through private providers, not "government
  GPUs"; the expansion is to 58,000+. "Funded" should be "accounted for"; "the largest" outflow and "China built every link"
  are unsupported or contradict the script's own caveat.
- Gemini reel: "any solid shape" must be "any convex shape".
- Claude reel: "theoretical crack"; attribute the claim about plainer lattices.
- Koppar reel: attribute to "Koppar says". Samsung reel: "2030 plan looks realistic" is unsupported.
- Both documentaries: repetitive signposting.

Remove this file only after the corrected scripts pass a new independent audit.

---

## Hold lifted, 2 Dec 2026

How the hold was cleared:
1. All of the original audit's findings were corrected; see each content file's `revision_log`.
2. A fresh independent re-audit (`daily/2026-12-02/v9_1/REAUDIT_fba910f.md`, about 70 source pages opened) cleared reels 1-4.
3. The re-audit asked for four last edits. Each was checked against its primary source and applied:
   - Koppar: "fixed most of them" (Koppar blog, "two items only partly").
   - Musk: "beat the Shuttle twentyfold and the old average sevenfold" (NASA NTRS 20200001093).
   - Musk: NASA "hasn't picked" a lander (NASA Artemis page, both "targeting" 2028).
   - India-China: "February 2026".

The validator passes all seven scripts. The re-audit's optional notes remain open and are listed in its report.

The old library exports in `library/approved/v9batch-*` are the pre-correction versions and keep their HOLD notes.
Record from this package: `V9_Technology_Content/CLEAN_TELEPROMPTER_SCRIPTS.md`.
