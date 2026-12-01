# Reel 01: Anthropic's Claude and quantum-resistant encryption (research dossier)

Researched 1 Dec 2026 (IST). Evidence ids (e1...) refer to `reel_01_claude.evidence.json`.

**Disclosure.** The researcher who wrote this dossier is Claude, built by Anthropic, the company whose work is being
assessed. Anthropic's own pages and posts are used only for what Anthropic *claims* or *published*. Verdicts on
significance, practicality and safety come from independent sources: the Cryptography Incident Review Group (CIRG),
NIST, MIT Technology Review, NPR, WIRED, The Hacker News, The Next Web and Quantum Computing Report. Treat any
judgement here with that conflict in mind, and have a person re-read the CIRG statement (e4) before recording.

Earlier work: `library/inbox/claude-quantum-resistant-encryption.json` was used only as a list of leads. Every source
below was re-opened today, and the quotes were copied again from the pages as fetched.

---

## 1. Premise check

**Premise:** "Claude and quantum-resistant encryption."
**Verdict: accurate if framed carefully. A loose framing would mislead.**

- Accurate: on 30 Nov 2026 Anthropic published four lattice-cryptography papers. The lead paper gives a
  **quantum** algorithm that, **in theory and asymptotically**, solves some module-lattice problems (including search
  Module-LWE). Those problems underpin the NIST post-quantum standards ML-KEM (FIPS 203) and ML-DSA (FIPS 204).
  Anthropic says an internal research Claude model found the results (e1, e2, e3).
- **Wrong framings to avoid:**
  - "Claude broke encryption."
  - "Claude broke post-quantum encryption."
  - "RSA is broken."
  - "ML-KEM is unsafe."

  For the real parameter sets, CIRG calls the attack "galactic": vastly more costly than attacks already known,
  which are themselves far out of reach (e4). The papers do not concern RSA (e9, e12).
- **Corrected angle:** an AI found a new *theoretical* crack in the maths chosen to protect us from future quantum
  computers. Independent cryptographers (CIRG, 21 named members, e5) say:
  - it cannot be used against real key sizes;
  - keep switching to post-quantum encryption anyway, because today's RSA and elliptic-curve encryption are far
    easier for a future quantum computer to break (e7, e10).
- The real story is the **signal**, not a break. In Anthropic's words, "a limited signal that weaknesses in
  structured lattices could be found in the future" (e3). CIRG expects the attack "will be improved in the near
  future" (e6).

## 2. X/Twitter discovery

- **Opened: Anthropic's announcement post** (x.com page fetched directly; metrics read from the page's embedded data
  and the public syndication endpoint).
  - Post: https://x.com/AnthropicAI/status/2127538548119339339, by @AnthropicAI, created 2026-11-30T23:01:32Z
    (1 Dec, 04:31 IST).
  - It is a long-form post. Its full text is quoted in e3.
  - Metrics observed on 1 Dec 2026, about 17:20 UTC:

    | Metric | Count |
    |---|---|
    | Views | 8,933,178 |
    | Likes | 42,099 (42,102 on the syndication endpoint a moment later) |
    | Reposts | 6,760 |
    | Quotes | 3,286 |
    | Replies | 2,660 |

  - These are snapshots, not final totals.
  - The post's two links resolve to `https://cirg.org/statements/1/` ("The statement can be found here") and
    `https://github.com/anthropics/formal-math/tree/main/lattices` ("All four papers are available here"). The t.co
    redirects were checked.
- **Not opened directly:** Nadim Kobeissi's (@kaepora) post of 30 Nov, saying he had a copy before publication.
  - Seen only as quoted in TNW (e15): "this deeply remarkable cryptographic result seems to have been entirely
    discovered by prompting Claude."
  - Treat it as NOT VERIFIED at source.
- **Not checked:** x.com search and trending status (search needs a login). No trending claim is made.
- **Hacker News**, observed via the HN Firebase and Algolia APIs on 1 Dec. These counts are discovery signals, not
  evidence:

  | Item | Points | Comments |
  |---|---|---|
  | CIRG statement, item 50707834 | 767 | 413 |
  | MIT workshop panel "Understanding the Anthropic results", item 50692564, 29 Nov | 291 | 202 |
  | cirg.org homepage, item 50683945, 29 Nov | 191 | 103 |

  - Parody sites (cirgrg.org and similar) also appeared, which shows how intense the speculation was.

## 3. The 13 research questions

**1. What actually happened?**
- On 30 Nov 2026 Anthropic released:
  - four theoretical papers on lattices and lattice-based cryptography;
  - a Lean 4 formalization of their results (e1, e2).
- Exact titles (e1; title pages opened, e2):
  1. *Galactic quasi-polynomial quantum algorithms for integral and module lattices*. 283 pages, the lead attack
     paper.
  2. *Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP*. 114 pages.
  3. *A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates*. 95 pages.
  4. *Public-key encryption from GapSVP within Õ(n), classically: an adaptive reduction to decision LWE in dimension
     kn with exponential modulus*. 49 pages.
- Every paper lists "Anthropic" as author and is dated "November 2026". No individual human authors are named.
- **Paper 1 is the attack.** Papers 2-4 strengthen the theoretical foundations of *unstructured* lattice
  cryptography (e3, e4).

**2. When?**
- 16 Nov 2026: Anthropic shared the results with several CIRG members (e4).
- Mid-November: the results were discussed at an MIT "Lattice Frontier" workshop (NPR, e9).
- Late last week: rumours built up (WIRED, e11; TNW, e15). Reuters reported on 30 Nov that an announcement was
  coming. That Reuters report was **not opened** and is known only via TNW (e12, e15).
- 30 Nov 2026: the CIRG statement was dated (e4) and the Anthropic X post went out at 23:01 UTC (e3). That is
  early 1 Dec in IST.
- 1 Dec 2026: follow-up coverage in MIT Technology Review (e8), The Hacker News (e10) and TNW (e12).

**3. Who?**
- **Anthropic.** It says the results were "discovered by an internal research Claude model" and that "the
  formalization was written by AI models" (e1). The X post says "unreleased Claude models" (e3).
- **CIRG.** 21 cryptographers who serve in a personal capacity, listed on cirg.org (e5). They include:
  - Dan Boneh (Stanford);
  - Chris Peikert (Michigan);
  - Vadim Lyubashevsky (IBM Research);
  - Daniele Micciancio (UC San Diego);
  - Vinod Vaikuntanathan (MIT);
  - Nadia Heninger (UC San Diego);
  - Matthew Green (Johns Hopkins).
- **The US government** received drafts (e3).
- **NIST** set the affected standards (e7).

**4. Why does it matter?**
- ML-KEM and ML-DSA are the main US standards meant to protect key exchange and signatures against future quantum
  computers. NIST told administrators to start integrating them "immediately" (e7).
- An attack on their underlying maths, even a theoretical one, shows that "we don't understand the hardness of these
  problems as well as we think we do" (Martin Albrecht, King's College London, in WIRED, e11).
- It also shows frontier AI doing research-level cryptanalysis. Anthropic's earlier HAWK result is listed in e16 as
  context.

**5. What makes it surprising?**
- It is an AI-found *quantum* attack on the encryption designed to survive quantum computers. Yet:
  - the reviewers recommend continuing to adopt that same encryption (e4);
  - the rumours were about RSA, which turned out to be untouched (e12, e15).
- One anonymous reviewer told NPR, "as a theoretical matter this does come as a surprise" (e9).

**6. Technical mechanism?**
- Paper 1's main tool samples discrete Gaussians on the dual of any integral lattice (e2).
- For module lattices of polylogarithmic rank over power-of-two cyclotomic rings, it:
  - approximates SVP, SIVP and CVP within a factor linear in the dimension;
  - solves random search Module-LWE (e2).
- CIRG: "the asymptotic running time is n^poly(k) log(n) ... this is n^O(log n) for fixed rank k" (e4).
- The speedup comes from "exploiting the kind of algebraic structure used in these standards" (e4).
- The key catch (e4) is that the speedup grows with the ring degree n, but ML-KEM and ML-DSA keep n = 256 fixed and
  raise security through the rank k instead.
- For ML-KEM-512, the paper says some sampling instances have rank over Z greater than 2^10400 (e2). A Lean statement
  exists for the scheme families only at thresholds of n ≥ 2^29 or 2^30 (docs/departures.md, e2).
- The paper says: "The Module-SIS parameters of ML-DSA are not treated" (e2).

**7. Which meaningful numbers can be verified?** (exact quotes in the JSON)

| Number | Source |
|---|---|
| 4 papers | e1 |
| 283 / 114 / 95 / 49 pages | e2 |
| 132 main Lean statements; 190 further statements; 63 machine theorems | e1 |
| Main statements per paper: 81 / 24 / 19 / 8 | e1 |
| Lean build "a little over an hour on 12 cores, with 12 GB of memory and 21 GB of disk" | e1 |
| "even (say) 2^1000 quantum operations would be far below its cost for the smallest parameter sets (ML-KEM-512 and ML-DSA-44)" | e4 |
| 21 CIRG members | e5 |
| Results shared on 16 November | e4 |
| NIST standards finalized on 13 August 2024 | e7 |
| n = 256, fixed in the standards | e4 |

**8. Independent evidence?**
- **CIRG statement** (e4): an independent expert group, but it reviewed the work *at Anthropic's invitation*.
  It assessed scope and cost, and it used AI models to help estimate the cost.
- **Independent journalism:**
  - MIT Technology Review (e8) quotes Ali El Kaafarani (PQShield): "not practically feasible in real-world
    parameters."
  - NPR (e9) spoke with three independent researchers (anonymous) and Vinod Vaikuntanathan (MIT, who is also a CIRG
    member).
  - WIRED (e11) quotes Martin Albrecht and Kenn White, from before publication.
  - The Hacker News (e10), TNW (e12) and Quantum Computing Report (e13) report the same scope.
- **Not independent, but checkable:** the Lean proofs. The build was **not** run for this dossier.

**9. Which claims come from the company/researchers?**
- That an AI model discovered the results. Anthropic's account, unaudited; Kobeissi's "entirely discovered by
  prompting Claude" is second-hand (e15).
- That the formalization was written by AI models (e1).
- "We tested whether it could be extended to pose a practical threat to widely-deployed security schemes—it could
  not" (e3).
- "We still believe that ML-KEM and ML-DSA are two of the strongest public key algorithms available" (e3).
- That the three other papers "raise our overall confidence in unstructured lattices" (e3). CIRG broadly agrees (e4).
- Anthropic found "no improvement in classical (non-quantum) attacks on any mainstream lattice cryptosystems" (as
  reported by CIRG, e4). This is a negative result reported by Anthropic.

**10. Limitations remaining**
- The result is asymptotic and theoretical. Nothing runs on real hardware: it needs a large fault-tolerant quantum
  computer, which does not exist (e4, e11).
- There is no journal peer review. CIRG's assessment is labelled "Initial".
- README: whether the Lean statements match the papers "is for the reader to judge; AI readers have compared them
  with the text" (e1). Several departures are listed (e2).
- How much human work went in is not documented. No human authors are named.
- The ML-DSA Module-SIS side is not treated (e2).
- Cost figures disagree in their units across sources: CIRG says quantum *operations*, NPR says *qubits* (see
  section 5).

**11. Next measurable milestone**
- Whether improved versions of the attack cut the *concrete* cost for n = 256 parameter sets. CIRG calls this the
  "key question" (e4).
- Any NIST response. No NIST statement was found on 1 Dec. One outlet's headline implying a NIST comment was not
  verified.
- Independent replication of the Lean build or the Comparator check.
- CIRG asked NIST to "prioritize standardizing additional public-key cryptosystems based on diverse designs" (e4).
  Track whether NIST acts on it, for example HQC or other non-lattice schemes (HQC is mentioned in WIRED, e11).

**12. Why would someone share it?**
- It corrects a viral scare ("AI broke encryption") with a surprising, reassuring twist: the attack exists, but would
  need resources at galactic scale, and the advice is still to switch.
- It also says something new about AI doing real mathematics.

**13. Why follow a technology investigator after watching it?**
- Because the reel shows the method: it separates rumour (RSA broken), company claim (Claude found it), independent
  verdict (CIRG: galactic, keep migrating) and open question (will it improve?). A viewer can't easily get that from
  a headline.

## 4. Claim classification

| Claim | Class |
|---|---|
| Four papers and Lean formalization published 30 Nov 2026 | verified achievement (publication itself; e1, e2, e3) |
| Quasi-polynomial quantum algorithm for module-lattice problems incl. search Module-LWE | research hypothesis → company-reported mathematical result, formally verified by its own Lean proofs, initially assessed by CIRG; not peer reviewed |
| Discovered by an internal Claude model | company-reported achievement |
| Proofs machine-checked in Lean 4 (132 + 190 statements; Comparator; nanoda kernel) | company-reported achievement (checkable, not re-run here) |
| Galactic cost; even 2^1000 quantum operations far below the cost for ML-KEM-512 / ML-DSA-44 | verified (independent CIRG estimate, AI-assisted) |
| Not practical against ML-KEM / ML-DSA parameter sets | verified (CIRG + paper + independent experts) |
| Does not concern RSA | verified (TNW, NPR, WIRED; papers are lattice-only) |
| Attack will likely be improved | speculation / expert forecast (CIRG) |
| Lowers long-term confidence in structured lattices | company assessment (Anthropic) |
| Keep migrating to PQC; highest security level; hybrids; crypto agility | expert recommendation (CIRG, Anthropic, PQShield) |
| A quantum computer large enough to break RSA/ECC | future proposal / speculation (no such machine exists) |

## 5. Not verified, contradictions, blocked hosts

**Not verified**
- Reuters' pre-release report: not opened, seen only via TNW.
- Al Jazeera quotes from Peikert ("perfectly efficient" galaxy-sized computer) and Micciancio: not opened, seen only
  via TNW (e12). A search did not find the Al Jazeera article.
- Kobeissi's X post: not opened.
- Scott Aaronson's blog post (scottaaronson.blog/?p=10405): **HTTP 403**, not read. It is referenced by QCR and THN.
- The a16z Jolt post seen on HN: not opened.
- The Lean build and the Comparator check: not run.
- No NIST statement on the result was found.

**Contradictions and nuances**
- **Qubits vs operations.** NPR says the attack "would require the use of a quantum computer with at least 2^1000
  quantum bits." CIRG's footnote speaks of "2^1000 quantum operations." Use CIRG's wording (operations).
- **"Size of a galaxy" vs "larger than the Earth".** Peikert, via TNW/Al Jazeera, says the size of a galaxy.
  Vaikuntanathan, to NPR, says "quantum computers larger than the Earth or more." Both are informal images. Avoid
  quoting either as a number.
- **Where the "statement" is.** Anthropic has no separate blog page; the statement is the long X post (e3). Its
  "statement" link points to the CIRG page. A web search turned up no anthropic.com or red.anthropic.com lattice
  page. red.anthropic.com/2026/lattices/ returned the blog index, and anthropic.com/research/lattice-cryptography
  returned HTTP 404.
- **"Thought to be unsolvable even by quantum computers"** (Anthropic's wording) describes a belief, not a proof.
- **QCR's "2^840 class-state copies in rank 1,024"** matches the paper (Section 8: "N/2 ≈ 2^840 copies" for
  m = 1024). It is a sub-step count, not the total attack cost.
- **FIPS 205 (SLH-DSA).** It is hash-based, and NIST calls it "a backup method in case ML-DSA proves vulnerable"
  (e7). QCR says hash-based signatures "remain unaffected" (e13). The papers are lattice-only, but neither CIRG nor
  Anthropic explicitly mentions FIPS 205. Say "the new work is about lattices; the hash-based standard isn't its
  target," not "proven safe."
- **FN-DSA (Falcon, NTRU lattices).** The paper also finds the densest rank-one submodule of NTRU lattices for keys
  below √q (e2). Implications for FN-DSA are not assessed by CIRG. Do not make claims about it.

**Blocked or failed hosts**

| Host | Result |
|---|---|
| scottaaronson.blog | 403 |
| fourweekmba.com | 403 |
| api.github.com (repo listing) | 403, session policy; raw.githubusercontent.com used instead |
| anthropic.com/research/lattice-cryptography | 404 |
| anthropic.com/news/lattice-cryptography | 404 |
| cirg.org/members/, cirg.org/about/ | 404; members are listed on the cirg.org homepage instead |
| fxtwitter API | not used (tool permission denied); x.com page used instead |

## Is current encryption secure? (summary for the script)

- **RSA and elliptic-curve (today's web, banking, messaging).** Not affected by this work. They are secure against
  today's computers. They are the systems a future large quantum computer would break "with far fewer quantum
  resources than this new attack requires" (CIRG, e4). PQShield's CEO calls that "the real and immediate quantum
  risk" (e8).
- **ML-KEM and ML-DSA (the post-quantum replacements).** No practical threat at standard sizes (e4, e8, e10).
  Long-term confidence in structured lattices is reduced (Anthropic, e3). Use the highest security level, hybrids and
  crypto agility (e4).
- **Unstructured lattices.** CIRG calls the findings "meaningful evidence in support of the post-quantum security of
  mainstream unstructured-lattice systems" (e4).
