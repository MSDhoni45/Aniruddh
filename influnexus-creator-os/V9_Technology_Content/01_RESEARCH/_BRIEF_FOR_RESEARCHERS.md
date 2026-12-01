# Research brief (shared by every research agent)

Write ONLY your two assigned files in this directory; do not commit, push or edit anything else.

## Output 1: `<name>.md` (human-readable research dossier)
1. Premise check: is the assigned premise accurate? If not, state the corrected, evidence-based angle.
2. X/Twitter discovery: try x.com (search or known accounts). Record exactly what you opened and saw (post URL, author,
   visible metrics) or say "not accessible / not checked". Never invent posts, engagement or trending status.
3. Answers to the 13 research questions, each with source ids:
   1 What actually happened? 2 When? 3 Who? 4 Why does it matter? 5 What makes it surprising? 6 Technical mechanism?
   7 Which meaningful numbers can be verified (with the exact quote)? 8 Independent evidence? 9 Which claims originate from the
   company/researchers? 10 Limitations remaining? 11 Next measurable milestone? 12 Why would someone share it?
   13 Why would someone follow a technology investigator after watching it?
4. Claim classification: verified achievement / company-reported achievement / laboratory demonstration / prototype /
   commercial deployment / research hypothesis / engineering target / future proposal / speculation.
5. Things NOT verified (and why), contradictions between sources, blocked hosts (with HTTP status).

## Output 2: `<name>.evidence.json` — a JSON list, one object per significant claim:
{"id": "e1", "claim": "...", "source": "outlet/organisation + title", "date": "YYYY-MM-DD", "url": "https://...",
 "tier": 1|2|3 (1 primary: papers, official docs, filings, researcher statements; 2 independent: Reuters, AP, Nature,
 Science, IEEE Spectrum, MIT Tech Review, FT, established outlets/experts; 3 discovery: X, Reddit, newsletters, blogs),
 "category": one of the classification labels above, "exact_quote": "copied verbatim from the page you opened",
 "access": "opened" | "search-index" | "blocked", "independent_verification": "which independent source confirms it, or 'none'",
 "limitations": "...", "confidence": "HIGH|MEDIUM|LOW"}

## Rules
- Only "opened" counts as verification. A search snippet is a lead, never evidence. A company announcement is never
  independent verification. GitHub never counts as independent.
- Prefer primary sources (papers, arXiv, official blogs/docs, filings, government data) and Tier 2 independent reporting.
- Record numbers exactly as written, with units and the date they refer to. Never round silently; never invent.
- Network: most hosts open (use WebFetch, or curl -sL with a browser User-Agent). If a host is blocked, try the
  organisation's own page, arXiv, an archive copy (web.archive.org) or another Tier-2 outlet. Record failures honestly.
- Today is 1 Dec 2026. Include the latest dated developments.
- Finish with a reply under 350 words: premise verdict, the 6-10 strongest verified facts (numbers + URL), the best
  story angle, key limitations.
