# AWS Greenlight: turning plain-English rules into math that AI agents cannot break

## Freshness
- In-window development: AWS "What's New" post "AWS Greenlight (Preview)", RSS pubDate **Tue, 01 Dec 2026 08:00:00 GMT** (inside window), announced at re:Invent.
- Independent reporting: IEEE Spectrum (Edd Gent), published 2026-12-01T16:30Z; The Register, 2026-12-01T16:30Z.

## The 12 questions
1. What happened: AWS released a preview of Greenlight, an automated-reasoning service that converts natural-language rules into formal policies and checks every action an AI agent tries before it runs.
2. When: 1 Dec 2026 (preview).
3. Who: AWS; quoted Cami Novelli-Killeen (director, neurosymbolic AI) and Marc Brooker (VP, distinguished engineer). Independent expert: André Platzer (KIT); analyst at Moor Insights & Strategy.
4. Why it matters: Agents are probabilistic; today's guardrails are often another LLM judging the first, or a human clicking "approve" (allow fatigue). Greenlight swaps that for deterministic, provable checks.
5. Surprising: Translating natural language into formal logic was "almost intractable" five years ago, now "very, very tractable" (Brooker, via IEEE). A rule like "don't spend more than $1,000 a month" needs memory and time logic.
6. Mechanism: plain-English rule -> Dogwood policy language (first-order temporal logic) -> Lean proofs -> automated reasoning engines look for loopholes and conflicts -> compiled to SQL -> every tool call intercepted in a deny-by-default sandbox (Strands Box / AgentCore Gateway) and allowed or blocked, with an auditable proof.
7. Numbers: checks add "tens of milliseconds" per tool call (company); 7 AWS regions; AWS has used automated reasoning for "more than a decade" (IAM, VPC).
8. Independent evidence: two independent Tier-2 outlets (IEEE Spectrum, The Register) reported the launch from AWS interviews; no independent performance test.
9. Company claims: lets customers trust agents with refunds etc. "knowing it will complete the required checks first"; infers unwritten rules from traces.
10. Limitations: preview; translation from English to logic can be wrong ("no formal way to go from the informal to the formal" - Platzer); proves the spec is obeyed, not that the spec is right; latency figure is company-reported; no customer results.
11. Next milestone: multi-agent support and deeper AWS Context integration (The Register); general availability date not announced.
12. Why share: Clear, visual mechanism - a mathematician-in-a-box standing between an AI agent and your bank account.

## Claim classification
Preview launch: deployment (preview), verified (primary). Mechanism: company-described, independently reported. Latency: company-reported. Effectiveness: not verified.

## NOT verified
Real-world error rates, customer deployments, pricing.
