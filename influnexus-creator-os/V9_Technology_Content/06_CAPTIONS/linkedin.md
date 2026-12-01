# LinkedIn captions

## REEL 1: Anthropic's Claude-discovered quantum attack on structured lattices behind post-quantum encryption

On 30 November, Anthropic published four papers, which it says were discovered by an internal Claude model, describing a quantum algorithm against module-lattice problems, the structured lattices beneath ML-KEM (FIPS 203) and ML-DSA (FIPS 204). The Cryptography Incident Review Group's initial assessment calls the cost galactic: even 2^1000 quantum operations would fall far short for the smallest parameter sets. Its guidance is unchanged: continue the post-quantum transition, prefer higher security levels and hybrids, and design for crypto-agility. The signal for security leaders is about long-term confidence in structured lattices, not an emergency.

## REEL 2: Google's Gemini-found proof of Hadwiger's covering (illumination) conjecture in three dimensions

A preprint by Dror Aiger, Sariel Har-Peled and Goran Žužić (arXiv:2611.32334) claims a proof of Hadwiger's covering conjecture in three dimensions: every convex body can be covered by eight smaller copies of itself, improving the previous proven bound of fourteen (Prymak, 2023). The paper states that an experimental Google harness on Gemini 4 Carbon discovered the proof with minimal human steering, and that a Lean 4 formalization accompanies it. The engineering lesson is about verification: a machine-checked proof plus human review is what turns an AI output into a result. Peer review and independent rebuilding of the Lean proof are the next milestones.

## REEL 3: India versus China through DeepSeek's engineering: the $5.6M footnote and the research gap

DeepSeek-V3's widely quoted $5.576M is, in DeepSeek's own words, the cost of the official training run only, 2.788M H800 GPU hours at an assumed $2/hour, excluding prior research and ablations. The efficiency is real: a mixture-of-experts design activates 37B of 671B parameters per token. For India the lesson is not chips. IndiaAI has made 38,000+ GPUs available at ₹65/hour, but ThePrint reports researchers, students and fellows received about 0.8% of the compute subsidy so far. And China's R&D intensity (2.65% of GDP in 2023) is over three times India's (0.84% in FY2023-24). Compute is necessary; funded research teams are what turn it into a DeepSeek.

## REEL 4: Samsung's first in-house humanoid (reported) and the industrial reliability bar

Reliability compounds. At 99% success per action, a 100-action workflow completes on the first attempt only about 37% of the time; at 99.99%, about 99%. That is why Kris Hauser, who heads Samsung's robotics lab, told the Samsung AI Forum in September that production lines need at least 99.99% task success, adding that success and failure come down to millimeters. Samsung has reportedly shown its board its first in-house humanoid, aimed at precision factory work, ahead of a reported CES 2027 debut; Samsung has not commented. For anyone evaluating humanoids for operations: ask for per-task success rates, mean time between failures and intervention counts, not demo videos.

## REEL 5: Koppar's AI-designed LTE modem board: passed every check, still had twelve problems

Koppar's LTE modem board is a useful case study in AI-assisted hardware. From a one-page spec, its AI selected parts and laid out a four-layer board around a Quectel EC25 module. The first revision passed KiCad design-rule checks with zero errors, yet a datasheet review found twelve issues, including 35-ohm antenna feeds where 50 ohms was specified and a SIM slot facing into the board. All twelve were fixed and the copper redrawn by hand; one of two assembled boards registers on 4G and makes calls (voice falls back to 3G). Rule checks prove a design is legal, not that it is good: the next frontier is automating the engineering review itself.

