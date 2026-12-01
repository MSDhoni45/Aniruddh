# Reel 05: Koppar and AI-designed electronic hardware (research dossier)

Researched 1 Dec 2026 (IST). Evidence ids (k1...) refer to `reel_05_koppar.evidence.json`.

**Disclosure.**
- The researcher is Claude, built by Anthropic.
- Koppar's design review was done with Claude Code (k4), and the RealPCB benchmark includes Anthropic models (k10).
- Neither fact changes the evidence, but the creator should know about them.

**Earlier work.**
- `library/inbox/koppar-ai-designed-hardware.json` was used only as a list of leads.
- Every page below was re-opened today and every quote copied again.
- Two corrections and two new facts came out of this pass: see "New since the earlier session" at the end.

---

## 1. Premise check

**Premise:** an AI designed a cellular (LTE) modem; it "passed every check and still had twelve problems."

**Verdict: mostly accurate as Koppar's own account, with four important corrections.**

1. **It is not an AI-designed *modem*; it is an AI-designed *carrier board* for one.**
   - The LTE radio, baseband and RF chain are a pre-certified Quectel EC25-EUX module that was bought in.
   - Koppar's AI designed the 4-layer USB-C board around that module: hub, buck converter, RP2040 audio bridge,
     SIM socket and antenna feeds (k1, k2).
   - Hacker News commenters made exactly this point (k12): "This isn't a LTE modem; the LTE modem is the Quectel
     EC25-EUX."
2. **"Every check" means every check *Koppar* runs, not every engineering check.**
   - Koppar's checks were: KiCad DRC 0 errors, 0 unconnected, all 71 nets connected (k3).
   - The headline is Koppar's own blog title (k3).
3. **"Twelve" is Koppar's count, and it is defensible but incomplete.**
   - REVIEW.md's "What we changed" table has exactly 12 rows (k4).
   - But the review *also* found parts-list and assembly-file errors that are not among the 12 (k5):
     - wrong inductor value;
     - a capacitor that did not fit its footprint;
     - wrong crystal load capacitance;
     - wrong rotations for the SIM socket and antenna connectors;
     - stale IPC-2581/ODB++ fab files.
   - Four more items are still open (k6).
   - **Two of the 12 "problems" were not AI mistakes.** "No test points" and "no way to recover a bricked RP2040"
     follow the spec, which says "Do not add a separate programming connector, test points, or BOOTSEL controls"
     (k7). Koppar admits the spec "should have asked" (k8).
   - **One of the 12 broke the spec outright.** The spec asked for "50 Ω grounded coplanar-waveguide traces"; the AI
     drew 35 Ω (k4, k7). So the automated checks did not verify that the board met its own spec.
4. **The board that works is not the board the AI drew.**
   - All 12 fixes were applied, and "the copper was redrawn by hand. That is the board that works" (k8).
   - The working result is AI draft + AI-assisted review + human correction. That is assisted engineering, not
     autonomous design.

**Corrected angle:** "An AI designed a circuit board that passed every automatic check, and still had a dozen
real-world mistakes (an antenna line at the wrong impedance, a SIM slot facing into the board). After a review and a
hand redraw, it works: it registers on 4G, sends texts and makes calls. The checks said 'done'. The datasheets said
'not yet'."

## 2. X/Twitter discovery

- **Opened: @koppar_ai on X** (x.com/koppar_ai profile page fetched; post data read from the page and the public
  syndication endpoint).
  - Post 2126683125099151602, 2026-11-28 14:22 UTC: "Last month, @hackernews doubted our AI-designed LTE modem would
    ever be built, or work. It's built. It registers on 4G, sends texts and makes calls over one USB-C cable. And the
    RealPCB benchmark now grades AI agents against its layout. 5 of 6 frontier models fell short."
  - Observed: 3 likes, 2 replies. **Tiny X reach. This is not trending.**
  - No follower count could be extracted.
- **Founder account @abijahkaj** (named by RuntimeWire, k11): not opened on X.
- **x.com search:** not checked (it redirects to login).
- **Hacker News**, observed via the HN Firebase and Algolia APIs on 1 Dec; both threads read in full (k12):

  | Item | Date | Points | Comments |
  |---|---|---|---|
  | Show HN, item 50317331 | 31 Oct 2026 | 62 | 44 |
  | Bring-up post, item 50677822 | 28 Nov 2026 | 48 | 41 |

  - The founder says in the thread that some of his comments and the 28 Nov post were [flagged].

## 3. The 13 research questions

**1. What actually happened?**
Koppar, a startup, makes an AI PCB-design tool that goes from a plain-English description to a schematic, routed board,
bill of materials and Gerbers (k9).

- **The design.** From a 26-line spec of about 1,004 words (k7; Koppar calls it "a one-page spec"), it designed
  rev A of a 4-layer, 85 × 65 mm USB-C LTE modem board (k1, k2). The board carries:
  - a Quectel EC25-EUX;
  - an RP2040 as a USB sound card;
  - a USB hub;
  - a 3.8 V buck converter.
- **The checks.** Rev A passed KiCad DRC with 0 errors and 0 unconnected items, and connectivity on all 71 nets (k3).
- **The review.** A one-to-two-hour review found 12 problems (k3, k4). Claude Code, connected to Koppar over MCP,
  read the design against the datasheets, and a 3D look caught the SIM socket.
- **The fix.** Rev B fixed them, with the copper redrawn by hand, and was ordered on 31 Oct (k3, k8).
- **The build.** Rev B was built by JLCPCB with the module hand-soldered. Board 2 now registers on 4G, sends and
  receives texts, and places and answers calls (k8, k2).

**2. When?**

| Date | Event |
|---|---|
| 17 Oct 2026 | Koppar's first blog post (k9) |
| 31 Oct | Show HN (k12); rev B ordered (k3); RuntimeWire story, published 01:20 UTC on 1 Nov (k11) |
| 29 Oct - 6 Nov | Changes made to Koppar's own tool (k3) |
| 6 Nov | Design-review blog post (k3) |
| 10-11 Nov | Bench tests without the module (k8, k5) |
| Up to 22 Nov | Tests with the module fitted (k8) |
| 22-23 Nov | RealPCB runs on the 53 private boards (k10) |
| 27 Nov | Grok 4.7 RealPCB run (k10) |
| 28 Nov | Bring-up blog post (k8) and HN post (k12) |
| 30 Nov | Gemini 4 Carbon RealPCB run (k10) |

**3. Who?**
- **Koppar** (koppar.ai). Founder Abijah Kajabika, named by RuntimeWire (k11); HN account abijahkaj.
- **JLCPCB** made the boards.
- **Esuna Labs** runs the RealPCB benchmark (k10).
- **Not found in any opened source:** funding, team size, location. The site has an EN/FR switch, and the test SIM
  was on SFR, a French carrier (k2). That suggests France or the EU but does not confirm it.

**4. Why does it matter?**
- It is a public, end-to-end, fully documented test of "describe a circuit, get a working board", with the failures
  published.
- It shows where automated checks stop: DRC proves a board is legal and connected, not that it is *good* (k3).

**5. What makes it surprising?**
- A board with zero DRC errors still had:
  - a SIM slot no card could enter;
  - a buck inductor 60 mm from its regulator;
  - antenna feeds at 35 Ω instead of 50 Ω (k4).
- And after fixes it really does make phone calls (k8).

**6. Technical mechanism?**
- **Pipeline:**
  - Koppar picks real library parts checked against distributor stock.
  - It generates a schematic, then places and routes with its own trained graph-based routing model and legalizer
    (the founder's description, k12).
  - It runs KiCad DRC and connectivity checks.
  - It releases Gerbers only at zero DRC errors (k9).
- **The homepage describes the agent mode** as: "Your model does the thinking; Koppar does the lookups, the gates,
  place and route, DRC, BOM and fab files" (k9).
  - Which LLM wrote the modem's schematic is **not stated**.
- **Validation used:**
  - KiCad DRC;
  - connectivity checks;
  - electrical rules on the schematic (ERC), which the homepage lists among Koppar's checks (k9). The modem post
    names only DRC and connectivity;
  - then a manual, datasheet-driven review aided by Claude Code over MCP, plus a 3D view (k3).

**7. Which meaningful numbers can be verified?** (exact quotes in the JSON; all are company-reported unless noted)

*Design and checks*
- 4 layers; 85 × 65 mm (k1).
- DRC: 0 errors, 0 unconnected; 71 nets (k3).
- 12 review findings (k4).

*The main findings*
- Antenna feeds: 0.33 mm wide, about 35 Ω, changed to 0.20 mm at 49.3 Ω.
- Inductor: about 60 mm from the buck, moved to 4.1 mm.
- VBAT track: 1.37 mm where Quectel's guide asks for 2 mm.
- Vias in SMD pads: 90.
- Track segments: 1427 → 1125 after the redraw (all k4).

*Bench results*
- USB hub enumerates at 480 Mb/s.
- Buck output: 3.90 V with no load; 3.81 V under load.
- Registers on 4G, bands 3 and 20 (k8, k2).

*RealPCB*
- Reference figures: 271 vias, 4.1 mm buck-to-inductor; 123 parts (115 free) (k10, independent).
- Pass/fail on this board: 2 of 7 models passed in Esuna's data, Fable 5.2 and Gemini 4 Carbon (k10, independent).
  Koppar's 28 Nov post said "Five of the six" failed, before Gemini ran.

**8. Independent evidence?**
- **Esuna Labs RealPCB** (k10): an independent benchmark repo and page.
  - It lists the board (4 layers, 123 parts) and grades agents against Koppar's rev B layout.
  - Its per-board data confirm the run results.
  - It does *not* confirm who drew the layout, and the rev B layout it uses was redrawn by hand.
- **RuntimeWire** (k11): independent journalism, but it sources the founder. The body is paywalled; only the headline,
  standfirst, lede and correction were read.
- **HN commenters:** independent but informal critique (k12).
- **TechNewsReel** (k13): only rewrites Koppar's blog, so it counts as a copy.
- **No hands-on independent test** of the board was found.
- **No IEEE Spectrum or Hackaday coverage** turned up in search.

**9. Which claims originate from the company?**
All of these are company claims:
- that the AI designed rev A from the spec;
- the 12 findings;
- all bring-up results (4G, texts, calls);
- the changes to Koppar's tool, including the from-scratch re-route on 6 Nov with 0 DRC errors, and the trace
  "bends per 10 mm 6.3 → 3.7" (k3);
- "Nobody touched the copper" for the homepage example boards (k9).

**10. Limitations remaining**
- **Boards:** only one of two built boards works. Board 1's module does not show on USB and needs reflowing (k8, k2).
  The modules were hand-soldered.
- **Calls:** they fall back to 3G with VoLTE off (k8), and VoLTE depends on module firmware and the carrier (k6).
- **Missing pads:** the first-order boards lack the recovery pads added in review (k8).
- **Still open:**
  - 4 review items (k6);
  - a rev C list: buttons, signed firmware, a UART fallback (k14).
- **Not done:** no EMC or regulatory compliance testing was reported (HN: "Now get it through compliance", k12).
- **Impedance figures:** closed-form estimates that the company itself says to confirm with the fab (k4).
- **Self-graded:** whether the AI could produce a *working* board without human correction is untested. The
  autonomous re-route of 6 Nov was never built.

**11. Next measurable milestone**
- Rev C: buttons, signed firmware, module placed by the assembler (k14).
- A built board from Koppar's *autonomous* layout with no hand redraw. Not announced.
- More RealPCB runs.
- Independent replication: anyone can order the open-hardware files (CERN-OHL-P-2.0) (k2).

**12. Why would someone share it?**
- It is a vivid, relatable gap between "the computer says it's fine" and reality: a SIM slot facing the wrong way on
  a board that passed every check.
- And it has a happy ending: the phone call works.

**13. Why follow a technology investigator after watching it?**
- Because the reel shows how to read AI claims. It sets "designed by AI" against what the AI actually did, what
  humans fixed, and what still isn't proven (compliance, autonomy).

## 4. Claim classification

| Claim | Class |
|---|---|
| Koppar's AI designed rev A (schematic, parts, placement, routing) from a spec | company-reported achievement |
| Rev A passed Koppar's checks (DRC 0, 71/71 nets) | company-reported achievement |
| Review found 12 problems (35 Ω feeds, SIM socket, inductor 60 mm, VBAT 1.37 mm, 90 vias in pads...) | company-reported achievement (documented in public files; the board files are inspectable) |
| Rev B (12 fixes, copper redrawn by hand) built; board 2 registers on 4G, texts, calls | prototype / laboratory demonstration (self-reported) |
| Board used as the RealPCB reference; on it 2 of 7 frontier models passed | verified achievement (independent benchmark data) |
| Koppar tool improvements (rules reach every net; re-route 6 Nov with 0 DRC) | company-reported achievement |
| Koppar sells the tool (first 3 designs free, €249 per pack of 10 boards) | commercial deployment |
| Rev C: buttons, signed firmware, module placed by the assembler | future proposal |
| AI will handle high-speed / DDR boards | speculation (the founder: "way harder to automate than I initially thought", k12) |

## 5. Not verified, contradictions, blocked hosts

**Not verified**
- Funding, team, location, and the founder's background.
- Chaos Agents newsletter (2 Nov): listed in Koppar's "Press" section, not opened.
- Koppar's benchmarks page (koppar.ai/benchmarks): not opened.
- The body of the RuntimeWire articles: paywalled. Only the headline, standfirst, lede and correction were read.
- Whether the copper of rev A was 100% machine-made: Koppar's own account only.
- Which underlying model(s) generated the schematic: not stated.

**Contradictions and nuances**
1. **Which board works.**
   - The blog and README say board 2 works and board 1's module "doesn't show up on USB" (k8, k2).
   - REV-C.md says "board 1's module didn't start at all ... and board 2's started but never showed up on USB (pins 69
     to 71)" (k14).
   - REV-C likely describes the state before rework, but the files disagree on which board had which fault.
   - Say "one of the two boards works", not "both".
2. **"Five of six models fell short."**
   - True on 28 Nov.
   - Esuna's page now shows a 7th model, Gemini 4 Carbon (run 30 Nov), passing on this board.
   - Current tally: 2 of 7 passed (k10).
3. **"AI agents are graded against its layout"** (Koppar's X post and blog).
   - The reference layout is rev B, whose copper "was redrawn by hand" (k8).
   - So the benchmark compares models to a human-redrawn layout, not to raw Koppar output.
   - Koppar's line "they started from the parts and their connections. Koppar started from a one-page spec" leaves
     that out.
4. **"One-page spec."** spec.txt is 26 lines but about 1,004 words of dense engineering requirements. It also ends
   with a human-answered "pre-flight questions" section (a flash-part substitution, k7). It is a detailed engineering
   brief, not a casual prompt.
5. **"Twelve problems."** See premise check 3: 12 listed fixes, plus parts-list and assembly-file errors outside the
   12, plus 4 open items. Two of the 12 were spec choices.
6. **TechNewsReel's framing.** It says the 12 errors were found by "a human review." The review used Claude Code over
   MCP plus human inspection (k3, k11).

**Blocked or failed hosts**

| Host | Result |
|---|---|
| github.com/Koppar-AI/koppar-lte-modem (HTML) | 403, session policy |
| api.github.com (commit history) | 403, session policy |

All repo files were read via raw.githubusercontent.com.

## New since the earlier session (1 Dec 2026)

1. The founder's name, Abijah Kajabika, is now confirmed on an opened page (RuntimeWire standfirst and lede, k11).
   Earlier it came from the search index only.
2. Esuna's per-board data adds Gemini 4 Carbon (30 Nov), which **passed** on the LTE modem board. The tally is now
   2 of 7, not "1 of 6".
3. Spec finding: test points and BOOTSEL were excluded *by the spec*. Two of the "12 problems" are spec choices, and
   one (35 Ω) violated an explicit spec requirement.
4. The internal contradiction about board 1 and board 2 in REV-C.md.
5. RuntimeWire published a follow-up on 28 Nov: "Koppar's AI-designed LTE modem registers on 4G and makes calls from a
   Mac". It is still founder-sourced.
