# Independent re-audit of the corrected V9 batch (after AUDIT_fba910f)

Auditor: independent fact-checker (Claude subagent), 2 Dec 2026 IST, on branch `claude/daily-ai-tech-research-script-taab6w` at d69971b.
Scope: the `clean` field of the seven files in `V9_Technology_Content/08_TOOLS/content/`, checked sentence by sentence against
`01_RESEARCH/<id>.evidence.json` and against primary pages I opened myself with `curl -sL -A "Mozilla/5.0 ..."` (HTML stripped,
PDFs read with `pdftotext`). I formed my own view first and read `AUDIT_fba910f.md` only afterwards. I edited no content file and committed nothing.

Status legend: OK = supported as worded; MINOR = accurate but could be tighter (optional); FIX = wrong, misleading or unsafe to record as written.

## Summary

| Script | Remaining issues | Verdict |
|---|---|---|
| reel_01_claude | None blocking. Optional: "wouldn't be enough" has no object ("...to break today's smallest keys"). "Keep switching" may be heard as "keep changing algorithms". | **CLEAR** |
| reel_02_gemini | None blocking. Optional: one of the three authors (Har-Peled) is at Illinois, not Google. "Lights" are really directions of parallel light (a fair simplification). | **CLEAR** |
| reel_03_deepseek | None blocking. "This February" is correct for a December 2026 recording but goes stale in January 2027. If it might be recorded later, say "In February 2026". | **CLEAR** |
| reel_04_samsung | None. The maths checks (0.99^100 = 0.366; 0.9999^100 = 0.990). | **CLEAR** |
| reel_05_koppar | "People fixed them" says all twelve were fixed. Koppar's own 6 Nov post says two were "only partly" addressed, and the README says the built boards (including the one that makes calls) have no recovery pads, which was one of the twelve findings. | **FIX FIRST** |
| youtube_01_elon_musk | (1) The verdict line "Falcon 9 made orbit roughly twenty times cheaper at list price" drops the comparison. The 20x is against the Space Shuttle only. The same NASA paper puts the drop against the 1970-2000 average at 7x. (2) "with landers from SpaceX and Blue Origin" implies both landers fly the 2028 landing. NASA has not said which lander will fly it. Minor issues listed below. | **FIX FIRST** |
| youtube_02_india_china | "by February" has no year in an evergreen video (it means February 2026). Minor issues: the "no one returning from overseas" quote was about the V2 team; filings by Indian applicants worldwide are compared with grants at India's office. | **FIX FIRST** (one-word fix) |

### Earlier audit (AUDIT_fba910f): every item checked

| Earlier finding | Fixed? |
|---|---|
| R1: unqualified "crack" | Yes ("theoretical crack") |
| R1: "plainer lattices are unaffected" stated as fact | Yes ("Anthropic found no speed-up on plainer lattices") |
| R1: "falls short", of what? | Partly. Now "wouldn't be enough", still with no object (optional fix) |
| R2: "any solid shape" (wrong: convex only) | Yes ("any convex solid") |
| R2: unexplained "Lean" | Yes ("a computer proof checker called Lean") |
| R3: "young team ... export-restricted chips" | Yes ("Founder Liang Wenfeng's team trained it on 2,048 Nvidia H800 chips") |
| R3: "38,000 cheap government GPUs ... now" | Yes ("This February ... subsidised access to over 38,000 private GPUs") |
| R3: forecast not labelled as opinion | Yes ("My read:") |
| R3: frame the model as history | Yes ("That 2024 figure") |
| R4: "its 2030 plan looks realistic" | Yes ("a big obstacle to its 2030 plan falls away", conditional) |
| R5: unattributed "An AI designed" | Yes ("Koppar says its AI designed") |
| R5: "every automatic check" | Yes ("every check the company runs") |
| R5: review was AI-assisted, by the founder | Yes |
| R5: borrowed "legal, not good" line | Yes ("As Koppar puts it") |
| Y1: "Reuse made orbit 20x cheaper" (WRONG) | Partly. The body paragraph is now correct. The verdict line still overstates (see FIX Y1-a). |
| Y1: airliner line | Yes ("scrapping most of an airliner") |
| Y1: booster "diverted to a splashdown" | Yes ("diverted offshore and exploded in the Gulf") |
| Y1: undated "has never been done" | Yes ("As of NASA's March 2026 audit ... had never been done") |
| Y1: "first landing for 2028" | Replaced with a new compression ("with landers from SpaceX and Blue Origin"). See FIX Y1-b. |
| Y1: data-centre "two to three times" | Yes ("two to over three times") |
| Y1: "$2,720" missing its unit | Yes ("per kilogram") |
| Y1/Y2: templated signposts | Yes (varied) |
| Y2: "one of the largest net outflows" | Yes ("the largest") |
| Y2: "funded about 45%" | Yes ("accounted for about 45% of India's research spending") |
| Y2: "38,000 government GPUs" | Yes ("privately owned GPUs"), but "by February" needs a year |
| Y2: "China built every link" | Yes ("most of the links") |

### Pages I could not open (2 Dec 2026)
- ThePrint IndiaAI article (theprint.in): a JavaScript bot check ("Just a moment"). The GPU-ownership claim rests on the repo's capture. It is consistent with PIB, which I did open.
- SEC EDGAR S-1/A (sec.gov): HTTP 403. The 99% claim was checked through TechCrunch, which I opened.
- Spaceflight Now B1067 tag page: HTTP 403. I could not confirm whether B1067 flew a 38th time after 25 Aug 2026.
- RuntimeWire: only the headline, lede and correction are free. The body is behind a sign-in.
- X posts other than Anthropic's 30 Nov post and Musk's 8 Feb post were not re-opened (SpaceX p1-p5, Google Research).
- Not re-opened, but corroborated by other pages I did open: SpacePolicyOnline, GeekWire, The Register, IEEE Spectrum (opened), Al Jazeera 28 Sep, TechCrunch 2024 DeepSeek, Korea Times.

---

## reel_01_claude

| Sentence | Status | Evidence I saw |
|---|---|---|
| AI found a theoretical crack in quantum-safe encryption. | OK | CIRG statement 1: "the scale of the new attack is galactic"; the significance is "asymptotic". "Theoretical" covers this. |
| Experts say: keep using it. | OK | CIRG: "We recommend continuing the transition to post-quantum cryptography." |
| Anthropic says an internal Claude model discovered it, in four papers published November 30. | OK | Raw README: "four papers ... The results were discovered by an internal research Claude model." Anthropic's X post is time-stamped "11:01 PM · Nov 30, 2026" (UTC; it was 1 Dec in IST). |
| They target the lattice maths behind new quantum-resistant standards. | OK / MINOR | CIRG: module lattices "form the basis of several NIST PQC standards". Strictly, paper 1 is the attack; papers 2-4 are reductions and a construction. Fine for a reel. |
| It exploits extra structure, and Anthropic found no speed-up on plainer lattices. | OK | CIRG: "comes from exploiting the kind of algebraic structure used in these standards"; "Anthropic said it found no improvement ... in quantum attacks on the unstructured ones." |
| Independent cryptographers say even two to the power of a thousand quantum operations wouldn't be enough. | OK / MINOR | CIRG footnote: "even (say) 2^1000 quantum operations would be far below its cost for the smallest parameter sets (ML-KEM-512 and ML-DSA-44)". Optional: add "to break today's smallest keys". CIRG members got early drafts from Anthropic but serve "in a personal capacity". |
| Older encryption like RSA remains the bigger quantum risk. | OK | CIRG: existing systems "can be broken with far fewer quantum resources"; MIT TR quotes El Kaafarani: "the real and immediate quantum risk remains with the RSA and elliptic-curve cryptography". |
| If the attack improves, these standards could need upgrades. | OK (conditional) | CIRG: "reasonable to expect that the attack will be improved ... A key question is whether such improvements will actually reduce the cost". |
| So keep switching, and build systems that can swap algorithms fast. | OK / MINOR (spoken) | CIRG: "designing agile systems so that individual schemes can be replaced quickly". "Keep switching" could be heard as "keep changing algorithms". "Keep migrating" is clearer. |

No stale time words. Verdict: **CLEAR**.

## reel_02_gemini

| Sentence | Status | Evidence I saw |
|---|---|---|
| Google's AI may have cracked a 1950s puzzle. | OK (hedged) | arXiv 2611.32334 v3: Hadwiger [Had57], Levi [Lev55]; "This resolves Hadwiger's covering conjecture in three dimensions." |
| How many lights does it take to light up the whole surface of any convex solid? | OK | v3: "Let K ⊂ R3 be an arbitrary convex body"; Boltyanski's illumination formulation is about directions that light boundary points. |
| Mathematicians guessed eight; the best proof needed fourteen. | OK | v3: "Prymak [Pry23] improved it to c(K) ≤ 14 ... the conjectured bound c(K) ≤ 8"; arXiv 2112.10698 abstract: "14 smaller homothetic copies". |
| Google researchers say their Gemini system found a proof of eight. | OK / MINOR | v3 AI Disclosure: "An experimental harness at Google on top of Gemini 4 Carbon discovered the proof with minimal human steering". Har-Peled (third author) is at the University of Illinois. |
| Two opposite lights cover everything except a thin outline. | OK | v3: "the directions ±ξ immediately illuminate every boundary point of K outside the shadow boundary". |
| That outline splits into six pieces: six more lights. | OK | v3 Fig. 1.1: "sh(K, ξ) splits into six contiguous arcs ... The 2 + 6 = 8 illumination scheme". |
| The authors say a computer proof checker called Lean verified every step. | OK (attributed) | v3: "an agentic harness on Gemini 4 Carbon produced the formal verification in Lean 4". The arXiv abstract page lists a Lean 4 formalization in the ancillary files. |
| If geometers confirm this preprint, the answer is eight. | OK | Preprint; v3 dated 27 Nov 2026; no journal reference. |
| Before you trust any AI breakthrough, ask: who checked it? | OK | Editorial. |

Verdict: **CLEAR**.

## reel_03_deepseek

| Sentence | Status | Evidence I saw |
|---|---|---|
| DeepSeek's $5.6 million AI had a footnote. That 2024 figure covered only the final training run. | OK | V3 report PDF: "$5.576M. Note that the aforementioned costs include only the official training of DeepSeek-V3, excluding ... prior research and ablation experiments". |
| Founder Liang Wenfeng's team trained it on 2,048 Nvidia H800 chips. | OK | V3 report: "3.7 days on our cluster with 2048 H800 GPUs"; Tom's Hardware repeats it. |
| Of 671 billion parameters, only 37 billion switch on per token. | OK | V3 report: "671B total parameters with 37B activated for each token". |
| This February, India's AI Mission subsidised access to over 38,000 private GPUs. | OK / MINOR (time word) | PIB PRID 2229397 (17 Feb 2026): "the existing 38,000 plus high-end GPUs have been made available at ₹ 65 per hour". Private ownership rests on ThePrint (not openable today). "This February" is right only for a 2026 recording. |
| China spends over three times India's share of GDP on research. | OK | NBS 2025 communique: "2.80%"; NBS 2024 note: 2023 "revised to 2.58 percent"; PIB PRID 2298884: India "0.84 % of GDP in 2023-24". 3.07x to 3.33x for every pairing. |
| My read: if India funds research teams, its own DeepSeek gets far more likely. | OK (labelled opinion) | — |
| Cheap AI sits on expensive research. | OK | Editorial payoff. |

Verdict: **CLEAR**. Optional: "In February 2026" if it could be recorded after December.

## reel_04_samsung

| Sentence | Status | Evidence I saw |
|---|---|---|
| Ninety-nine percent sounds perfect. On a factory line, it's failure. | OK (framing) | The Robot Report: "A robot with a 99% success rate is not necessarily 99% automated." |
| Samsung plans humanoids on its production lines, aiming for AI-driven factories by 2030. | OK | Samsung Newsroom, 1 Mar 2026: "transition all manufacturing operations into 'AI-Driven Factories' by 2030"; "progressively introducing humanoid and task-specialized robotics across its production lines". |
| A factory job is a chain of steps. | OK | Illustration from The Robot Report. |
| At 99% per step, a hundred-step job finishes cleanly only about 37% of the time. | OK | Robot Report: "36.6%"; recomputed 0.366. |
| At 99.99%, it finishes about 99% of the time. | OK | Robot Report: "At 99.99%, it reaches 99.0%"; recomputed 0.990. |
| If Samsung's humanoids reach that, a big obstacle to its 2030 plan falls away. | OK (conditional opinion) | — |
| A demo proves it once; factories need it every time. / Ask any humanoid demo for its success rate. | OK | Editorial. |

Verdict: **CLEAR**.

## reel_05_koppar

| Sentence | Status | Evidence I saw |
|---|---|---|
| Koppar says its AI designed a 4G board. | OK (attributed) | Bring-up post (28 Nov): "Koppar designed the board from the spec: the schematic, the parts, the placement and the routing." |
| It passed every check the company runs, yet had twelve problems. | OK | Review post (6 Nov): "passed everything Koppar checks before it releases a board". REVIEW.md "What we changed" has 12 rows (counted). |
| The startup wants plain English to become circuit boards. | OK | koppar.ai: "designs one from a plain-English description". |
| Its AI chose parts and routed copper around a bought-in modem. | OK | Bring-up post as above; the module is a Quectel EC25-EUX. |
| The founder's AI-assisted review found 35-ohm antenna lines, not 50, and a backwards SIM slot. | OK | RuntimeWire lede: founder Abijah Kajabika, "a one- to two-hour review using Claude Code and his own visual inspection". REVIEW.md: "35 Ω ... The module and the antennas are 50 Ω"; "card mouth faces into the board". |
| People fixed them and redrew the copper by hand. | **FIX** | The bring-up post says "Every one was fixed before ordering". Koppar's own 6 Nov review post says "Everything on that list is addressed in rev B ... two items only partly". The repo README says "The boards of this first order have no recovery pads on the back ... the design files have them". Recovery pads were finding 12 of 12. So the board that "now makes calls" does not carry all twelve fixes. |
| Koppar says one of two boards now makes calls. | OK (attributed) | Bring-up post: "board 2 now works end to end ... places and answers calls". No board number is named, which avoids the REV-C.md conflict. |
| Next, a third revision could test those lessons. | OK | REV-C.md exists. |
| As Koppar puts it, rule checks make a board legal, not good. | OK | Review post: "Those checks say a board is complete and legal. They do not say it is a good board." |

Verdict: **FIX FIRST**. Replace "People fixed them and redrew the copper by hand." with **"People fixed most of them and redrew the copper by hand."**

## youtube_01_elon_musk

| Sentence | Status | Evidence I saw |
|---|---|---|
| In 2001, Elon Musk wanted to put a small greenhouse on Mars. | OK (Musk's account) | WIRED 2012 Q&A (UNT archive): "Mars Oasis ... send a small greenhouse to the surface of Mars". |
| The plan died on a price tag. | OK (narrative) | — |
| The cheapest suitable American rocket cost about $65 million, and he needed at least two. | MINOR | WIRED: "The cheapest US rocket that could do it would have cost $65 million, and I figured I would need at least two." This is Musk's estimate, stated as fact. Optional: "By his count, the cheapest..." |
| SpaceX was founded in 2002. | OK | Repo: Physics Today, S-1/A, spacex.com (not re-opened; standard fact). |
| Its first rocket, Falcon 1, failed three times, in 2006, 2007 and 2008. | OK | Space.com 2008: "March 2006 ... second attempt ... On Aug. 2" (2007 date from the repo). |
| Musk later said a fourth failure would have been game over. | OK | CBS 60 Minutes transcript: "A fourth failure would have been absolutely game over." |
| On September 28, 2008, the fourth Falcon 1 reached orbit, the first privately developed liquid-fuelled rocket to do it. | OK | Space.com: "first privately built liquid-fueled booster to reach orbit" (lifted off 28 Sep local time). |
| Months later, NASA signed a cargo contract worth about $1.6 billion. | OK | NASA SP-2014-617 (opened): 23 Dec 2008, $1.6 billion for 12 missions. |
| Musk has said raw materials are only about 2% of a rocket's price. | OK | WIRED: "around 2 percent of the typical price". |
| Imagine scrapping most of an airliner after every flight. | OK | Rhetorical. |
| In December 2015, a Falcon 9 booster landed after an orbital launch for the first time. | OK | Space.com: "history's first-ever rocket landing during an orbital launch" (Dec. 21). |
| In 2017, a used booster flew again. | OK | Space.com 36291 (opened). |
| By August 2026, one single booster had flown 37 times. | OK / MINOR | Space.com: "record-breaking 37th mission ... B1067" (25 Aug). I could not open Spaceflight Now to rule out a 38th flight in Sep-Nov. The sentence is dated, so it stays true either way. "One single" is redundant. |
| A 2018 NASA analysis put the Space Shuttle at about $54,500 per kilogram to low orbit. Falcon 9's advertised price worked out to about $2,720 per kilogram, roughly twenty times cheaper. | OK | NTRS 20200001093 abstract, word for word. It is one NASA Ames researcher's conference paper (ICES-2018-81). "A NASA analysis" is acceptable. |
| That's a list price, not SpaceX's internal cost. | OK | — |
| And the same NASA paper credits commercial launch companies for the drop, saying reuse hadn't yet cut costs. | OK | NTRS: "Surprisingly, launch vehicle reuse ... has not so far actually cut cost". |
| Falcon 9 still throws away its second stage. Starship ... both stages come back. | OK | AP/ADN, Dontchev: "We still throw that second stage away every single flight." |
| SpaceX's own filing calls it critical to cutting launch costs by 99% or more. That's a target, not a result. | OK | TechCrunch on the S-1: "Starship is critical to reducing the cost of reaching orbit by 99% or more" (EDGAR 403). |
| In October 2024, the launch tower's arms caught a booster. | OK | Scientific American / Space.com, 13 Oct 2024. |
| In September 2026, Starship reached orbit for the first time. | OK | OPB/NPR, 28 Sep 2026: "Flight 14 was the first to send Starship into orbit". |
| On November 14, 2026, the tower caught the ship itself, a world first. | OK | Space.com: "first-ever recovery of a Starship upper stage ... Saturday (Nov. 14)". 14 Nov 2026 is a Saturday. |
| But that flight's booster was diverted offshore and exploded in the Gulf instead of being caught. | OK | AP/ADN: "fell into the Gulf of Mexico and exploded"; Space.com: low-fuel warning, "diverted to splash down in the Gulf". |
| And I found no record of a caught ship flying again. | OK | Honest absence statement. |
| To land on the Moon, NASA's Inspector General says Starship needs more than ten tanker flights to fill a depot in orbit. | OK / MINOR | OIG IG-26-004: "followed by more than 10 Starship tankers". This was said in March 2026. NASA's 4 Nov update says both landers were "redesigned" to simplify missions, so "said in March" is safer than "says". |
| As of NASA's March 2026 audit, moving super-cold propellant between two vehicles in space had never been done. | OK | OIG: "never been done vehicle-to-vehicle". |
| That test slipped from March 2025 to March 2026, and I found no public record that it has happened. | OK | OIG: "planned for March 2025 but has been delayed 12 months to March 2026". A web search found no completed ship-to-ship transfer. |
| NASA now plans its next crewed landing for 2028, with landers from SpaceX and Blue Origin. | **FIX** | NASA, 4 Nov 2026: "Artemis IV Moon landing mission in 2028 ... NASA is working with SpaceX and Blue Origin to develop lunar landers"; "Both ... are targeting to be able to support a crewed lunar landing in 2028." NASA has not said which lander flies. The sentence implies both are used. |
| In February 2026, Musk said SpaceX would prioritise a city on the Moon. Mars work, he said, would start in five to seven years. | OK / MINOR | Musk on X (opened): "SpaceX will also strive to build a Mars city and begin doing so in about 5 to 7 years". He was talking about a Mars **city**, not all Mars work. |
| In January 2026, SpaceX asked the FCC to approve up to one million computing satellites. | OK | FCC DA-26-113: "up to one million satellites ... (filed Jan. 30, 2026)". |
| In a vacuum, heat can only escape by radiating away, so radiators get huge. | OK | Astronomy.com. |
| The space station needs about 477 square metres of radiators to shed 70 kilowatts. | OK | Astronomy.com: "476.9 square meters ... up to 70 kilowatts". |
| One engineer's cost model put an orbital data centre at two to over three times the cost of one on Earth. | OK | IEEE Spectrum: $51B vs $16B (3.2x); McCalip's live page: $31.2B vs $14.8B (2.1x). |
| For now, it's a proposal. | OK | — |
| For launch, yes. Falcon 9 made orbit roughly twenty times cheaper at list price, and that's on the record. | **FIX** | The NTRS paper says the 20x is against the Shuttle: "Shuttle's launch cost was about 20 times that of the Falcon 9". The same paper: "The average 1970 to 2000 launch cost of $18.5 k/kg is reduced by a factor of 7 for the Falcon 9". Without "than the Shuttle", the verdict presents the most favourable comparison as the general drop in launch cost. |
| Reuse is SpaceX's bet for the next drop. / For everything beyond launch, not yet ... three unproven numbers ... | OK | Editorial, consistent with the sources. |

Verdict: **FIX FIRST** (two lines).

## youtube_02_india_china

| Sentence | Status | Evidence I saw |
|---|---|---|
| Outside China, India's AI talent pool trails only America's. | OK | AI Index 2026 ch.1 PDF: "Zeki identifies talent outside of China"; US 220,520, then India 50,460. |
| Stanford's AI Index counted 50,460 Indian AI authors and inventors in 2025. | OK | Same PDF. |
| ...the largest net outflow of AI talent of any country it tracked. | OK | PDF: "India had the largest net outflows at -16.9 in 2025". |
| DeepSeek's founder, Liang Wenfeng, said in 2024 his team was mostly fresh graduates, with no one returning from overseas. | OK / MINOR | ChinaTalk (translation of the July 2024 36Kr interview): "We are mostly fresh graduates ..."; "The team behind the V2 model doesn't include anyone returning to China from overseas". The next sentence describes V3. Optional: "his V2 team". |
| Their model switches on only 37 billion of its 671 billion parameters ... mixture of experts. | OK | V3 report. |
| The famous $5.6 million price tag? ... covers only the final training run, excluding the research before it. | OK | V3 report. |
| China spent 2.80% of its GDP on research and development in 2025. | OK | NBS (English), 16 Oct 2026. 2025 GDP is preliminary. |
| India's government reports 0.84% for 2023 to 2024. | OK | PIB PRID 2298884 (13 Aug 2026). |
| Even China's revised 2023 figure, 2.58%, is over three times India's share. | OK | NBS 2024 communique, note 3: "revised to 2.58 percent"; 2.58 / 0.84 = 3.07. |
| In 2022, China produced 898,949 ... India produced 207,390, third in the world, but about a quarter of China. | OK | NSF NCSES table (opened). 23% is "about a quarter". |
| In 2025, Indian applicants filed 105,163 patent applications, up 37.5%. | OK | WIPO press release: "India's filings grew 37.5%, to 105,163". |
| But India's patent office granted only 19,872 patents that year, down from 64,941. Ideas are arriving faster than the system can approve them. | OK / MINOR | WIPO India profile: "Patent Grants 19,872 ↓69.4%". This sets filings by Indians worldwide against grants by India's office. The interpretation is fair because pendency rose 26.9% (WIPO/Policy Edge). |
| In 2024, China made 28% of the world's manufacturing output. India made 3%. | OK | World Bank API (updated 11 Nov 2026), recomputed: 27.99% and 2.97%. |
| In 2025, China installed 354,000 industrial robots, 59% of the world total. India installed about 10,500. | OK | IFR release (opened). |
| CATL and BYD together held over 55% of global usage in 2025. | OK | SNE/CnEVPost: 39.2% + 16.4% = 55.6% (EV, PHEV, HEV). |
| India's battery incentive scheme targeted 50 gigawatt hours. By March 2026, just one gigawatt hour was installed. | OK | Lok Sabha Q.5077 (24 Mar 2026), opened: 50 GWh target, "TOTAL 40 1". |
| In 2023, China's SMIC was found making 7-nanometre chips without the most advanced lithography machines. | OK / MINOR | TechInsights (Sep 2023): "SMIC's 7nm (N+2) ... without EUV lithography tools". From background knowledge, not opened: TechInsights first reported SMIC 7nm in a 2022 crypto-mining chip. Optional: "In 2023, a teardown found SMIC 7-nanometre chips in a Huawei phone". |
| India approved its first commercial fab, Tata's plant in Dholera, in 2024. | OK | TechCrunch, 29 Feb 2024. Production is now expected mid-2028 (TrendForce/Outlook); the script does not claim a date. |
| Micron's chip packaging plant in Gujarat began commercial production in February 2026. | OK | PM India: "marking the commencement of commercial production" (28 Feb 2026). |
| In 2023 to 2024, private companies accounted for about 45% of India's research spending. | OK | Policy Edge: "Private Industry Share of GERD ... 45.2%". |
| A new national research foundation plans ₹50,000 crore over five years, most of it expected from non-government sources. | OK | PIB 9 Aug 2023: "Rs. 50,000 crore for five years, out of which Rs. 36,000 crore ... from non-government sources" (72%). |
| And by February, the IndiaAI Mission was subsidising access to over 38,000 privately owned GPUs, from ₹65 an hour. | **FIX** (time word) | PIB, 17 Feb 2026, confirms the figure. "By February" has no year in an evergreen video: a 2027 viewer will read it as February 2027. 20,000 more GPUs were announced, and whether they have arrived is NOT VERIFIED. |
| But a pool of chips is not the same as research teams using them. | OK | ThePrint (repo capture): researchers received 0.8% of the subsidy. |
| China has limits too ... mostly by companies. | OK | NBS 2025: enterprises 77.4% of R&D spending. |
| Of 217 unicorns co-founded by Indians, 156 are based outside India. | OK | IANS (Hurun 2026), opened. |
| Does Dholera ship its first wafers? ... China has built most of the links. | OK | Editorial. |

Verdict: **FIX FIRST** (one time word). The other notes are optional.

---

## FIX FIRST: suggested replacements

1. **reel_05_koppar**: "People fixed them and redrew the copper by hand." → **"People fixed most of them and redrew the copper by hand."**
2. **youtube_01_elon_musk (a)**: "Falcon 9 made orbit roughly twenty times cheaper at list price, and that's on the record." → **"At list price, Falcon 9 beat the Shuttle twentyfold and the old average sevenfold."**
3. **youtube_01_elon_musk (b)**: "NASA now plans its next crewed landing for 2028, with landers from SpaceX and Blue Origin." → **"NASA now plans its next crewed landing for 2028, and hasn't picked SpaceX's or Blue Origin's lander."**
4. **youtube_02_india_china**: "And by February, the IndiaAI Mission was subsidising access to over 38,000 privately owned GPUs, from ₹65 an hour." → **"And by February 2026, the IndiaAI Mission was subsidising access to over 38,000 privately owned GPUs, from ₹65 an hour."**

After these edits, re-run the validator so the word counts and duration estimates are recomputed. Each change is within ±3 words.
