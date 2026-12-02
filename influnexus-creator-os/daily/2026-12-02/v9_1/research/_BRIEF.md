# Research brief — daily V9.1 run, 2 Dec 2026 (IST)

Research window (hard freshness gate): 2026-12-01T10:08Z → 2026-12-02T10:08Z (15:38 IST 1 Dec → 15:38 IST 2 Dec). Run 2026-12-02-scheduled-153816.
A daily reel must be anchored to a MATERIAL, VERIFIED development published inside this window (announcement, launch,
new paper, new data, new independent reporting of a new fact). Background facts may be older but must be labelled
background. A documentary needs a current editorial reason (an in-window development) but may use history.

Write ONLY into this directory (daily/2026-12-02/v9_1/research/). Do not commit. Do not edit other files.

## Per verified story, two files
- `<slug>.md`: freshness (exact in-window development + timestamp + where it was published), the 12 questions (what
  happened; when; who; why it matters; what is surprising; mechanism; verifiable numbers; independent evidence; what the
  company/researchers claim; limitations; next measurable milestone; why share), classification of each claim
  (verified achievement / company-reported / lab demo / prototype / deployment / hypothesis / target / proposal /
  speculation), what is NOT verified, blocked hosts.
- `<slug>.evidence.json`: list of {"id","claim","source","date" (YYYY-MM-DD),"url","tier" (1 primary: original
  paper/filing/official page/company or researcher's own post; 2 independent established outlet; 3 blog/forum/X
  discovery),"category","exact_quote" (VERBATIM from the page you opened),"access":"opened"|"search-index"|"blocked",
  "independent_verification","limitations","confidence"}.
Verification standard: every number and central claim needs a primary source OPENED directly, or at least two
independent Tier-2 outlets opened; recent (time-sensitive) claims need the primary opened. Search snippets never verify.
Copies of one wire story count once. Never invent quotes, numbers, dates, engagement or trending status; X engagement
is UNKNOWN unless you opened the post and saw the numbers.

## Plus one pool file per agent: `candidates_<agent>.json`
List of every credible candidate you found (aim 12-15 per agent; never pad): {"slug","headline","category",
"published_at" (ISO UTC),"in_window": true/false,"development_type" (breaking development | new research | new
announcement | newly published independent reporting | historical background | evergreen),"claim_status"
(CONFIRMED | INDEPENDENTLY REPORTED | COMPANY-CLAIMED | PRELIMINARY | SPECULATIVE),"primary_url","verified": true/false,
"story_potential" (one line: protagonist, challenge, mechanism, payoff),"observed_engagement" (numbers you saw, or
"UNKNOWN"),"why_not" (if rejected)}.
Do not over-concentrate on AI model launches. Prefer surprising achievements, human consequences, extraordinary
engineering, counterintuitive discoveries, clear mechanisms, visual stories and global relevance.
