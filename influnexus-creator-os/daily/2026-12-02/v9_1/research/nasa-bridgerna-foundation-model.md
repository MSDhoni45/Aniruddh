# NASA open-sources BridgeRNA, an AI model trained partly on space-biology data to read gene activity

## Freshness
- In-window development: NASA Science release "NASA Launches Foundation Model to Support Medical Research", published 2026-12-01T15:00:48-05:00 (20:00Z). Hugging Face model (nasa-compbio) lastModified 2026-12-01T07:23:30Z. Both inside the window.

## 12 questions
1. What happened: NASA released BridgeRNA, an open-source foundation model for bulk RNA (gene-expression) data, on Hugging Face and GitHub (N1).
2. When: 1 Dec 2026.
3. Who: NASA Ames (creator Walter Alvarado), Office of the Chief Science Data Officer (Matt McClure).
4. Why it matters: lets researchers translate mouse spaceflight findings to humans and test drug sensitivity/survival predictions, freely.
5. Surprising: trained partly on ISS/spaceflight experiments; keeps ~0.90 correlation with 70% of data hidden (N2, N4).
6. Mechanism: 45.6 M-parameter transformer, 15,165 genes, masked-gene training on ~640,000 human and mouse samples (N5).
7. Numbers: ~0.90 correlation at 70% masked (N2); 21/32 cancer types better than at least one comparator, 8 better than both (N3); 45,593,601 parameters (N5).
8. Independent evidence: none yet — model card and NASA release are both NASA's own (Tier 1). No independent replication.
9. Claims: may help identify new therapies (McClure) — speculation.
10. Limitations: manuscript in preparation (N7); research use only, not clinical (N6); comparison models unnamed.
11. Next milestone: peer-reviewed paper; AVATAR organ-chip spaceflight investigation use.
12. Why share: space research feeding back into cancer research on Earth.

## Claim classification
Release = verified (deployment of open-source software). Benchmarks = self-reported lab results. Healthcare stage: LAB / research tool; no trial, no approval, no patient outcomes.

## NOT verified
Any benchmark independently; clinical usefulness.
