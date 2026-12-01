# Reel 04: Samsung's humanoid and the 99.99% reliability bar (research dossier)

Researched 1 Dec 2026 (IST). Evidence ids refer to `reel_04_samsung.evidence.json`. In the earlier session these sources were
search-index only. This time most of them were **opened directly** (see section 5 for the ones that stayed blocked).

## 1. Premise check
**Mostly accurate, with corrections:**
- The board demo is **reported, not confirmed**. Reuters (one person familiar), Yonhap/Korea Times ("industry officials") and
  Money Today ("industry sources") each report it from their own sources. Samsung **declined to comment**, as TNW and
  TechRepublic both say (e1, e6). No Samsung Newsroom post on the humanoid or CES 2027 exists on the Korean CES 2027 tag
  page (checked 1 Dec).
- The demo date of **26 Nov 2026 is now corroborated**: Money Today names "Nov. 26", Korea Times says "Thursday" and
  TechRepublic gives "Nov. 26" (e2, e3, e6). Before, the date was inferred.
- The **99.99% bar is solid**: two Korean outlets were opened, both covering the same 30 Sep 2026 talk (e7, e8). But the
  "99% would be laughed at" wording is **contested**. Money Today's paraphrase and TNW's quote say **99%**; Herald's translated
  quote says **"80 percent"** (e7 vs e8/e9). The safest script line is: "Samsung's robotics lab head says production lines need
  at least 99.99 percent success." The line "99 percent is not enough" is supported by Money Today and TNW, but treat it as
  MEDIUM.
- The 99.99% figure is an **engineering target / customer requirement** stated by Hauser. It is not a property of the
  prototype (TechRepublic says so explicitly, e6).
- "First humanoid" means **first in-house** humanoid. Samsung already consolidates Rainbow Robotics (35%), which builds
  humanoids and dual-arm robots (e14).

## 2. X/Twitter discovery
`https://x.com/search?q=samsung%20humanoid` returned HTTP 200, but only the JavaScript shell ("X - The Everything App"), with
no posts. **Not accessible. No posts, metrics or trending status observed (UNKNOWN).**

## 3. The 13 research questions
1. **What happened?** Samsung's RX unit reportedly demonstrated an in-house humanoid prototype to the board. The robot
   showed full-body control and picking up and manipulating objects with its arms and hands. A public reveal at CES 2027 is
   reportedly planned (e1, e2, e3).
2. **When?** The board demo was on 26 Nov 2026 and lasted about 90 minutes (90 min is Money Today only, e3). Reports
   appeared on 29-30 Nov. CES 2027 runs 6-9 Jan 2027 (e2). The reliability talk was at Samsung AI Forum 2026, Seoul,
   Wed 30 Sep 2026 (e7). The RX unit was created on 21 Jul 2026 (e16). The Rainbow stake was raised on 31 Dec 2024 (e14).
   The AI-factory plan was announced on 1 Mar 2026 (e13).
3. **Who?**
   - Roh Tae-moon (TM Roh): co-CEO and DX head, also heads RX (e3, e16).
   - CTO Yoon Jang-hyun attended (e3).
   - Directors at the demo included robotics expert Cho Hye-kyung, former president of the Korea Robotics Society (e3).
   - Kris Hauser: head of the Robotics Lab in RX, UIUC professor who directs the Intelligent Motion Lab (e7, e11). Some
     outlets spell his name "Chris".
   - Lee Dong-kun: Robotics Strategy, ex-Hyundai/Boston Dynamics (e16).
   - Profs. Kim Ui-kyum (dexterous hands) and Kim Hyoun-jin (e16).
   - Dr. Jun-Ho Oh: Rainbow co-founder and head of the Future Robotics Office (e14).
4. **Why it matters.** Samsung has said publicly that it will put humanoids on its own lines as part of "AI-Driven
   Factories" by 2030 (e13). It has more than 100 factories and more than 100 product lines to test them in (e10).
5. **Surprising.** Samsung's own lab head undercuts the hype. He said success "comes down to millimeters", that opening a
   bottle cap is still hard (e10), that 99.99% is the bar, and that today's robot AI is "equivalent to autonomous driving
   10 years ago" (e8). He also called today's humanoids "the most expensive workers on Earth" (e8).
6. **Mechanism.**
   - Hands are reportedly built with the precision machining used for foldable-phone hinges (e2, e3, e4).
   - The actuation design is contested. Money Today reports actuators directly at each finger joint (e4). Korea Times cites
     a patent application for palm actuators with tendons and pulleys (e12).
   - Training reportedly combines imitation of human motion with simulation training (e4).
   - Reliability maths: per-step success rates multiply (e18).
7. **Verifiable numbers (exact quotes in the JSON):**
   - 99.99% production-line bar (e7, e8).
   - 0.99^100 = 36.6%, 0.999^100 = 90.5%, 0.9999^100 = 99.0% (e18; recomputed).
   - About 100 misses per 10,000 attempts at 99% vs about 1 at 99.99% (e6).
   - Hardware about $100,000, NRE about $100,000, operations about $20,000 a year, against human wages of $4,000-40,000 a year
     (e8; Herald gives the $4k-40k range too).
   - Rainbow stake 14.7% to 35%, KRW 86.8bn and KRW 267bn (e14, e15).
   - Demo about 90 minutes (e3, single source).
8. **Independent evidence.** Reuters, Yonhap/Korea Times and Money Today separately report the demo and the CES plan. Herald
   and Money Today separately report the 99.99% talk. Nothing about the robot's performance has been measured independently.
9. **Company or researcher origin.** The 2030 plan and the Rainbow and FRO details come from Samsung Newsroom (e13, e14).
   The 99.99% bar, the cost figures and "quality before generality" are Hauser's own statements. All prototype capabilities
   are second-hand reports of a closed-door demo.
10. **Limitations.** No name, specifications, success rate, cycle time, price or deployment date has been published. Samsung
    has not confirmed the robot or CES. The hand design is contested (e4 vs e12). Ballie, an earlier Samsung robot shown at
    CES, was later reported shelved (e5, e19).
11. **Next milestone.** A possible CES 2027 reveal (6-9 Jan). After that come any published task success rates, line-speed
    figures, and a pilot at Samsung's Gumi pilot line or data factory (e3).
12. **Why share?** One simple number, 99.99, explains why a slick robot video is not a factory-ready robot.
13. **Why follow?** The creator gives a repeatable test for robot hype: ask for attempts, successes and recoveries, not
    just a demo (TechRepublic's checklist, e6).

## 4. Claim classification
- **Verified achievement (official):** Rainbow stake raised to 35%; Future Robotics Office set up under Dr. Oh (e14). RX unit
  created (e16; reported, no Samsung release found).
- **Future proposal (official):** AI-Driven Factories by 2030 with humanoids (e13). CES 2027 reveal (reported only).
- **Prototype (reported):** the board demo and its capabilities (e1-e4). The 24-hour bipedal test robot (e17).
- **Engineering target:** 99.99% task success for production lines (e7-e9).
- **Research hypothesis:** tendon-driven hand patent (e12); compounding-error illustration (e18).
- **Speculation:** whether the CES robot will match the factory bar; Ballie-style cancellation risk (e19).
- **Commercial deployment:** none for a Samsung humanoid.

## 5. Not verified, contradictions, blocked hosts
**Contradictions:**
- **80% vs 99%:** Herald's translated quote says 80%. Money Today and TNW say 99%.
- **Finger actuation:** Money Today says per-joint actuators. Korea Times says palm actuators with tendons.
- **RX founding date:** Money Today 30 Sep says "July last year". All other sources say July 2026, so it is likely a
  translation error.
- **Rainbow deal year:** Android Authority says "partially acquired in 2025". The deal was announced on 31 Dec 2024, with
  completion expected Feb 2025.
- **TechCrunch typo:** the body says "$181 billion"; the headline says $181M.
- **Roh's title:** called "co-CEO" by TNW/Korea Times and "CEO" by others.
- **Money Today's tone:** its 29 Nov article states the CES reveal as fact ("will unveil"), while Samsung itself declined to
  comment.

**Not verified:**
- The Reuters original and the Bloomberg 30 Nov story were seen only through TNW, Engadget and TechRepublic relays.
- The 90-minute length and the attendee list (single source).
- The flexible display.
- The 24-hour test robot.
- Whether the CES robot is the same robot shown to the board.
- The exact English wording of Hauser's quote (the talk video was not watched).

**Blocked hosts:**
- bloomberg.com: HTTP 403
- investing.com (Reuters copy): HTTP 403 with curl; WebFetch DNS ENOTFOUND
- reuters.com: HTTP 401
- qz.com: HTTP 403; WebFetch ENOTFOUND
- news.samsung.com search (`?s=`): HTTP 403. The newsroom article pages opened.
- sammyfans.com: HTTP 403 (Cloudflare)
- x.com: JavaScript shell only
- Yonhap English search: no matching result
- Web-archive lookups were not attempted (denied by permission policy)

**Since 30 Nov:** nothing new found on 1 Dec 2026. There is no Samsung confirmation and no new outlet report beyond the
29-30 Nov wave.
