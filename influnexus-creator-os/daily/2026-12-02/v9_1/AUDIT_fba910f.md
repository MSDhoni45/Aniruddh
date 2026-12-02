# Independent fact and editorial audit: V9 batch, commit fba910f

Auditor: independent re-check (Claude subagent), 2 Dec 2026 IST. Scope: the seven clean scripts in
`V9_Technology_Content/CLEAN_TELEPROMPTER_SCRIPTS.md` at fba910f. No PASS recorded in the repository was relied on.

Method: I opened every source quoted below again myself on 2 Dec 2026 with `curl -sL` and a browser User-Agent. WebFetch
could not resolve hosts in this session, so curl went through the session proxy. PDFs were read with `pdftotext`. Each
verdict rests on text I saw on the page, quoted below. Where I could not read the text (paywall, JS-only page, x.com),
the claim is marked COULD NOT OPEN. X posts were not re-opened, so claims that rest only on them stay at the repo's level.
Freshness labels: **fresh** means within 24 h of 2 Dec 2026, **recent** means within 7 days, **backlog/background** means older.

Status legend: SUPPORTED / OVERSTATED / UNSUPPORTED / WRONG / COULD NOT OPEN.

---

## Summary table

| Script | Core date | Freshness (2 Dec 2026) | Factual problems | Verdict |
|---|---|---|---|---|
| reel_01_claude | 30 Nov 2026 | Recent (about 2 days) | Hook "crack" oversells a galactic, asymptotic attack; "plainer lattices are unaffected" is Anthropic's finding, not an independent result | APPROVE WITH CORRECTIONS (minor) |
| reel_02_gemini | 24 Nov 2026 (arXiv v1); Google X push 30 Nov | Backlog (8 days); amplification recent | "any solid shape" is wrong: the theorem covers **convex** bodies only | APPROVE WITH CORRECTIONS |
| reel_03_deepseek | Dec 2024 (V3); Sep 2025 (Nature R1) | Background (about 2 years) | "38,000 cheap **government** GPUs" is wrong (privately owned, subsidised) and stale (Feb 2026 figure; expansion to 58,000+ announced) | APPROVE WITH CORRECTIONS |
| reel_04_samsung | 1 Mar 2026 (strategy); news peg 26-29 Nov | Background; peg recent but unused | "its 2030 plan looks realistic" is an unsupported leap; the maths is correct | APPROVE WITH CORRECTIONS (minor) |
| reel_05_koppar | 6 Nov and 28 Nov 2026 | Recent (bring-up post 4 days old) | Self-reported only, not attributed in the script; "every automatic check" overstates "every check Koppar runs" | APPROVE WITH CORRECTIONS |
| youtube_01_elon_musk | Evergreen; newest fact 14 Nov 2026 | Background documentary | **WRONG: "Reuse made orbit roughly twenty times cheaper"**. The cited NASA paper says commercial launch cut cost 20x and that reuse "has not so far actually cut cost". Booster explosion softened to "diverted to a splashdown". | APPROVE WITH CORRECTIONS (blocking: the thesis line must change) |
| youtube_02_india_china | Mixed 2022-2026 data; newest 18 Nov 2026 (WIPO) | Background explainer | "38,000 government GPUs" wrong; "funded about 45%" should be "spent"; "China built every link" contradicts the script's own caveat | APPROVE WITH CORRECTIONS |

---

## REEL 1: Claude-discovered quantum attack on structured lattices

### 1. Claim check

| Script line | Status | Supporting text (opened 2 Dec) |
|---|---|---|
| "An AI found a crack in quantum-safe encryption." | OVERSTATED | CIRG (cirg.org/statements/1/, 30 Nov 2026): "the scale of the new attack is galactic"; "The significance of the new attack is asymptotic". NPR headline: "Anthropic finds a way to crack lattice-based encryption **in theory**". A "crack" with no qualifier oversells it, and the next line only partly repairs that. |
| "Experts say: keep using it." | SUPPORTED | CIRG: "We recommend continuing the transition to post-quantum cryptography." |
| "Anthropic says an internal Claude model discovered it, in four papers published November 30." | SUPPORTED (attributed) | Anthropic formal-math lattices README: "This folder holds four papers ... The results were discovered by an internal research Claude model." Quantum Computing Report, 30 Nov 2026: "Anthropic has published four theoretical research papers". WIRED update 30 Nov 6:23 pm ET: "Anthropic published its paper". Discovery by Claude is the company's account only. |
| "They target the lattice maths behind new quantum-resistant standards." | SUPPORTED | CIRG: "A family of structured lattices called module lattices forms the basis of several NIST PQC standards ... Anthropic's most prominent claim is a quantum, quasi-polynomial-time algorithm for attacking certain module-lattice problems". |
| "The attack exploits extra structure; plainer lattices are unaffected." | SUPPORTED, attribution needed | CIRG: "This asymptotic improvement comes from exploiting the kind of algebraic structure used in these standards." and "Anthropic said it found no improvement in classical ... attacks ... or in quantum attacks on the unstructured ones." "Unaffected" is Anthropic's own finding, which CIRG calls "meaningful evidence". It is not a proof. |
| "Then independent cryptographers priced it." | SUPPORTED with caveat | CIRG: "On November 16th, Anthropic shared with several of us ..."; "We used AI models to help optimize the current attack and estimate its cost." The group got early access from Anthropic and used AI to make the estimate. "Independent" is fair: members serve "in a personal capacity". |
| "Even two to the power of a thousand quantum operations falls short." | SUPPORTED; phrasing unclear | CIRG footnote 2: "even (say) 2^1000 quantum operations would be far below its cost for the smallest parameter sets (ML-KEM-512 and ML-DSA-44)". MIT TR (1 Dec) carries the same point. NPR says "2^1000 quantum bits"; prefer CIRG. |
| "If the attack improves, these standards could need upgrades." | SUPPORTED (conditional) | CIRG: "It is reasonable to expect that the attack will be improved in the near future. A key question is whether such improvements will actually reduce the cost of breaking the NIST standards". It also recommends "the highest security level" and "agile systems so that individual schemes can be replaced quickly". |
| "For now, older encryption like RSA is the bigger quantum risk." | SUPPORTED | CIRG: "delaying the transition would prolong reliance on existing systems that can be broken with far fewer quantum resources than this new attack requires." MIT TR quotes El Kaafarani: "the real and immediate quantum risk remains with the RSA and elliptic-curve cryptography". He leads a PQC company. |

### 2. Context and attribution
Company claims are attributed ("Anthropic says"). Nothing planned is presented as achieved. The only framing problem is the
unqualified "crack" in the hook. Also note that Anthropic is the auditor's maker. The CLAUDE.md evidence notes already
flag the conflict of interest; the claims here were checked against CIRG, MIT TR, NPR, WIRED and QCR, not Anthropic alone.

### 3. Freshness
Papers and CIRG statement published 30 Nov 2026. As of 2 Dec IST: **recent** (about 2 days). Not inside 24 h.

### 4. Spoken-language review
- "The attack exploits extra structure; plainer lattices are unaffected." Jargon ("lattices", "structure"), and a semicolon cannot be heard.
- "Even two to the power of a thousand quantum operations falls short." A listener will ask: short of what?
- "I'll keep checking what AI breakthroughs actually break." This works as a series line and is not a generic follow call.

### 5. Verdict: APPROVE WITH CORRECTIONS (minor)
- "An AI found a crack in quantum-safe encryption." becomes **"An AI found a theoretical crack in quantum-safe encryption."**
- "The attack exploits extra structure; plainer lattices are unaffected." becomes **"It exploits extra structure in those lattices. Anthropic found no speed-up against plainer ones."**
- "Even two to the power of a thousand quantum operations falls short." becomes **"Even two to the power of a thousand quantum operations wouldn't be enough to run it."**

---

## REEL 2: Gemini-found proof of Hadwiger's covering conjecture in 3D

### 1. Claim check

| Script line | Status | Supporting text |
|---|---|---|
| "Google's AI may have cracked a 1950s puzzle." | SUPPORTED (hedged) | arXiv 2611.32334 abstract: "This resolves Hadwiger's covering conjecture in three dimensions." Paper v3: "Hadwiger [Had57] ... conjectured that c(K) ≤ 2^d". Interesting Engineering: "first proposed in 1957". |
| "How many lights can illuminate every point of any solid shape?" | **WRONG / OVERSTATED** | Paper v3: "Let K ⊂ R3 be an arbitrary **convex body**". The conjecture is about convex bodies, compact with nonempty interior; non-convex shapes are excluded. The "lights" are directions of parallel light illuminating the **boundary** (paper Def. 2.5; IE: "how many directions of parallel light are needed to illuminate every point on a convex body's surface"). |
| "Mathematicians guessed eight; the best proof needed fourteen." | SUPPORTED | Paper v3: "Prymak [Pry23] improved it to c(K) ≤ 14. On the other hand, the conjectured bound c(K) ≤ 8". arXiv 2112.10698: "every 3-dimensional convex body can be covered by 14 smaller homothetic copies". |
| "Google researchers say their Gemini system found a proof of eight." | SUPPORTED (attributed) | Paper AI Disclosure: "An experimental harness at Google on top of Gemini 4 Carbon discovered the proof with minimal human steering from Dror Aiger and Goran Žužić". Note: Aiger and Žužić are Google Research; the third author, Sariel Har-Peled, is at the University of Illinois. |
| "Two opposite lights cover everything except a thin outline." | SUPPORTED | Paper: "{+ξ, −ξ} illuminates ∂K \ sh(K, ξ)" (everything except the shadow boundary). |
| "That outline splits into six pieces: six more lights." | SUPPORTED | Paper: "sh(K, ξ) splits into six contiguous arcs α1, ..., α6 ... each illuminated"; "The 2 + 6 = 8 illumination scheme". |
| "The authors say the Lean proof checker verified every step." | SUPPORTED (attributed) | Paper: "an agentic harness on Gemini 4 Carbon produced the formal verification in Lean 4". arXiv comments: "Lean 4 formalization in ancillary files". The "no unproved steps" wording is from v2 (repo e5); I opened v1 and v3 only. Lean checks the formal statement; whether that statement matches the theorem is a human judgement. |
| "If geometers confirm this preprint, the puzzle closes." / "probably eight, pending review" | SUPPORTED | arXiv: preprint, v3 dated 27 Nov 2026; no journal reference. |

### 2. Context and attribution
The script is well hedged ("may have", "the authors say", "pending review"). The one problem is the unqualified "any solid
shape". It is false for non-convex solids, and an expert audience will notice at once. Also, "Google's AI ... cracked" is
softer than the paper's own admission: "real effort and time were spent on clarifying and improving the writeup generated
by the AI", and three humans "verified the mathematics".

### 3. Freshness
arXiv v1 24 Nov 2026; v3 27 Nov. Google's X post (status ID near Anthropic's of 30 Nov) gave it a push on about 30 Nov.
As of 2 Dec: **backlog** (8 days since the preprint); the amplification is recent.

### 4. Spoken-language review
- "How many lights can illuminate every point of any solid shape?" A forced question, and inaccurate (see above).
- "The authors say the Lean proof checker verified every step." "Lean" is unexplained jargon; say "a computer proof checker called Lean".
- The payoff "Before I trust any AI breakthrough, I ask: who checked it?" is strong and on-series.

### 5. Verdict: APPROVE WITH CORRECTIONS
- "How many lights can illuminate every point of any solid shape?" becomes **"How many lights does it take to light up the whole surface of any convex solid, any shape with no dents?"**
- "The authors say the Lean proof checker verified every step." becomes **"The authors say a computer proof checker called Lean verified every step."**

---

## REEL 3: DeepSeek's $5.6M footnote and India's research gap

### 1. Claim check

| Script line | Status | Supporting text |
|---|---|---|
| "DeepSeek's $5.6 million AI had a footnote. It covered only the final training run." | SUPPORTED | DeepSeek-V3 report (arXiv 2412.19437 PDF): "our total training costs amount to only $5.576M. Note that the aforementioned costs include only the official training of DeepSeek-V3, excluding the costs associated with prior research and ablation experiments". It is a notional rental cost at $2 per GPU-hour, not money actually spent. The script could say so. |
| "Liang Wenfeng's young team trained it on export-restricted chips." | SUPPORTED with caveats; Nature news COULD NOT OPEN (paywall) | V3 report: "our cluster with 2048 H800 GPUs". ChinaTalk interview: "We are mostly fresh graduates from top universities ...", but this was said about the **V2** team. That H800s became restricted in Oct 2023 is my background knowledge; the Nature news body was paywalled when I opened it. "Export-restricted" can be heard as "smuggled". |
| "Of 671 billion parameters, only 37 billion switch on per token." | SUPPORTED | Report: "671B total parameters with 37B activated for each token". |
| "Its R1 model later passed peer review in Nature." | SUPPORTED | Nature news 17 Sep 2025: "a peer-reviewed version of the R1 model, published today in Nature"; ref. "Guo, D. et al. Nature 645, 633–638 (2025)". |
| "India now offers 38,000 cheap government GPUs." | **WRONG ("government") and STALE ("now")** | PIB 17 Feb 2026: "the existing 38,000 plus high-end GPUs have been made available at ₹ 65 per hour". The same release announces "an additional 20,000 GPUs to be added in the coming weeks" and "expansion from 38,000 to more than 58,000 GPUs". The GPUs are supplied by empanelled private providers and subsidised. They are not government-owned. A Feb 2026 count is not a "now" figure in Dec 2026. |
| "Relative to GDP, China spends over triple India's share on research." | SUPPORTED | NBS (stats.gov.cn, 16 Oct 2026): 2025 intensity "2.80%". NBS Oct 2025: revised 2023 "2.58". PIB PRID 2298884: India "0.84 % of GDP in 2023-24". 2.58/0.84 = 3.07; 2.80/0.84 = 3.33. Policy Edge notes 0.90% projected for 2025-26, which still gives more than 3x. |
| "If India funds research teams, its own DeepSeek could follow." | UNSUPPORTED (editorial forecast) | None of the cited pages (NBS, Policy Edge, PIB) makes this causal claim. It is acceptable only as the creator's labelled opinion. |

### 2. Context and attribution
- "Young team" moves the founder's description of the V2 team onto V3.
- The $5.6M figure is a notional rental cost. The script handles the scope ("final training run") but not the notional nature.
- The reel joins two stories (DeepSeek's cost accounting and India's R&D intensity) on the implied premise that R&D-to-GDP
  explains DeepSeek. That is the creator's thesis, not a sourced finding.

### 3. Freshness
DeepSeek-V3: 26-27 Dec 2024. R1 in Nature: 17 Sep 2025. **Background**, about two years old. The script ignores
DeepSeek's 2026 releases (V4 preview Apr 2026, V4.1 Sep 2026 per the repo's evidence), so "DeepSeek's $5.6 million AI"
must be framed as history, not news.

### 4. Spoken-language review
- "Of 671 billion parameters, only 37 billion switch on per token." Two jargon words ("parameters", "token") with no gloss.
- "Relative to GDP, China spends over triple India's share on research." This reads like a news anchor.
- "I track that race by the numbers." A generic follow line.
- The payoff "Cheap AI sits on expensive research." is good.

### 5. Verdict: APPROVE WITH CORRECTIONS
- "Liang Wenfeng's young team trained it on export-restricted chips." becomes **"Founder Liang Wenfeng says his team is mostly fresh graduates, and they trained it on Nvidia H800s, chips the US later barred from sale to China."**
- "India now offers 38,000 cheap government GPUs." becomes **"India's AI Mission now subsidises access to over 38,000 GPUs, from ₹65 an hour."** If the post-February total can be confirmed, update the number. Otherwise say "this February".
- "If India funds research teams, its own DeepSeek could follow." becomes **"My read: if India funds research teams, its own DeepSeek becomes far more likely."**
- Label the reel as background (Dec 2024 model), not news.

---

## REEL 4: Samsung's humanoid factory plan and the reliability bar

### 1. Claim check

| Script line | Status | Supporting text |
|---|---|---|
| "Ninety-nine percent sounds perfect. On a factory line, it's failure." | SUPPORTED as a framing, unattributed | The idea comes from Samsung RX's Kris Hauser (repo e8/e9; exact English wording not verified by me or the repo). The Robot Report: "A robot with a 99% success rate is not necessarily 99% automated." |
| "Samsung plans humanoids on its production lines, aiming for AI-driven factories by 2030." | SUPPORTED | Samsung Newsroom, 1 Mar 2026: "Samsung is progressively introducing humanoid and task-specialized robotics across its production lines"; title: "Strategy To Transition Global Manufacturing Into 'AI-Driven Factories' by 2030". |
| "At 99% per step, a hundred-step job finishes cleanly only about 37% of the time." | SUPPORTED | The Robot Report: "At a 99% success rate for each action, the probability that all 100 succeed on the first attempt is just 36.6%." 0.99^100 = 0.366. |
| "At 99.99%, it finishes about 99% of the time." | SUPPORTED | Same page: "At 99.99%, it reaches 99.0%." It "assumes equal and independent success rates". |
| "If Samsung's humanoids reach that, its 2030 plan looks realistic." | UNSUPPORTED / OVERSTATED | No source ties the 2030 plan to a single reliability number. The plan also covers agentic AI, logistics and assembly robots, and cost and speed matter too. Samsung has published no humanoid success rate. |
| "When Samsung shows its humanoid, I'll ask its success rate." | SUPPORTED as framing | The CES 2027 reveal is reported (Reuters via TNW/Engadget, single unnamed source) and not confirmed by Samsung. The script wisely does not assert it. |

### 2. Context and attribution
The maths is correct and the plan is attributed to Samsung. The flaw is the causal leap to "realistic". The script also
never uses the actual news peg (the reported board demo of 26 Nov and the CES plan), so the reel has no reason to exist today.

### 3. Freshness
Strategy release 1 Mar 2026: **background**. Hauser's reliability remarks date from Sep 2026. Humanoid demo reports of 26-29 Nov 2026 are **recent** but unused.

### 4. Spoken-language review
- The opening is strong and natural.
- "A demo proves it once; factories need it every time." A good payoff.
- "If Samsung's humanoids reach that, its 2030 plan looks realistic." This is artificial resolution and overclaims.

### 5. Verdict: APPROVE WITH CORRECTIONS (minor)
- "If Samsung's humanoids reach that, its 2030 plan looks realistic." becomes **"If Samsung's humanoids reach that, one of the biggest obstacles to its 2030 plan falls away."**
- Optional: "Ninety-nine percent sounds perfect. On a factory line, it's failure." becomes **"Ninety-nine percent sounds perfect. Samsung's own robotics lead says on a factory line, it isn't good enough."** Use this only if the creator accepts the translated-quote caveat (repo e8).

---

## REEL 5: Koppar's AI-designed LTE modem board

### 1. Claim check

| Script line | Status | Supporting text |
|---|---|---|
| "An AI designed a 4G modem board." | OVERSTATED (company claim, unattributed) | Koppar blog, 6 Nov 2026: "a Quectel EC25-EUX, an RP2040 ... Koppar designed it from a one-page spec". It is a carrier board for a bought, pre-certified LTE module, and the board that works had its "copper ... redrawn by hand" (bring-up post, 28 Nov). |
| "It passed every automatic check, yet had twelve problems." | OVERSTATED ("every automatic check"); twelve SUPPORTED | Blog: "passed everything **Koppar checks** before it releases a board: KiCad's design rule check with 0 errors ... all 71 nets connected." Bring-up post: "found 12 problems those checks don't look for". REVIEW.md "What we changed" table: 12 rows (counted). |
| "Startup Koppar wants plain English to become circuit boards." | SUPPORTED | koppar.ai: "designs one from a plain-English description". |
| "Its AI chose parts and routed the board around a bought-in modem." | SUPPORTED (company claim) | Bring-up post: "Koppar designed the board from the spec: the schematic, the parts, the placement and the routing." |
| "A review found antenna lines at 35 ohms instead of 50, and a backwards SIM slot." | SUPPORTED | REVIEW.md: "**35 Ω** grounded coplanar ... The module and the antennas are 50 Ω"; "The SIM socket's card mouth faces into the board ... Socket turned 180°". The 35 Ω is a closed-form estimate. The review was done with **Claude Code** plus the founder's visual check (blog: "Claude Code, connected to Koppar over MCP, read the schematic ..."). |
| "People fixed them and redrew the copper by hand." | SUPPORTED | Bring-up post: "Every one was fixed before ordering, and the copper was redrawn by hand." |
| "One of two boards now makes calls." | SUPPORTED (self-reported), with a conflict | Bring-up post: "board 2 now works end to end ... places and answers calls". README: "Board 1 ... didn't appear on USB after a second soldering pass". REV-C.md describes the board faults the other way round. Do not name a board number. |
| "Next, a third revision could test those lessons." | SUPPORTED | REV-C.md: "Rev C: what to change, from bringing up rev B". |
| "rule checks make a board legal, not good" | SUPPORTED (borrowed) | Blog: "Those checks say a board is complete and legal. They do not say it is a good board." This is Koppar's own line, used without credit. |

### 2. Context and attribution
Every fact comes from the company itself (blog, repo, homepage). There is no independent test of the working board, and the
script never says "Koppar says". Saying "An AI designed" while humans redrew the copper of the working board is framing the
company uses itself, but a careful viewer will call it misleading. The review that found the 12 problems was itself
AI-assisted (Claude Code), which the script leaves out.

### 3. Freshness
Design review 6 Nov 2026 (backlog). Bring-up post 28 Nov 2026: **recent** (4 days).

### 4. Spoken-language review
- Natural and concrete. "That gap is what I'll keep testing." is a mildly generic series line. "Testing" implies the creator tests boards; prefer "tracking".

### 5. Verdict: APPROVE WITH CORRECTIONS
- "An AI designed a 4G modem board." becomes **"A startup says its AI designed a 4G modem board."**
- "It passed every automatic check, yet had twelve problems." becomes **"It passed every check the company runs, yet had twelve problems."**
- "A review found antenna lines at 35 ohms instead of 50, and a backwards SIM slot." becomes **"A datasheet review, by the founder with an AI assistant, found antenna lines at 35 ohms instead of 50, and a backwards SIM slot."**
- "Until then, rule checks make a board legal, not good." becomes **"As Koppar itself puts it, rule checks make a board legal, not good."**
- "That gap is what I'll keep testing." becomes **"That gap is what I'll keep tracking."**

---

## YOUTUBE 1: Musk's real legacy is the price of orbit

### 1. Claim check (material claims and numbers)

| Script line | Status | Supporting text |
|---|---|---|
| "In 2001, Elon Musk wanted to put a small greenhouse on Mars." | SUPPORTED (Musk's account) | WIRED 2012 Q&A (UNT web archive): "I called it the Mars Oasis missions. The idea was to send a small greenhouse to the surface of Mars". |
| "American rockets cost about $65 million each, and he needed at least two." | SUPPORTED, slightly generalised | WIRED 2012: "**The cheapest US rocket that could do it** would have cost $65 million, and I figured I would need at least two." |
| "SpaceX was founded in 2002." | SUPPORTED (repo sources; standard fact) | Not re-opened. |
| "Falcon 1, failed three times, in 2006, 2007 and 2008." | SUPPORTED (repo sources; standard fact) | Not re-opened. |
| "Musk later said a fourth failure would have been game over." | SUPPORTED (repo e6/n8; not re-opened) | Not re-opened. |
| "On September 28, 2008 ... first privately built liquid-fuelled rocket to do it." | SUPPORTED (repo e5; standard fact) | Not re-opened. The "first" is usually phrased "privately developed". |
| "NASA signed a cargo contract worth about $1.6 billion." | SUPPORTED (repo n10/n11; standard fact) | Not re-opened. |
| "Musk has said raw materials are only about 2% of a rocket's price." | SUPPORTED | WIRED 2012: "the materials cost of a rocket was around 2 percent of the typical price". |
| "Imagine scrapping an airliner after every flight. That was spaceflight." | OVERSTATED | The Shuttle orbiter and boosters were reused. The NASA paper cited below says reuse "probably contributed to very high shuttle launch cost". |
| December 2015 first orbital booster landing; 2017 reflight | SUPPORTED (repo e11/e12; standard facts) | Not re-opened. |
| "By August 2026, one single booster had flown 37 times." | SUPPORTED | Space.com: "the record-breaking 37th mission for this rocket's first stage, a booster designated B1067 ... (Aug. 25)". |
| "In 2025, Falcon 9 flew 165 missions, every one successful." | SUPPORTED | Space.com: "Last year, it flew 165 missions ... And all 165 of those flights were fully successful." |
| "A 2018 NASA analysis put the Space Shuttle at about $54,500 per kilogram ... Falcon 9's advertised price worked out to about $2,720." | SUPPORTED | NASA NTRS 20200001093 (H. W. Jones, NASA Ames): "NASA's space shuttle had a cost of about $1.5 billion to launch 27,500 kg to LEO, $54,500/kg. SpaceX's Falcon 9 now advertises a cost of $62 million to launch 22,800 kg to LEO, $2,720/kg." Spoken aloud, "$2,720" needs "per kilogram". |
| **"So what did reuse change? ... That's roughly twenty times cheaper."** and **"Reuse made orbit roughly twenty times cheaper, and that's on the record."** | **WRONG (misattributed cause, contradicted by the cited source)** | Same NASA paper: "**Commercial launch** has reduced the cost to LEO by a factor of 20." In the same abstract: "**Surprisingly, launch vehicle reuse - the most anticipated method to cut cost - has not so far actually cut cost** and probably contributed to very high shuttle launch cost." The $2,720/kg figure uses the $62M list price with 22,800 kg, which is Falcon 9's **expendable** maximum payload. The 20x is therefore not a reuse result. "And it's verified" / "that's on the record" turns an advertised-price comparison into a proven reuse saving. |
| "SpaceX's own filing calls it critical to cutting launch costs by 99% or more." | SUPPORTED with nuance | TechCrunch on the S-1: "The company said Starship is critical to reducing the cost of reaching orbit by 99% or more relative to the historical average launch cost." The S-1/A (repo n21) says "We **believe** that Starship can **eventually** reduce the cost ... by 99% or more". |
| "In October 2024, the launch tower's arms caught a booster." | SUPPORTED (repo e17/n22; standard fact) | Not re-opened. |
| "In September 2026, Starship reached orbit for the first time." | SUPPORTED (repo e20/n24/n25) | Not re-opened; the SpacePolicyOnline line in the repo says "IFT-14 in September was the first time Starship reached orbit". |
| "On November 14, 2026, the tower caught the ship itself, a world first." | SUPPORTED | Space.com: "SpaceX's first-ever recovery of a Starship upper stage ... on Saturday (Nov. 14), when the launch tower ... caught Starship's Ship spacecraft". |
| "But that flight's booster diverted to a splashdown in the Gulf instead of being caught." | **OVERSTATED softening / misleading** | AP via ADN, 14 Nov 2026: "thwarted when the booster **fell into the Gulf of Mexico and exploded**". Al Jazeera: "with the first-stage booster **exploding** shortly after Friday's liftoff". SpaceX's "diverted to an offshore splashdown" is the company's euphemism. |
| "And I found no record of a caught ship flying again." | SUPPORTED as an honest absence statement | — |
| "NASA's Inspector General says Starship needs more than ten tanker flights to fill a depot in orbit." | SUPPORTED | OIG IG-26-004 (Mar 2026): "the Starship storage depot ... which will be followed by more than 10 Starship tankers carrying propellant." |
| "Moving super-cold propellant between two vehicles in space has never been done." | SUPPORTED as of the audit date | OIG: "the technologies and processes being used are entirely new and have never been done vehicle-to-vehicle." This is a March 2026 statement; the script should date it. |
| "That test slipped from March 2025 to March 2026, and I found no public record that it has happened." | SUPPORTED | OIG: "This test was planned for March 2025 but has been delayed 12 months to March 2026." |
| "NASA now plans its first landing for 2028." | OVERSTATED / ambiguous | NASA, 4 Nov 2026: "Artemis III test flight in 2027 and Artemis IV Moon landing mission in 2028." "First landing" erases Apollo. In this paragraph it implies a Starship landing in 2028, but the lander for Artemis IV has not been named (repo e25 limitation). |
| "In February 2026, Musk said SpaceX would prioritise a city on the Moon. Mars work ... five to seven years." | SUPPORTED | NBC/Reuters, 9 Feb 2026: "shifted its focus to building a 'self-growing city' on the moon ... start on Musk's long-held ambition of a city on Mars within five to seven years". |
| "In January 2026, SpaceX asked the FCC to approve up to one million computing satellites." | SUPPORTED | FCC DA-26-113: "application by Space Exploration Holdings, LLC (SpaceX) for a new NGSO system of up to one million satellites ... (filed Jan. 30, 2026)". Accepted for filing is not approval; the script says "asked", which is correct. |
| "The space station needs about 477 square metres of radiators to shed 70 kilowatts." | SUPPORTED | Astronomy.com: "a total of 5,134 square feet (476.9 square meters) of radiating surface and expels up to 70 kilowatts of waste heat." |
| "One engineer's estimates put an orbital data centre at two to three times the cost of one on Earth." | OVERSTATED (imprecise range) | Astronomy.com and IEEE Spectrum both report McCalip's estimate as about $51B vs about $16B, "more than three times". The live calculator now shows $31.2B vs $14.8B, about 2.1x. "Two to three" understates the published figure and blends two model versions. |
| "For launch, yes. Reuse made orbit roughly twenty times cheaper, and that's on the record." | **WRONG** | See above. |

### 2. Context and attribution
Most claims are attributed and planned items are labelled ("That's a target, not a result"; "For now, it's a proposal").
The serious failure is the documentary's **central payoff**: it credits reuse with the 20x drop, while the only source cited
for the 20x says reuse has *not* yet cut cost and attributes the drop to commercial launch. The booster explosion is
reduced to SpaceX's euphemism.

### 3. Freshness
Evergreen documentary. Newest facts: tower ship catch 14 Nov 2026 and SpaceX slow-motion videos 17 Nov (about 2.5 weeks). **Background.**

### 4. Spoken-language review
- Formulaic signposts repeated across both YouTube scripts: "So here's the question.", "Now the surprising part.", "So, back to the question." These read as a template.
- "But the direction is clear, and it's verified." Overclaims, and has a news-anchor cadence.
- "If you want evidence before hype, subscribe." A generic follow call.
- "Falcon 9's advertised price worked out to about $2,720." The unit "per kilogram" is missing when spoken.

### 5. Verdict: APPROVE WITH CORRECTIONS. Blocking: do not record until the reuse lines change.
- "Imagine scrapping an airliner after every flight. That was spaceflight." becomes **"Imagine scrapping most of an airliner after every flight. That was most of spaceflight."**
- "So what did reuse change? A 2018 NASA analysis put the Space Shuttle at about $54,500 per kilogram to low orbit. Falcon 9's advertised price worked out to about $2,720. That's roughly twenty times cheaper. One caution: that's a list price, not SpaceX's internal cost. But the direction is clear, and it's verified." becomes **"So what changed? A 2018 NASA analysis put the Space Shuttle at about $54,500 per kilogram to low orbit. Falcon 9's advertised price worked out to about $2,720 per kilogram, roughly twenty times cheaper. Two cautions. That's a list price, not SpaceX's internal cost. And the same NASA paper credits commercial competition for the drop, saying reuse hadn't yet been shown to cut costs. SpaceX doesn't publish what reuse saves."**
- "But that flight's booster diverted to a splashdown in the Gulf instead of being caught." becomes **"But that flight's booster was diverted offshore and exploded in the Gulf instead of being caught."**
- "Moving super-cold propellant between two vehicles in space has never been done." becomes **"As of NASA's March 2026 audit, moving super-cold propellant between two vehicles in space had never been done."**
- "NASA now plans its first landing for 2028." becomes **"NASA now plans its next crewed landing for 2028, and hasn't said which lander will fly it."**
- "One engineer's estimates put an orbital data centre at two to three times the cost of one on Earth." becomes **"One engineer's cost model has put an orbital data centre at roughly two to three times the cost of one on Earth, depending on his assumptions."**
- "For launch, yes. Reuse made orbit roughly twenty times cheaper, and that's on the record." becomes **"For launch, yes. Falcon 9 made orbit roughly twenty times cheaper at list price, and that's on the record. Reuse is SpaceX's bet for the next drop."**
- Vary the signposts ("So here's the question" / "Now the surprising part" / "So, back to the question") so they don't match YouTube 2 word for word.

---

## YOUTUBE 2: India has the talent. Why doesn't it lead?

### 1. Claim check

| Script line | Status | Supporting text |
|---|---|---|
| "Outside China, India's AI talent pool trails only America's. Stanford's AI Index counted 50,460 Indian AI authors and inventors in 2025." | SUPPORTED | AI Index 2026 ch.1 PDF: "Zeki identifies talent outside of China ..."; "the United States (220,520), followed by India (50,460)". |
| "one of the largest net outflows of AI talent it tracked" | SUPPORTED (understated) | Same PDF: "India had **the largest** net outflows at -16.9 in 2025." |
| "Liang Wenfeng, says his team was mostly fresh graduates, with no one returning from overseas." | SUPPORTED (attributed; about the V2 team) | ChinaTalk: "We are mostly fresh graduates ..."; "The team behind the V2 model doesn't include anyone returning to China from overseas". |
| "37 billion of its 671 billion parameters" | SUPPORTED | DeepSeek-V3 report. |
| "$5.6 million ... covers only the final training run, excluding the research before it" | SUPPORTED | DeepSeek-V3 report (quoted under Reel 3). |
| "China spent 2.80% of its GDP on R&D in 2025." | SUPPORTED | NBS English, Oct 2026: "the investment intensity of R&D expenditures (as a share of GDP) was 2.80%". |
| "India's government reports 0.84% for 2023 to 2024." | SUPPORTED | PIB PRID 2298884: "Rs. 244,767.81 Crore (0.84 % of GDP) in 2023-24". |
| "Even China's revised 2023 figure, 2.58%, is over three times India's share." | SUPPORTED | NBS Oct 2025 table: "Revised Investment Intensity of R&D Expenditures in 2023 (%) National Total ... 2.58". 2.58/0.84 = 3.07. |
| "In 2022, China produced 898,949 science and engineering papers. India produced 207,390, third in the world, but about a quarter of China." | SUPPORTED | NSF NCSES: "China 898,949 United States 457,335 India 207,390". 23% is "about a quarter". |
| "In 2025, Indian applicants filed 105,163 patent applications, up 37.5%." | SUPPORTED | WIPO press release 2026: "India's filings grew 37.5%, to 105,163 applications". Counted by applicant origin. |
| "India's patent office granted only 19,872 patents that year, down from 64,941." | SUPPORTED | WIPO India country profile: "Patent Grants 19,872 ↓69.4%" (implies about 64,940). Note: grants by the Indian office, including foreign applicants, set against filings by Indians worldwide. "Ideas are arriving faster than the system can approve them" is interpretation, though pendency did rise (Policy Edge, per repo). |
| "In 2024, China made 28% of the world's manufacturing output. India made 3%." | SUPPORTED (computed) | World Bank API NV.IND.MANF.CD (updated 11 Nov 2026), 2024: CHN 4.653T / WLD 16.622T = 27.99%; IND 0.494T / WLD = 2.97%. 2025 values are now also published (27.4% / 3.0%). |
| "In 2025, China installed 354,000 industrial robots, 59% of the world total. India installed about 10,500." | SUPPORTED | IFR release: "now account for 59% of global deployments ... 354,000 industrial robots have been installed in 2025"; "India installed almost 10,500 units in 2025". |
| "CATL and BYD together held over 55% of global usage in 2025." | SUPPORTED | CnEVPost (SNE Research): "CATL 39.2% ... BYD 16.4%"; "accounting for 55.6%". These are EV batteries only; the script says "electric vehicle batteries", which is correct. |
| "India's battery incentive scheme targeted 50 gigawatt hours. By March 2026, just one gigawatt hour was installed." | SUPPORTED | MHI Rajya Sabha answer 3908 (27 Mar 2026): "to establish 50 GWh ... 40 GWh has been awarded ... TOTAL 40 1" (capacity installed). |
| "In 2023, China's SMIC was found making 7-nanometre chips without the most advanced lithography machines." | SUPPORTED | TechInsights: "a Kirin chip using SMIC's 7nm (N+2) foundry process ... without EUV lithography tools". |
| "India approved its first commercial fab, Tata's plant in Dholera, in 2024." | SUPPORTED | TechCrunch, 29 Feb 2024: "India has approved ... its first semiconductor fab facility". |
| "Micron's chip packaging plant in Gujarat began commercial production in February 2026." | SUPPORTED | PM India, 28 Feb 2026: "inaugurated the Micron ATMP ... facility in Sanand, Gujarat ... marking the commencement of commercial production". |
| "In 2023 to 2024, India's private companies funded about 45% of its research." | OVERSTATED (wrong verb) | Policy Edge: "Private Industry Share of GERD increased from 32.2% to 45.2%". That is the private sector's share of R&D expenditure, by performer, not proof that companies *funded* 45% of all research. |
| "A new national research foundation plans ₹50,000 crore over five years, most of it expected from non-government sources." | SUPPORTED | PIB 9 Aug 2023: "Rs. 50,000 crore for five years, out of which Rs. 36,000 crore ... is going to come from non-government sources". 72% is "most". "New" is fair: the Act dates from 2023. |
| "the IndiaAI Mission offers over 38,000 government GPUs at ₹65 an hour" | **WRONG ("government")**, stale | PIB 17 Feb 2026 (quoted under Reel 3): privately provided, subsidised; expansion to 58,000+ announced. |
| "Of 217 unicorns co-founded by Indians, 156 are based outside India." | SUPPORTED | IANS (Hurun 2026): "Indians have co-founded 217 unicorns worldwide of which 156 are based outside India". |
| "its lead rests on enormous spending, mostly by companies" | SUPPORTED | Xinhua/NBS 2025: "企业 ... 经费所占比重 ... 77.4%" (enterprises 77.4%). |
| "China built every link." | OVERSTATED | It contradicts the script's own "China has limits too ... without the best lithography machines". |

### 2. Context and attribution
Numbers are well sourced and dated. Problems: the GPU ownership; "funded" vs "spent"; and the conclusion "China built every
link", which is editorial and contradicts the script. Cross-year comparisons (China calendar 2025 vs India FY 2023-24)
are disclosed through the revised 2023 figure. That is good practice.

### 3. Freshness
Explainer built from 2022-2026 statistics; newest is WIPO (18 Nov 2026). **Background.**

### 4. Spoken-language review
- The same template signposts as YouTube 1: "So here's the question.", "Now the surprising part.", "So, back to the question."
- "Then comes the factory floor, where research becomes power." Slightly grandiose.
- "That is the real answer." Artificial certainty.
- "Subscribe if that's the India-China story you want." A generic follow call.
- Number density is high in the factory and battery paragraphs; consider on-screen graphics.

### 5. Verdict: APPROVE WITH CORRECTIONS
- "It also recorded something else: one of the largest net outflows of AI talent it tracked." becomes **"It also recorded something else: the largest net outflow of AI talent of any country it tracked."**
- "In 2023 to 2024, India's private companies funded about 45% of its research." becomes **"In 2023 to 2024, private companies accounted for about 45% of India's research spending."**
- "And the IndiaAI Mission offers over 38,000 government GPUs at ₹65 an hour." becomes **"And the IndiaAI Mission subsidises access to over 38,000 GPUs, from ₹65 an hour."**
- "China built every link." becomes **"China has built most of the links."**
- Replace at least two of the shared signposts so the two YouTube scripts don't sound templated.

---

## Cross-batch observations
1. **The same GPU error appears in two scripts** (Reel 3 and YouTube 2). The PIB source never calls the GPUs government-owned.
2. **The template phrases** ("So here's the question", "Now the surprising part", "So, back to the question") appear in both YouTube scripts and should be varied.
3. **Freshness:** none of the seven is fresh (within 24 h). Reel 1 and Reel 5 are recent. The rest are backlog or background. That matches their assignment as a 1 Dec backlog, but none should be presented as "today's news".
4. **What was and was not re-opened:** x.com posts, the paywalled Nature news body, and several repo-only historical sources (Falcon 1 dates, CRS contract) were not re-opened. Those claims are standard and low-risk, but their status here rests on the repository's evidence plus general knowledge, not on my own fetch.
