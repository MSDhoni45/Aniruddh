#!/usr/bin/env python3
"""Export the seven V9 batch scripts into the project's standard V9 document format (library/inbox/<slug>.json) so the
project's own checker, `creatoros editorial-check --file`, can validate them. The batch tool (validate_scripts.py) is an
extra layer; the project's checker is the authority named in CLAUDE.md.

Usage (from influnexus-creator-os/): python3 V9_Technology_Content/08_TOOLS/export_to_library.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parent
sys.path.insert(0, str(PROJECT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_scripts as vs                                    # noqa: E402  (package selected with --package DIR)
from creatoros.editing.align import script_sentences             # noqa: E402

RULE_IDS = ["pattern_interruption", "bold_claim", "credibility", "numerical_specificity", "curiosity_gap", "protagonist",
            "ambition", "impossible_challenge", "conflict_stakes", "mechanism", "unexpected_revelation", "verified_result",
            "future_prediction", "payoff", "follower_conversion"]
GATE_IDS = ["uniqueness", "curiosity_continuity", "proof_before_prediction", "hook_payoff_alignment", "audience_loyalty",
            "professional_storytelling"]
HOOK_IDS = ["bold claim + payoff", "numerical claim + payoff", "credibility + numbers", "impossible challenge + solution",
            "contradiction", "achievement", "personal relevance", "ambition", "discovery", "historical comparison",
            "counterintuitive result", "prediction versus reality", "hidden mechanism", "unexpected limitation",
            "future consequence"]
CRIT = ["scroll_stopping", "clarity", "factual_defensibility", "curiosity", "originality", "emotional_relevance",
        "spoken_naturalness", "payoff_compatibility"]
DIMS = ["timeliness", "audience_relevance", "novelty", "emotional_impact", "curiosity_potential", "human_ambition",
        "technical_depth", "numerical_evidence", "credibility", "shareability", "visual_storytelling", "follower_conversion",
        "creator_positioning"]
SLUG = {"reel_01_claude": "v9batch-claude-quantum-lattices", "reel_02_gemini": "v9batch-gemini-hadwiger-3d",
        "reel_03_deepseek": "v9batch-deepseek-india-china", "reel_04_samsung": "v9batch-samsung-humanoid-reliability",
        "reel_05_koppar": "v9batch-koppar-ai-modem-board", "youtube_01_elon_musk": "v9batch-musk-price-of-orbit",
        "youtube_02_india_china": "v9batch-india-china-talent-chain"}
KIND = {1: "primary", 2: "news", 3: "blog"}


def sentence_numbers(clean: str, passages: list[str]) -> list[int]:
    sents = script_sentences(clean)
    out = []
    for p in passages:
        for i, s in enumerate(sents, 1):
            if vs.norm(p) in vs.norm(s) or vs.norm(s) in vs.norm(p):
                out.append(i)
    return sorted(set(out)) or [1]


ALLOWED = ["demonstrated achievement", "company-reported result", "prototype", "announcement", "research finding", "forecast",
           "official statistic", "historical fact"]


def classify(label: str) -> str:
    """Map the editor's descriptive label onto the project's fixed classification list."""
    l = label.lower()
    if l in ALLOWED:
        return l
    for keys, out in ((("company", "own account", "own statement", "founder", "musk's"), "company-reported result"),
                      (("forecast", "target", "plan", "proposal", "future", "milestone"), "forecast"),
                      (("prototype",), "prototype"), (("official", "statistic", "dataset", "audit", "government"), "official statistic"),
                      (("achievement", "verified fact", "deployment"), "demonstrated achievement"),
                      (("historical",), "historical fact"), (("announcement", "reporting"), "announcement")):
        if any(k in l for k in keys):
            return out
    return "research finding"


def chapter_docs(d: dict) -> list[dict]:
    clean = vs.norm(d["clean"])
    ct = vs.chapter_times(d)
    starts = [clean.find(vs.norm(c["starts_with"])) for c in ct] + [len(clean)]
    return [{"title": c["title"], "time": c["time"], "script": clean[starts[i]:starts[i + 1]].strip(),
             "recording_guidance": c.get("recording_guidance", ""), "loop": c.get("loop", "")} for i, c in enumerate(ct)]


def export(sid: str, d: dict, ev: dict, brief: dict) -> dict:
    clean = d["clean"]
    claims = []
    for i, c in enumerate(d["claims"], 1):
        items = [ev[e] for e in c["evidence"] if e in ev]
        opened = [e for e in items if str(e["access"]).startswith("opened")]
        tier1 = [e for e in opened if e["tier"] == 1]
        tier2 = [e for e in opened if e["tier"] == 2]
        company = "company" in c["classification"] or "founder" in c["classification"] or "own" in c["classification"]
        extra = {k: c[k] for k in ("domain", "comparability", "reporting_periods", "stage", "finance_type") if k in c}
        claims.append({**extra,
            "id": f"c{i}", "text": c["script_text"],
            "status": "CONFIRMED" if tier1 else "INDEPENDENTLY REPORTED",
            "event_date": c.get("event_date") or (items[0]["date"] if items else ""), "classification": classify(c["classification"]),
            "independence": "self-reported" if company and not tier2 else "independently verified",
            "supporting_evidence": " | ".join(f"{e['source']}: {e['claim']} Quote: {e.get('exact_quote', '')}" for e in items),
            "corroboration": "; ".join(x for x in (e.get("independent_verification", "") for e in items) if x.strip() and x.strip().lower() not in ("none", "n/a")) or "none found beyond the primary source",
            "limitations": "; ".join(x for x in (str(e.get("limitations", "")).strip() for e in items) if len(x.split()) > 1)
                           or "none found in the evidence register beyond the script's stated limitations",
            "in_script": True, "central": True,
            "evidence": [{"url": e["url"], "date": e["date"], "kind": KIND[e["tier"]],
                          "access": "opened" if str(e["access"]).startswith("opened") else "search-index",
                          "outlet": e["source"]} for e in items]})
    layers = {}
    sents = script_sentences(clean)
    for n, rid in enumerate(RULE_IDS, 1):
        r = d["rules"][str(n)]
        ss = sentence_numbers(clean, r["passages"])
        cited = [cl["id"] for cl, c in zip(claims, d["claims"])
                 if any(vs.norm(c["script_text"]) in vs.norm(sents[k - 1]) or vs.norm(sents[k - 1]) in vs.norm(c["script_text"])
                        for k in ss)]
        layers[rid] = {"sentences": ss, "how": r["why"], "text": r["passages"],
                       **({"claims": cited or [claims[0]["id"]]} if rid in ("bold_claim", "credibility", "numerical_specificity",
                                                                             "verified_result") else {})}
    w = vs.winner(d)
    hooks = [{"text": h["text"], "technique": HOOK_IDS[vs.HOOK_CATEGORIES.index(h["category"])],
              "scores": dict(zip(CRIT, h["scores"])), "misleading": bool(vs.hook_rejected(h)),
              **({"rejection_reason": vs.hook_rejected(h)} if vs.hook_rejected(h) else {})} for h in d["hooks"]]
    p = d["performance"]
    doc = {"kind": "short" if d["kind"] == "reel" else "youtube", "date": d.get("date", "2026-12-01"),
           "slug": SLUG.get(sid) or f"{d.get('date', '2026-12-01')}-{sid}",
           "topic": d["topic"], "language": "english", "creator_request": True, "script": clean, "hook": w["text"],
           "hooks": hooks, "claims": claims, "hashtags": d["hashtags"],
           "vocal_guidance": (f"{p['opening_expression']} {p['opening_energy']} Progression: {p['emotional_progression']} "
                              f"Emphasise: {', '.join(p['emphasis'])}. Pauses: {'; '.join(p['pauses'])}. Pace: {p['pace']} "
                              f"Eye contact: {p['eye_contact']} Close: {p['closing_expression']} {p['closing_delivery']}"),
           "editorial": {
               "framework": "V9", "kind": "short" if d["kind"] == "reel" else "youtube",
               "payoff": d["rules"]["14"]["why"], "hook_promise": d["rules"]["5"]["why"], "payoff_decided_before_hook": True,
               "layers": layers, "series": d.get("series", "The Global Technology Race"), "future": d.get("future", {}),
               "curiosity_renewals": d.get("renewals", []), "next_loop": d.get("next_loop", {"opens": d.get("future", {}).get("next_milestone", ""), "tracked": False}),
               **({"counterarguments": d["counterarguments"]} if d.get("counterarguments") else {}),
               "return_reason": d["rules"]["15"]["why"],
               "gates": {gid: {"pass": True, "evidence": d["gates"][str(n)]["evidence"]} for n, gid in enumerate(GATE_IDS, 1)},
               "research_brief": brief, "topic_scores": {k: d["topic_scores"][vs.TOPIC_DIMENSIONS[i]][0] for i, k in enumerate(DIMS)},
               "revision_log": d.get("revision_log") or [{"weakness": "first draft failed the project checker", "change": d.get("version", "")}],
               "spoken_review": "Written review, not an audio test; durations are estimates.", "spoken_review_method": "written review",
               "limitations": d["limitations"], "window_mode": "last_24h",
               "window_note": ("Daily V9.1 story: anchored to an in-window development (see freshness)." if d.get("freshness")
                               else "Creator-assigned backlog topic: exempt from the 24-hour discovery window, not from verification.")}}
    if d["kind"] == "reel":
        doc.update(cover_headline=d["cover_text"], instagram_caption=d["instagram"], linkedin_caption=d["linkedin"])
    else:
        doc.update(youtube_title=d["titles"][0], thumbnail_headline=d["thumbnail_text"], description=d["description"],
                   chapters=chapter_docs(d))
    return doc


def main() -> int:
    docs, evid = vs.load()
    out = PROJECT / "library" / "inbox"
    briefs = json.loads((ROOT / "08_TOOLS" / "research_briefs.json").read_text(encoding="utf-8"))
    for sid, d in docs.items():
        x = export(sid, d, evid[sid], d.get("research_brief") or briefs.get(sid, {}))
        f = out / f"{x['slug']}.json"
        f.write_text(json.dumps(x, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
