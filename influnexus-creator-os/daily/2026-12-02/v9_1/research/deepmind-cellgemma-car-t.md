# CellGemma: an open AI model that found drugs letting CAR T cells kill "invisible" thyroid cancer cells (in the lab)

## Freshness
- In-window development: Google blog post "CellGemma" dated **2026-12-01** and technical report PDF dated 2026-12-01; HN submission 2026-12-01T17:06Z; The Deep View 2026-12-01T17:00Z ("On Tuesday, the AI lab unveiled CellGemma"). Exact blog time not printed (date only) - first external pickup 17:00Z, inside the window.

## The 12 questions
1. What happened: Google DeepMind released CellGemma, an open (Apache 2.0) model that predicts how human cells' gene activity changes under drugs, gene edits and immune signals, and used it with University of Pennsylvania labs to find drugs that made resistant thyroid cancer cells killable by GPNMB CAR T cells - in cell culture.
2. When: 1 Dec 2026.
3. Who: Google DeepMind, Google Research, University of Pennsylvania (incl. CAR T pioneer Carl H. June; joint supervision Daniel J. Baker and Shekoofeh Azizi), University of Michigan.
4. Why it matters: CAR T works in blood cancers but struggles in solid tumours partly because tumour cells show too little target antigen; virtual screens could prioritise which of thousands of drugs to test.
5. Surprising: Many cell foundation models fail to beat a simple population average; CellGemma is the only broad-coverage method in the study to beat it. Runs on one workstation GPU.
6. Mechanism: genes as ~20,000 dedicated tokens forming a "cell sentence"; predicts only deviations from the average response; reads drug molecular structure and protein networks. Over a million virtual simulations across ~20,000 genes and 15,000 compounds; five compounds chosen for lab tests.
7. Numbers: 564 million single-cell profiles, 500 billion tokens; 15,905 perturbations, 235 cell lines, 20 lineages; 49% vs 33% (baseline) vs 31% (best published model) of achievable signal over 32 held-out settings; 15,000-drug screen; 3 thyroid cell lines.
8. Independent evidence: none independent - The Deep View relays Google. Report co-authored by UPenn (academic partner, not independent). Not peer reviewed.
9. Company claims: "a finding verified in the lab"; "nearly 50% more true biological signal than a simple statistical average".
10. Limitations: HEALTHCARE STAGE = preclinical, in vitro cell lines only (B-CPAP, IHH-4, TPC-1); effects varied across cell lines (NVP-BHG712 enhanced killing in 2 of 3); no animal or human data; benchmarks chosen by authors; not peer reviewed.
11. Next milestone: partner research teams, independent replication, animal studies; peer-reviewed publication.
12. Why share: An AI that "rehearses" a million experiments so scientists run five; protagonist Carl June's CAR T legacy; must not be framed as a cancer cure.

## Classification
Release: verified (primary). Benchmarks: researcher-reported. Lab result: lab demo (in vitro, preclinical). Clinical benefit: speculation - do not claim.

## NOT verified
Exact publication time; independent replication; Hugging Face page returned HTTP 200 but contents not reviewed.
