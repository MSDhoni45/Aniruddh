# YouTube 2 research dossier: India vs China, the real engineering and technology race

Researched 1 Dec 2026 (IST). Evidence ids (y1-y37) are in `youtube_02_india_china.evidence.json`. Items y1-y14 are shared
with the Reel 3 dossier (DeepSeek, IndiaAI, R&D intensity). I re-opened every source; the earlier session's claim table
(`library/inbox/india-china-tech-leadership-youtube.json`) was used only as a lead list.

## 1. Premise check

**Accurate, with a sharper framing.** "Talent alone doesn't produce leadership" is supported, and India's own data show
it without any need for nationalist framing.

**India has the people:**
- 50,460 AI authors and inventors in 2025, second only to the US (Stanford AI Index 2026, as reported by ThePrint, y37).
- 207,390 S&E articles in 2022, third in the world (y20).
- 105,163 patent applications in 2025, up 37.5% (y21).

**But the surrounding system is thin:**
- R&D intensity is 0.84% of GDP vs China's 2.65% for overlapping 2023 periods (y8-y10).
- Researcher density is 354 per million (2023-24) vs about 2,107 in China (2023) (y15, y16).
- India had the largest net outflow of AI talent of any country tracked (y37). 156 of the 217 unicorns co-founded by
  Indians are based outside India (y36).
- Patent grants fell to 19,872 in 2025 while the backlog grew to 362,430 (y22).
- The battery PLI has 1 GWh installed against a 50 GWh target (y31).
- The first commercial fab slipped to mid-2028 (y25).
- Researchers got 0.8% of the AI-compute subsidy (y13).

China's lead shows up where money, factories and time compound: 59% of the world's new industrial robots (y32), 28% of
global manufacturing value added (y33), CATL+BYD at 55.6% of EV batteries (y30), and SMIC 7nm without EUV (y29).

**Avoid:**
- Engineering-graduate counts. The usual "India 1.5M vs China 4.7M" figures mix definitions and years, and I found no
  primary source I could open. **Omitted.**
- Absolute GERD converted into dollars. That needs a PPP or exchange-rate choice; keep native currencies, or use % of GDP.

## 2. X/Twitter discovery

- Opened https://x.com/deepseek_ai (logged out). Its latest post is dated 13 Nov 2026. Engagement metrics could not be
  matched to posts: **UNKNOWN**.
- x.com search returned HTTP 307 to login. **No India-China discourse on X was checked or verified.**

## 3. The 13 research questions

1. **What actually happened?** Over 2023-26 both countries scaled national technology programmes. China's results show
   in deployment (robots, batteries, 7nm chips, DeepSeek). India's show in approvals, the first packaging plants, filings
   and subsidised compute (y11-y14, y23-y28, y31).
2. **When?** Every number below is dated. Several compare calendar years (China) with fiscal years (India); this is
   flagged where it applies.
3. **Who?**
   - Statistics: NBS/MOST/MOF (China), DST/NSTMIS (India).
   - Programmes: MeitY and the IndiaAI Mission; the India Semiconductor Mission; the Ministry of Heavy Industries
     (ACC battery PLI); ANRF.
   - Companies: Tata Electronics-PSMC, Micron, CATL, BYD, SMIC/Huawei, DeepSeek, Sarvam.
4. **Why does it matter?** Leadership is the product of research money, researcher density, manufacturing scale and the
   ability to turn ideas into products. India is strong on talent and filings and weaker on conversion.
5. **What is surprising?**
   - India's patent grants fell 69% in 2025 (64,941 to 19,872) even as filings hit a record (y22).
   - DeepSeek's founder said the V2 team had no overseas returnees (y5).
   - India's GPU pool has low uptake (y13).
6. **Technical mechanism?**
   - DeepSeek: MoE (37B of 671B parameters active), MLA, FP8 and multi-token prediction (y2).
   - SMIC 7nm (N+2) without EUV, which implies multi-patterning (y29). TechInsights confirms the "no EUV" point; the
     multi-patterning detail is my inference.
   - Chip fabs vs ATMP: India's shipping units package and test chips; they do not make wafers (y26, y27).
7. **Verified numbers.** All are in the JSON with exact quotes; the table below summarises them.
8. **Independent evidence:**
   - Tier 2 outlets: Nature, TechCrunch, AP, Fortune, ThePrint, TrendForce/Bloomberg, Down To Earth/IEEFA, The Register,
     Policy Edge.
   - Official data: IFR, World Bank/UIS, NSF, WIPO.
9. **Claims from companies or governments:**
   - All DeepSeek costs and specs.
   - "First made-in-India chip" (a government framing).
   - Semiconductor and ACC capacity targets.
   - ANRF private-funding share (a projection).
   - V4 benchmark positioning.
10. **Limitations:**
    - India's 0.84% likely reflects a revised survey series.
    - WIPO 2026 primary page blocked; its figures come via Xinhua and Policy Edge.
    - Hurun unicorn counts differ from CB Insights.
    - Stanford talent-outflow claim seen only second-hand.
    - Manufacturing shares are at market exchange rates.
11. **Next measurable milestones:**
    - Tata Dholera commercial output (mid-2028 target).
    - ACC PLI installed GWh.
    - DST's 2025-26 GERD (projected 0.90%, an estimate).
    - IFR World Robotics 2027 (Sept 2027).
    - IndiaAI's 20 models releasing weights and benchmarks.
    - DeepSeek V4.1-Pro.
12. **Why share?** It is a data-driven, non-jingoistic answer to a question Indian viewers argue about constantly, with
    the uncomfortable numbers (patent backlog, battery PLI, talent outflow) shown alongside India's real gains.
13. **Why follow?** A recurring "race scoreboard" built from dated primary data, with updates as milestones land.

### Number table (each row is sourced in the JSON; all opened unless noted)

| Area | China | India | Year / note | Ids |
|---|---|---|---|---|
| GERD % GDP | 2.65% (CY2023); 2.80% (CY2025) | 0.84% (FY2023-24); 0.90% projected 2025-26 | NBS; DST via Tribune/Policy Edge | y8-y10 |
| GERD absolute | 3,928.82 bn yuan (2025) | ₹2,44,767.81 crore (2023-24) | native currencies | y8, y9 |
| GERD, harmonised series | 2.577% (2023) | 0.646% (2020) | World Bank/UIS | y17 |
| Researchers per million | 2,107 (2023, UIS) | 354 (2023-24, DST FTE); 259 (2020, UIS) | different sources | y15, y16 |
| Basic research share | 7.21% of GERD (2025) | n/a | NBS | y18 |
| S&E articles (2022) | 898,949 | 207,390 (3rd) | NSF/Scopus fractional count | y20 |
| Patent filings | 1.9M by Chinese innovators (2025) | 105,163 (+37.5%, 2025) | WIPI 2026 via Xinhua and Policy Edge | y21 |
| India patent grants | n/a | 19,872 (2025) vs 64,941 (2024); 362,430 potentially pending | WIPI 2026 via Policy Edge | y22 |
| Semiconductors | SMIC 7nm (N+2) in Kirin 9000s, no EUV (Sept 2023) | 12 ISM projects, ~₹1.64 lakh crore; 2 shipping (packaging, May 2026); Micron Sanand ATMP in production Feb 2026; Tata-PSMC fab mid-2028, starting at 90nm | | y24-y29 |
| "First made-in-India chip" | n/a | Vikram 3201 (ISRO SCL, 180nm, 100MHz) plus test chips, 2 Sep 2025 | government framing | y28 |
| EV batteries (2025) | CATL 39.2%, BYD 16.4% of 1,187 GWh | ACC PLI: 40 of 50 GWh awarded, **1 GWh installed** (27 Mar 2026), no incentive paid | SNE via CnEVPost; Rajya Sabha | y30, y31 |
| Industrial robots installed (2025) | 354,000 (59% of world) | ~10,500 (+15%, 6th; 27% CAGR 2020-25) | IFR WR 2026 | y32 |
| Manufacturing value added (2024) | $4.653T = 28.0% of world | $494B = 3.0% | World Bank, shares computed | y33 |
| Research funding bodies | NSFC etc. (not researched) | ANRF ₹50,000 crore 2023-28, ₹36,000 crore expected from non-government sources; RDI scheme ₹1 lakh crore corpus (loans) | PIB | y34, y35 |
| Lab and compute access | n/a | 38,000+ GPUs at ₹65/hr; researchers received 0.8% (₹10.14 crore) of compute subsidy | PIB; ThePrint | y12, y13 |
| Unicorns (Hurun 2026, as of 1 Jan 2026) | 381 | 61 (4th); 156 of 217 Indian-co-founded unicorns based abroad | IANS; Vision IAS (Tier 3) | y36 |
| AI talent | n/a | 50,460 AI authors and inventors (2nd); largest net outflow | Stanford AI Index 2026 via ThePrint | y37 |
| DeepSeek | V3 $5.576M notional final run; R1 $294K; analyst estimate of >$500M hardware | n/a | | y1-y7 |

## 4. Claim classification

| Claim | Class |
|---|---|
| Official statistics (NBS, DST, World Bank, NSF, WIPO, IFR) | verified achievement |
| DeepSeek specs and costs; V4 benchmarks; Huawei training | company-reported achievement |
| SemiAnalysis fleet and CapEx | speculation (estimate) |
| Micron Sanand production; ISM "commercial shipments" | commercial deployment |
| Vikram 3201 "first chip" | prototype (qualified chip, not volume production) |
| Tata fab mid-2028, 90nm start; DST 0.90% for 2025-26 | engineering target |
| ANRF ₹36,000 crore private share; RDI scheme; IndiaAI 20 models | future proposal |
| SMIC 7nm in Kirin 9000s | verified achievement (independent teardown) |

## 5. Not verified, contradictions and blocked hosts

**Not verified**

- **Engineering graduates:** omitted; no primary source opened.
- **Lab access beyond AI compute:** no national data found. ThePrint's subsidy split is the only proxy.
- **China's research funding agencies** (NSFC budget): not researched.

**Contradictions**

- India GERD 0.84% vs the older 0.64-0.65% (see Reel 3, section 5): a series revision is likely.
- The ANRF minister says 36,000 of 50,000 is "almost 80%"; arithmetically it is 72%.
- The government share is ₹14,000 crore (Tribune, search-index) vs ₹10,000 crore (ForumIAS, search-index).
- ACC installed capacity: 1 GWh (government, Mar 2026) vs 1.4 GWh (IEEFA, Oct 2025).
- Unicorns: Hurun puts China at 381; CB Insights (search-index) at 166. Always name the list.
- IFR says India is "sixth place worldwide, behind Germany" (wording as published).

**Blocked hosts**

- wipo.int 2026 highlights: HTTP 403 via curl; DNS not allowed for WebFetch.
- dst.gov.in: HTTP 404.
- stats.gov.cn, digitalindia.gov.in, negd.gov.in, sina: connection failed (HTTP 000).
- scmp.com, electrive.com, yourstory.com, investing.com, qz.com, thestatesman.com: HTTP 403.
- semianalysis.com: HTTP 429; the newsletter mirror opened.

## Reply summary (under 350 words)

**Premise:** supported. India's talent and filings are world-scale, but conversion (R&D money, researcher density,
fabs, batteries, grants, retaining founders) lags China's.

**Strongest verified facts**

1. GERD: China 2.65% (2023) and 2.80% (2025) of GDP (NBS, news.cn reprint); India 0.84% (FY2023-24; Tribune and Policy
   Edge, DST data).
2. Researchers per million: China 2,107 (2023, World Bank/UIS); India 354 (2023-24, DST via Policy Edge).
3. Industrial robots installed in 2025: China 354,000 (59% of the world); India about 10,500, up 15% (ifr.org, 24 Sep 2026).
4. Manufacturing value added, 2024: China 28.0% of the world, India 3.0% (World Bank API).
5. Patents: China 1.9M filings (2025); Indian applicants 105,163 (+37.5%). India's office granted only 19,872, with
   362,430 potentially pending (Policy Edge, 19 Nov 2026).
6. Batteries: CATL 39.2% and BYD 16.4% of 1,187 GWh (SNE, 2025); India's ACC PLI has 1 GWh installed of 50 GWh
   (Rajya Sabha, 27 Mar 2026).
7. Chips: 12 ISM projects, ~₹1.64 lakh crore, 2 shipping (PIB, 5 May 2026); Tata fab now mid-2028 at 90nm (TrendForce,
   citing Bloomberg); SMIC 7nm without EUV (TechInsights).
8. Talent drain: 156 of 217 Indian-co-founded unicorns are based abroad (Hurun 2026 via IANS).
9. DeepSeek: $5.576M covers the final run only, "excluding ... prior research" (arXiv 2412.19437).

**Best angle:** "India has the talent. Here is what the scoreboard says is missing": funding, researcher density, and
the pipeline from lab to factory, told sector by sector with dated numbers.

**Limitations:** India's GERD series was revised; WIPO and DST primary pages are inaccessible; mixed calendar and fiscal
years; unicorn and talent figures come via secondary reports; engineering-graduate data omitted.
