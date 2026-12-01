# Reel 3 research dossier: India vs China, read through DeepSeek's engineering

Researched 1 Dec 2026 (IST). Evidence ids (e1-e26) are in `reel_03_deepseek.evidence.json`.
I re-opened every source myself. The earlier session's claim tables (`library/inbox/india-china-race-deepseek.json`) were
used only as leads. Where I found differences, they are listed in section 5.

## 1. Premise check

**Mostly accurate, with three corrections.**

- **Cost.** "DeepSeek built a frontier model for $5.6M" is wrong as usually stated. The V3 report itself says $5.576M is a
  *notional rental cost* of the final training run only, at an assumed $2 per H800 GPU hour. It excludes prior research
  and ablations (e4). An analyst estimate (SemiAnalysis, labelled as an estimate) puts DeepSeek's hardware spend at
  "well higher than $500M" and server CapEx at ~$1.6B (e9).
- **Team.** "Young, domestic-educated team" is sourced, but only as the **founder's own description**. In a July 2024
  interview (ChinaTalk translation, e11), Liang says the team is mostly fresh graduates and PhD candidates, and that the
  V2 team had "no one returning from overseas". Korea Times reporting adds "almost exclusively Chinese nationals" from
  Tsinghua/Peking (e11). There is no published roster, so attribute it to him.
- **GPU comparison.** Comparing "India's public GPUs vs DeepSeek" is fragile. India's 38,000+ is a pool of onboarded,
  privately owned GPUs (e21). DeepSeek's V3 run used 2,048 H800s (e6), but its estimated total fleet is ~50,000 Hopper
  GPUs (e9, estimate). The line "India has more GPUs than DeepSeek" is true only against the single training run, so
  it is misleading. Avoid it.

**Corrected angle (evidence-based, non-nationalist).** DeepSeek's real lesson is not "cheap AI". It is efficient
engineering (MoE routing, MLA, FP8, multi-token prediction) built on years of funded research and compute that the
headline number leaves out. India now has subsidised compute (₹65/hr) and 20 funded model projects. But compute uptake
is weak (e22). Research intensity is about 3x lower: 0.84% of GDP vs China's 2.65% for overlapping 2023 periods (e24-e26).
The lever is sustained research funding and research teams, not GPUs alone.

## 2. X/Twitter discovery

- **Opened:** https://x.com/deepseek_ai, logged-out HTML, HTTP 200 on 1 Dec 2026.
- **Visible recent posts:**
  - 13 Nov 2026: "🚀 The full DeepSeek App experience, now via API"
  - 20 Oct 2026: "Introducing DeepInfer, our in-house inference framework, now fully open source!"
  - 17 Oct 2026: "DeepSeek-V4.1-Flash-1017 is here!"
  - 10 Sep 2026: V4.1-Flash launch
- **Metrics:** favourite and retweet counts exist in the page data, but I could not reliably match them to individual
  posts. **Metrics UNKNOWN.**
- **Search:** https://x.com/search?q=DeepSeek%20India returned HTTP 307 (redirect to login). **Not checked.**
- **No trending status observed.** No India-China discourse on X verified.

## 3. The 13 research questions

1. **What happened?**
   - DeepSeek (Hangzhou) released V3, a 671B-parameter MoE model that activates 37B parameters per token
     (Dec 2024, e1). Then R1, a reasoning model (20 Jan 2025, e13).
   - It published a peer-reviewed R1 paper in Nature (17 Sep 2025, e8).
   - It shipped V3.1, V3.2 (1 Dec 2025, e14), V4 preview (24 Apr 2026, e15) and V4.1-Flash (10 Sep 2026, e18).
   - India's side: the IndiaAI Mission was approved in March 2024 (₹10,371.92 crore, e20). By Feb 2026, 38,000+ GPUs
     were available at ₹65/hr (e21), and 20 indigenous model proposals were selected, including Sarvam (e23).
2. **When?**
   - DeepSeek launched in 2023: May 2023 per Korea Times, 17 July 2023 per Wikipedia (search-index only) (e10).
   - V3 report: 27 Dec 2024. R1: 20 Jan 2025. Nature paper: 17 Sep 2025. V4 preview: 24 Apr 2026 (HF repo created
     22 Apr). V4.1-Flash: 10 Sep 2026. V4.1-Flash-1017: 17 Oct 2026.
   - Latest DeepSeek X post seen: 13 Nov 2026 (e19).
3. **Who?**
   - Liang Wenfeng: born 1985, Zhejiang University information engineering (graduated 2010), founded High-Flyer
     Quant in 2015 (e10). High-Flyer funds DeepSeek; ChinaTalk calls it a top-4 Chinese quant fund (e11).
   - India: MeitY's IndiaAI Mission, Sarvam AI (selected 26 Apr 2025), and 15 empanelled compute providers (e23).
4. **Why does it matter?**
   - It showed that architecture and systems engineering can cut the cost of each training run sharply under chip
     export controls (e7).
   - For India, it is a test of whether subsidised compute alone produces frontier work, or whether sustained research
     funding is the binding constraint (e22, e26).
5. **What is surprising?**
   - The famous $5.6M figure carries its own disclaimer in the paper (e4).
   - R1's reinforcement-learning stage cost the equivalent of $294K in rented GPU time (147K H800 GPU hours). R1-Zero ran
     about 198 hours on 512 H800s (e8).
   - India's GPU pool has an **uptake** problem. Model builders received ₹1,058 crore of ₹1,275 crore in committed
     compute subsidy, while all individual researchers together received ₹10.14 crore (0.8%) (e22).
6. **Technical mechanism?**
   - **MoE.** Each layer has 1 shared expert plus 256 routed experts, and 8 routed experts fire per token (e2). Only
     about 5.5% of parameters (37B of 671B) work on each token.
   - **MLA** compresses the attention key-value cache.
   - **Auxiliary-loss-free load balancing.**
   - **Multi-token prediction:** each token also predicts one extra token (e2).
   - **FP8 mixed-precision training** (e3). Throughput: 180K GPU hours per trillion tokens (e6).
   - **V4** adds hybrid compressed sparse attention and the Muon optimizer, trained on more than 32T tokens (e15).
7. **Verifiable numbers (exact quotes are in the JSON):**
   - **V3:** 671B total / 37B active; 14.8T tokens; 2.788M H800 GPU hours; $5.576M at $2 per GPU hour; 2,048 H800s;
     pre-training under 2 months.
   - **R1:** $294K (147K GPU hours).
   - **V4-Pro:** 1.6T / 49B active; 1M-token context.
   - **IndiaAI:** ₹10,371.92 crore outlay; 38,000+ GPUs at ₹65 per hour; 20 models; 93.18 lakh GPU hours allocated.
   - **R&D intensity:** China 2.65% (CY2023), 2.80% (CY2025); India 0.84% (FY2023-24).
8. **Independent evidence:**
   - Nature news (R1 cost; H800 export control): Tier 2, opened.
   - TechCrunch (V3 size and cost claim): opened.
   - AP via Korea Times, Fortune and Al Jazeera (V4): opened.
   - SemiAnalysis (estimates): opened.
   - ThePrint and Communications Today (IndiaAI uptake): opened.
   - Tribune/ANI and Policy Edge (India GERD): opened.
   - Nothing audits DeepSeek's costs independently.
9. **Claims that come from the company or researchers:** all architecture and cost numbers; "first" FP8 validation at
   scale; V4 "trails frontier by 3-6 months"; V4.1-Flash beating V4-Pro; the team composition (Liang); Huawei Ascend
   use for V4 training (Fortune attributes it to DeepSeek; AP says "supported in part").
10. **Remaining limitations:**
    - Total R&D spend is undisclosed.
    - The GPU fleet size is estimate-only.
    - Training data is unpublished (Nature).
    - How much of V4's training ran on Huawei chips is not quantified.
    - India's 0.84% likely reflects a revised survey series (section 5).
    - Whether India's extra 20,000 GPUs arrived by Dec 2026 is NOT VERIFIED.
11. **Next measurable milestones:**
    - V4.1-Pro launch: DeepSeek says V4-Pro API requests route to V4.1-Flash "until V4.1-Pro launches" (e18).
    - IndiaAI's 20 funded models shipping public weights and benchmarks.
    - DST's projected 0.90% GERD for 2025-26 (an estimate) becoming actual data.
    - Uptake and utilisation data for the GPU portal.
12. **Why would someone share it?** It corrects a viral myth ($5.6M) using the paper's own footnote, and it reframes an
    India-China comparison that is usually nationalist into something useful: what actually builds an AI lab.
13. **Why follow a technology investigator after watching?** The reel shows the method: read the primary report,
    separate notional cost from real cost, and check the government dashboards. It also promises a follow-up on
    milestones (V4.1-Pro; IndiaAI model releases).

## 4. Claim classification

| Claim | Class |
|---|---|
| V3 architecture and 671B/37B; training GPU hours and $5.576M | company-reported achievement (from the paper; open weights) |
| R1 $294K training cost (Nature supplementary) | company-reported achievement, in a peer-reviewed venue |
| H800 export restriction (2023) | verified achievement (independent fact) |
| SemiAnalysis $500M+ hardware, $1.6B CapEx, 50,000 Hopper GPUs | speculation (analyst estimate) |
| Team "young, all local" (V2 team) | company-reported (founder statement, translated) |
| V4 / V4.1 specs and benchmark positioning | company-reported achievement |
| V4 Huawei Ascend support | company-reported; "trained on Ascend" is unquantified |
| IndiaAI 38,000+ GPUs at ₹65/hr | commercial deployment (government-reported) |
| 20 sovereign model proposals | future proposal (under development) |
| China 2.65% / 2.80%, India 0.84% GERD | verified achievement (official statistics) |
| India's projected 0.90% for 2025-26 | engineering target / estimate |

## 5. Not verified, contradictions and blocked hosts

**Contradictions**

- **India's GERD.** Policy Edge compares 0.84% (2023-24) with 0.64% (2020-21). The Tribune says 0.84% rose from 0.82%
  in 2022-23. The World Bank/UIS series shows India at 0.646% for 2020. Together these point to a **revised national
  survey series** (the DST census of 8,000+ institutions). Do not say "India's R&D rose from 0.64% to 0.84%" as if it
  were pure growth. The commonly quoted ~0.64-0.65% is 2020 data. The primary DST PDF returned **HTTP 404**, so 0.84%
  rests on two independent secondary reports.
- **DeepSeek founding date:** May 2023 (Korea Times) vs 17 July 2023 (Wikipedia, search-index only). Say "2023".
- **V3 parameter count:** 671B in the report vs 685B on Hugging Face (includes the multi-token-prediction module).
- **Training hardware for V4:** Fortune says DeepSeek "said it used" Ascend to train V4; AP says only "supported in
  part". Treat "trained on Huawei chips" as unquantified.
- **IndiaAI GPU total by late 2026:** officially "38,000+" (Feb and Mar 2026). A 45,081 figure dated 2 Sep 2026 appears
  only in search-index results. NOT VERIFIED.

**Corrections to the earlier session's tables**

- Its India GERD source "dst.gov.in ... 2025-26.pdf" is now HTTP 404. Its other claims (V3 cost and architecture, R1
  $294K, V4 1.6T/49B, PIB 38,000 GPUs at ₹65, China 2.65%) were re-confirmed verbatim.
- The R1 $294K covers R1-Zero, SFT data creation and R1 together, not only the "RL training". The R1 training itself
  was $82K (41K GPU hours).
- China's **2025** figure (2.80%, published 16 Oct 2026) is newer than the 2.65% the earlier session used.

**Blocked or failed hosts**

- semianalysis.com: HTTP 429 via curl; DNS not allowed for WebFetch. Used newsletter.semianalysis.com instead (opened).
- web.archive.org fetch: denied by the session's permission classifier.
- stats.gov.cn, digitalindia.gov.in, negd.gov.in, enghunan.gov.cn, finance.sina.cn: connection failed (HTTP 000).
- dst.gov.in report pages and PDFs: HTTP 404.
- streetinsider.com, investing.com, qz.com, yourstory.com, scmp.com: HTTP 403.
- x.com search: HTTP 307 to login.

**Not verified**

- SemiAnalysis's methodology.
- Any audited DeepSeek total spend.
- Bloomberg's original V4 and Tata reports (seen only through TrendForce and Outlook).
- The Reuters August 2026 "official V4 Pro" release (investing.com 403; search-index only).

## Reply summary (under 350 words)

**Premise:** mostly right, but the "$5.6M AI" framing is wrong by DeepSeek's own words, and the "India has more GPUs"
line is misleading.

**Strongest verified facts**

1. V3 has 671B total / 37B active parameters per token: 1 shared + 256 routed experts, 8 active; MLA; multi-token
   prediction; FP8; 14.8T tokens (arxiv.org/abs/2412.19437).
2. 2.788M H800 GPU hours, $5.576M at $2/hour, "include only the official training ... excluding ... prior research and
   ablation experiments" (same).
3. Trained on 2,048 H800s in under two months (same).
4. R1 (Nature, 17 Sep 2025): $294K over 147K GPU hours, with R1-Zero on 512 H800s for about 198 hours (Springer
   supplementary PDF).
5. SemiAnalysis *estimate*: hardware "well higher than $500M"; about $1.6B server CapEx
   (newsletter.semianalysis.com/p/deepseek-debates).
6. V4-Pro: 1.6T / 49B active, 1M-token context, preview 24 Apr 2026; V4.1-Flash 10 Sep 2026 (huggingface.co/deepseek-ai).
7. IndiaAI: ₹10,371.92 crore (PIB, 7 Mar 2024); 38,000+ GPUs at ₹65/hr (PIB, 17 Feb 2026); 20 model proposals
   including Sarvam.
8. Researchers received only ₹10.14 crore (0.8%) of compute subsidy; an official cites low uptake (ThePrint, 20 Oct 2026).
9. R&D intensity: China 2.65% (2023) and 2.80% (2025, NBS); India 0.84% (FY2023-24, DST via Tribune and Policy Edge).

**Best angle:** "$5.6M had a footnote." DeepSeek's efficiency was bought with years of research spending. India now has
the GPUs. Its gap is the research money and teams that use them.

**Limitations:** costs are self-reported or estimated; India's 0.84% is on a revised series; the primary DST PDF is
unavailable; team composition rests on the founder's words.
