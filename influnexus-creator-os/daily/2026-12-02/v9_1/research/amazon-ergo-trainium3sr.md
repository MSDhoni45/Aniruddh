# Amazon's open-weights Ergo and the SRAM chip that runs it at 2,200 tokens a second

## Freshness
- In-window development: aboutamazon.com/amazon-ergo, article:published_time **2026-12-01T17:45:05Z**; AWS What's New "Amazon Ergo ... now available on Amazon Bedrock" pubDate 16:00 GMT 1 Dec; re:Invent keynote (Tuesday 1 Dec).
- Independent: Wired 2026-12-01T17:35Z; The Register 2026-12-02T00:19Z (Ergo) and 2026-12-01T23:43Z (Trainium4/Trainium3SR).

## The 12 questions
1. What happened: Amazon released Ergo, a 1.1-trillion-parameter open-weights mixture-of-experts model (55B active per token), and unveiled Trainium3SR, pairing Trainium3 with an SRAM-based decode chip.
2. When: 1 Dec 2026 at AWS re:Invent.
3. Who: Amazon / AWS; Peter DeSantis (leads Amazon's AI model and chip efforts); Matt Garman (AWS CEO).
4. Why it matters: A US company putting a frontier-class open model into a space dominated by Chinese labs (Moonshot, DeepSeek, Alibaba, Z.ai), co-designed with its own chips to reduce reliance on Nvidia.
5. Surprising: Ergo reaches 2,200 output tokens/s on Trainium3SR, nearly 5x its standard 400+ tokens/s; infrastructure built from scratch in 11 months (company).
6. Mechanism: Mixture of experts - each token uses only 55B of 1.1T parameters. Token generation (decode) is memory-bandwidth bound; an SRAM-heavy chip with no HBM handles decode (like Groq LPUs / Cerebras).
7. Numbers: 1.1T / 55B; 400+ and 2,200 tokens/s; $1 / $3 per million input/output tokens; 11 months; 96% goodput; Trainium4 claimed 10x FP4 compute, H2 2027.
8. Independent evidence: Wired and The Register opened. The Register reports Artificial Analysis Intelligence Index: Ergo 38 vs Kimi K3.1 Pro 47 (independent third party, secondary report) - a counterweight to Amazon's "first or second" claims.
9. Company claims: "most capable open-weight model on day one" (DeSantis to Wired); outperforms previous-generation GPT-5.5 and Opus 4.8 on Amazon's held-out tasks; no distillation.
10. Limitations: benchmarks mostly Amazon-run; Trainium3SR in limited preview, pricing TBA; licence requires >$20M-revenue model-hosting providers to get a separate agreement; independent index places it behind Kimi.
11. Next milestone: Trainium3SR turbo pricing; Trainium4 in H2 2027; independent leaderboard results.
12. Why share: Speed race story (model + chip co-design) and US-vs-China open-model competition. Note: this is a model launch - use only if the pool lacks a stronger non-launch story.

## Classification
Release: verified (primary). Speeds/benchmarks: company-reported. Independent index: third-party via secondary source. Trainium4: target.

## NOT verified
Artificial Analysis page not opened directly; 2,200 tokens/s not independently measured; licence text not opened. Axios (403) not opened.
