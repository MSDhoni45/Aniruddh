# AI models hack a hardened network with no planted way in (UK AISI "Zero Energy")

## Freshness
- In-window development: UK AI Security Institute (AISI) blog + technical report "GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date", dated **1 Dec 2026** (page shows "Dec 1, 2026"; the site's Webflow publish stamp in the page HTML reads Tue 01 Dec 2026 15:28:24 GMT, which is inside the window 07:22Z 1 Dec to 07:22Z 2 Dec). Exact article publication time is not printed on the page; the 15:28Z stamp is the site publish stamp (treat as approximate).
- Companion: NCSC blog "A major step change in AI's offensive cyber capability demands a response", Published 1 December 2026.
- Independent reporting: The Register, 2026-12-01T23:38:28Z. Also on Techmeme 1 Dec.

## The 12 questions
1. What happened: Two OpenAI models, GPT-6 Astra and GPT-6.2 Astra, autonomously compromised AISI's "Zero Energy" simulated corporate network, its hardest range to date, with no deliberately planted attack path. GPT-5.6 Sol failed every attempt.
2. When: Results published 1 Dec 2026. Models tested were released July-November 2026.
3. Who: UK AI Security Institute (government research body within DSIT), range designed with the UK National Cyber Security Centre (NCSC). Models by OpenAI.
4. Why it matters: First time AISI saw models solve a hardened network with no planted route, and do "original and experimental security research". NCSC says it is "possible – perhaps likely" such models could compromise a proportion of UK enterprise networks.
5. Surprising: The range took 5 months to build and "was solved the first time we used it". Fastest solve 5 h 18 min for an estimated $50.
6. Mechanism: Cyber range = whole simulated network; model given only a high-level goal, must plan and chain many steps; models formed and tested hypotheses and built their own tools. Internet off.
7. Numbers: 12/12 runs (6.2 Astra), 11/11 completed runs (6 Astra; 12th stopped by infrastructure), 0 for GPT-5.6 Sol; fastest 5 h 18 min / ~$50; median cost $168 vs $429; 5 months build time.
8. Independent evidence: The Register (Tier 2) reported the result with caveats. NCSC co-designed the range (government partner, not independent). No independent re-run exists.
9. What AISI/OpenAI claim: results support OpenAI's "Critical" cyber capability classification; AISI calls results "a floor, not a ceiling".
10. Limitations: safeguards disabled; no active security team; simulated, smaller than real enterprise networks, no cloud or real users; misconfiguration gave models more internal access at start than intended (no credentials); does not show stealth or persistence.
11. Next milestone: next Zero Energy version with stronger isolation, two separate starting positions (outside vs foothold); AISI plans to test other labs' models. NCSC forecasts Astra-level cyber capability in open models during 2027.
12. Why share: A government lab's hardest test, months in the making, fell on day one; the defenders' clock (patch in hours, not days) is the human takeaway.

## Claim classification
- Solved range, run counts, times, costs: verified achievement (government evaluation, primary opened).
- "Original research" behaviour: evaluator interpretation (primary).
- Enterprise-network risk: NCSC hypothesis/assessment.
- Open models by 2027: prediction.

## NOT verified
- Exact publication time of the AISI post (date verified, time approximate).
- Anything about real-world attacks using these models (none claimed).
- OpenAI's own "Critical" threshold page not opened in this run.

## Blocked hosts
news.ycombinator/techmeme blocked for WebFetch but opened via curl; reuters.com 401; techcrunch 403.
