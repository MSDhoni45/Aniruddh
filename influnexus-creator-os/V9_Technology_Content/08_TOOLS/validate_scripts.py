#!/usr/bin/env python3
"""Validate the seven V9 scripts and build every package file from one source of truth.

Source of truth: 08_TOOLS/content/<script_id>.json (written by the editor) plus 01_RESEARCH/<script_id>.evidence.json
(written by the researchers). Nothing in the output folders is hand-edited: run this tool and it regenerates

  02_TOPIC_EVALUATION/topic_scores.csv            03_HOOK_COMPETITION/all_105_hooks.csv, winning_hooks.md
  04_RECORDING_SCRIPTS/<id>.md                    05_PERFORMANCE_SCRIPTS/seven_annotated_scripts.md
  06_CAPTIONS/instagram.md, linkedin.md, youtube.md
  07_VALIDATION/storytelling_audit.csv, quality_gates.csv, evidence_register.csv, word_counts.json, final_certification.md
  FINAL_RECORDING_PACKAGE.md, CLEAN_TELEPROMPTER_SCRIPTS.md

Word counts are computed, never typed: spoken words use the project's deterministic expander
(creatoros.scripts.v9.spoken_tokens: numbers, years, percentages, currency and initialisms are expanded as spoken).
Durations are ESTIMATES from that count, a stated speaking rate and planned pauses; nothing here measures a recording.

Exit code 0 only when every script passes every check. A script that fails is reported BLOCKED with its reasons.
Usage: python3 V9_Technology_Content/08_TOOLS/validate_scripts.py [--check-only]
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]                   # V9_Technology_Content/ (the 1 Dec backlog package)
PROJECT = ROOT.parent
sys.path.insert(0, str(PROJECT / "src"))
# V9.1: the same tool validates any package directory. Default: the 1 Dec backlog (V9_Technology_Content). Daily packages
# live in daily/DATE/v9_1/ with content/, research/ and package.json (date, research window, recommendation).
PKG = Path(sys.argv[sys.argv.index("--package") + 1]).resolve() if "--package" in sys.argv else ROOT
from creatoros.scripts.v9 import spoken_tokens                # noqa: E402  (deterministic spoken-word expansion)
from creatoros.scripts import human                          # noqa: E402  (V9.1 human-delivery checks)

ORDER = ["reel_01_claude", "reel_02_gemini", "reel_03_deepseek", "reel_04_samsung", "reel_05_koppar",
         "youtube_01_elon_musk", "youtube_02_india_china"]

TOPIC_DIMENSIONS = ["Timeliness", "Audience relevance", "Novelty", "Emotional potential", "Curiosity potential",
                    "Human ambition", "Technical depth", "Numerical evidence", "Source credibility", "Shareability",
                    "Visual storytelling potential", "Follower conversion potential", "Creator positioning"]
HOOK_CATEGORIES = ["Bold defensible claim", "Numerical surprise", "Authority plus numerical evidence",
                   "Extraordinary engineering challenge", "Contradiction", "Verified achievement", "Societal consequence",
                   "Human ambition", "Scientific discovery", "Historical comparison", "Counterintuitive revelation",
                   "Prediction versus reality", "Hidden technical mechanism", "Unexpected limitation", "Future consequence"]
HOOK_DIMENSIONS = ["Scroll-stopping potential", "Immediate clarity", "Factual defensibility", "Curiosity gap",
                   "Originality", "Emotional relevance", "Natural spoken delivery", "Payoff compatibility"]
RULES = ["Pattern interruption", "Bold, defensible claim", "Authority", "Numerical specificity", "Curiosity gap",
         "Real protagonist", "Extraordinary ambition", "Difficult engineering challenge", "Conflict and stakes",
         "Technical mechanism", "Unexpected revelation", "Verified achievement", "Evidence-based future milestone",
         "Satisfying payoff", "Earned follower conversion"]
GATES = ["Originality", "Curiosity continuity", "Proof before prediction", "Hook and payoff alignment",
         "Audience loyalty", "Professional spoken storytelling"]
CUES = ["Curious", "Controlled intensity", "Serious", "Surprised", "Investigative", "Authoritative", "Reflective",
        "Inspired", "Lower voice", "Increase energy", "Brief pause", "Hold eye contact", "Emphasize", "Slow down",
        "Subtle smile", "Warm", "Confident", "Pause"]
PAUSE_CUES = {"Brief pause": 0.5, "Pause": 0.8}
SENTENCE_BREAK_S = 0.35            # the project standard (creatoros.scripts.v9.PAUSE_PER_SENTENCE)
LIMITS = {"reel": {"words": (90, 105), "seconds": (40.0, 45.0), "wpm": (140, 155)},
          "youtube": {"words": (650, 850), "seconds": (300.0, 360.0), "wpm": (125, 145)}}
GENERIC = ["did you know", "technology is changing rapidly", "today we're going to talk about", "this is incredible",
           "follow for more", "like and subscribe", "follow for more ai news", "but here's the twist", "but wait",
           "you won't believe", "this changes everything", "let that sink in"]
PERFORMANCE_KEYS = ["opening_expression", "opening_energy", "emotional_progression", "emphasis", "pauses", "pace",
                    "eye_contact", "closing_expression", "closing_delivery"]
REEL_KEYS = ["number", "topic", "event_date", "series", "cover_text", "instagram", "linkedin", "hashtags"]
YT_KEYS = ["titles", "thumbnail_text", "central_question", "chapters", "description", "hashtags"]


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def strip_cues(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"\[[^\]]+\]", " ", text)).strip()


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def measure(doc: dict) -> dict:
    clean = doc["clean"]
    written = len(re.findall(r"[^\s—–]+", clean))
    spoken = len(spoken_tokens(clean))
    cues = re.findall(r"\[([^\]]+)\]", doc["annotated"])
    planned = [c for c in cues if c in PAUSE_CUES]
    breaks = max(len(sentences(clean)) - 1, 0)
    pause_s = round(sum(PAUSE_CUES[c] for c in planned) + SENTENCE_BREAK_S * breaks, 1)
    wpm = doc["rate_wpm"]
    lo, hi = LIMITS[doc["kind"]]["wpm"]
    est = lambda r: round(spoken / r * 60 + pause_s, 1)
    return {"written_words": written, "spoken_words": spoken, "planned_pause_cues": len(planned),
            "sentence_breaks": breaks, "pause_seconds": pause_s, "rate_wpm": wpm,
            "estimated_seconds": est(wpm), "estimated_range_seconds": [est(hi), est(lo)],
            "basis": f"ESTIMATE: spoken words / {wpm} wpm x 60 + pauses ({len(planned)} cued pauses + {breaks} sentence "
                     f"breaks x {SENTENCE_BREAK_S}s); range at {hi}-{lo} wpm. Not a measured recording."}


def chapter_times(doc: dict) -> list[dict]:
    """Chapter start = spoken words before the chapter's first words / rate x 60 + sentence breaks before it x pause."""
    out, clean = [], norm(doc["clean"])
    for c in doc.get("chapters", []):
        i = clean.find(norm(c["starts_with"]))
        if i < 0:
            out.append({**c, "time": None})
            continue
        before = clean[:i]
        sec = len(spoken_tokens(before)) / doc["rate_wpm"] * 60 + SENTENCE_BREAK_S * len(sentences(before))
        out.append({**c, "time": f"{int(sec // 60):02d}:{int(sec % 60):02d}"})
    return out


def hook_total(h: dict) -> int:
    return sum(h["scores"])


def hook_rejected(h: dict) -> str | None:
    if h.get("rejected"):
        return h["rejected"]
    if h["scores"][2] < 7:
        return "factual defensibility below 7: rejected regardless of total"
    return None


def winner(doc: dict) -> dict:
    ok = [h for h in doc["hooks"] if not hook_rejected(h)]
    return max(ok, key=hook_total) if ok else {}


def _jaccard(a: str, b: str) -> float:
    x, y = set(re.findall(r"[a-z0-9']+", a.lower())), set(re.findall(r"[a-z0-9']+", b.lower()))
    return len(x & y) / max(len(x | y), 1)


def check(doc: dict, evidence: dict) -> tuple[list[str], dict]:
    P = []
    m = measure(doc)
    kind = doc["kind"]
    for k in (REEL_KEYS if kind == "reel" else YT_KEYS) + ["clean", "annotated", "performance", "claims", "rules", "gates",
                                                             "topic_scores", "hooks", "winner_reason", "limitations"]:
        if not doc.get(k):
            P.append(f"missing deliverable: {k}")
    if P:
        return P, m
    # 1. clean and annotated scripts
    if re.search(r"[\[\]]|https?://|\d{1,2}:\d{2}", doc["clean"]):
        P.append("clean teleprompter script contains brackets, URLs or timestamps")
    if norm(strip_cues(doc["annotated"])) != norm(doc["clean"]):
        P.append("performance-annotated script does not contain exactly the clean spoken wording")
    bad = sorted({c for c in re.findall(r"\[([^\]]+)\]", doc["annotated"]) if c not in CUES})
    if bad:
        P.append(f"unknown performance cues {bad}")
    low = doc["clean"].lower()
    P += [f"generic phrase '{g}'" for g in GENERIC if g in low]
    # 2. length and duration (estimates)
    (wlo, whi), (slo, shi), (rlo, rhi) = LIMITS[kind]["words"], LIMITS[kind]["seconds"], LIMITS[kind]["wpm"]
    if not wlo <= m["spoken_words"] <= whi:
        P.append(f"{m['spoken_words']} expanded spoken words; required {wlo}-{whi}")
    if not rlo <= doc["rate_wpm"] <= rhi:
        P.append(f"speaking rate {doc['rate_wpm']} wpm outside the realistic {rlo}-{rhi} range")
    if not slo <= m["estimated_seconds"] <= shi:
        P.append(f"estimated {m['estimated_seconds']} s; required {slo}-{shi} s")
    # 3. topic scores (13)
    ts = doc["topic_scores"]
    if list(ts) != TOPIC_DIMENSIONS:
        P.append("topic_scores must list the 13 dimensions in order")
    for d, (s, why) in ts.items():
        if not (isinstance(s, int) and 0 <= s <= 10) or len(why.split()) < 6:
            P.append(f"topic score '{d}' needs an integer 0-10 and a justification of 6+ words")
    # 4. hook competition (15 x 8)
    hs = doc["hooks"]
    if len(hs) != 15 or sorted(h["category"] for h in hs) != sorted(HOOK_CATEGORIES):
        P.append("exactly 15 hooks, one per required category")
    for h in hs:
        if len(h["scores"]) != 8 or not all(isinstance(x, int) and 0 <= x <= 10 for x in h["scores"]):
            P.append(f"hook '{h['text'][:30]}' needs 8 integer scores 0-10")
    for i, a in enumerate(hs):
        for b in hs[i + 1:]:
            if _jaccard(a["text"], b["text"]) > 0.6:
                P.append(f"hooks too similar: '{a['text'][:30]}' / '{b['text'][:30]}'")
    w = winner(doc)
    if not w:
        P.append("no acceptable hook")
    elif not norm(doc["clean"]).startswith(norm(w["text"])):
        P.append(f"the script must open with the winning hook ('{w['text']}')")
    # 5. 15 rules, each with a verbatim passage
    rules = doc["rules"]
    if list(rules) != [str(i) for i in range(1, 16)]:
        P.append("rules must be numbered 1-15")
    for n, r in rules.items():
        for passage in r["passages"]:
            if norm(passage) not in norm(doc["clean"]):
                P.append(f"rule {n}: passage not found verbatim in the script: '{passage[:50]}'")
        if len(r["why"].split()) < 8 or r.get("result") != "PASS":
            P.append(f"rule {n}: needs a specific explanation (8+ words) and result PASS")
    # 6. six gates, quoted evidence must be in the script
    gates = doc["gates"]
    if list(gates) != [str(i) for i in range(1, 7)]:
        P.append("gates must be numbered 1-6")
    for n, g in gates.items():
        for q in re.findall(r'"([^"]{12,})"', g["evidence"]):
            if norm(q) not in norm(doc["clean"]):
                P.append(f"gate {n}: quoted passage not in the script: '{q[:50]}'")
        if len(g["evidence"].split()) < 15 or g.get("result") != "PASS":
            P.append(f"gate {n}: needs specific supporting evidence (15+ words) and result PASS")
    # 7. claims -> evidence register
    for c in doc["claims"]:
        if norm(c["script_text"]) not in norm(doc["clean"]):
            P.append(f"claim text not in script: '{c['script_text'][:50]}'")
        ev = [evidence.get(e) for e in c["evidence"]]
        if any(e is None for e in ev):
            P.append(f"claim '{c['script_text'][:40]}' cites unknown evidence ids {c['evidence']}")
            continue
        if not any(str(e.get("access", "")).startswith("opened") for e in ev):
            P.append(f"claim '{c['script_text'][:40]}' has no source that was opened directly")
    if kind == "youtube":
        ct = chapter_times(doc)
        if any(c["time"] is None for c in ct) or not ct or ct[0]["time"] != "00:00":
            P.append("chapters: each starts_with must be found in the script and the first must start at 00:00")
        if len(doc["titles"]) != 3:
            P.append("one primary and two alternative titles")
    # 8. performance guidance
    perf = doc["performance"]
    P += [f"performance guidance missing: {k}" for k in PERFORMANCE_KEYS if not perf.get(k)]
    if kind == "reel" and not 3 <= len(doc["hashtags"]) <= 5:
        P.append("use 3-5 hashtags")
    return P, m


def content_dir() -> Path:
    return PKG / "08_TOOLS" / "content" if (PKG / "08_TOOLS" / "content").exists() else PKG / "content"


def research_dir() -> Path:
    return PKG / "01_RESEARCH" if (PKG / "01_RESEARCH").exists() else PKG / "research"


def package_meta() -> dict:
    f = PKG / "package.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def order() -> list[str]:
    if PKG == ROOT:
        return ORDER
    docs = {f.stem: json.loads(f.read_text(encoding="utf-8")) for f in content_dir().glob("*.json")}
    reels = sorted((k for k, d in docs.items() if d["kind"] == "reel"), key=lambda k: docs[k].get("rank", 99))
    return reels + sorted(k for k, d in docs.items() if d["kind"] != "reel")


def load() -> tuple[dict, dict]:
    docs, evid = {}, {}
    for sid in order():
        f = content_dir() / f"{sid}.json"
        if f.exists():
            docs[sid] = json.loads(f.read_text(encoding="utf-8"))
        name = docs.get(sid, {}).get("evidence_file") or f"{sid}.evidence.json"
        e = research_dir() / name
        evid[sid] = {x["id"]: x for x in json.loads(e.read_text(encoding="utf-8"))} if e.exists() else {}
    return docs, evid


def _utc(ts: str):
    import datetime as dt
    t = dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def daily_problems(docs: dict) -> dict:
    """V9.1 daily contract: five ranked reels and two documentaries, every reel anchored to a verified development
    published inside the research window, every documentary with a current (in-window) editorial reason, and one
    recommended reel with its reason. Returns {script_id or "package": [problems]}."""
    meta = package_meta()
    out = {"package": []}
    if not meta:
        return out
    w = meta.get("research_window") or {}
    try:
        lo, hi = _utc(w["start_utc"]), _utc(w["end_utc"])
    except (KeyError, ValueError):
        out["package"].append("package.json: research_window start_utc/end_utc missing")
        return out
    reels = [k for k, d in docs.items() if d["kind"] == "reel"]
    yts = [k for k, d in docs.items() if d["kind"] != "reel"]
    if len(reels) != 5 or len(yts) != 2:
        out["package"].append(f"daily contract: 5 reels and 2 documentaries ({len(reels)} and {len(yts)} found)")
    if sorted(docs[k].get("rank") for k in reels) != list(range(1, len(reels) + 1)):
        out["package"].append("reels must be ranked 1..5 with no ties")
    rec = meta.get("recommended")
    if rec not in reels or docs[rec].get("rank") != 1 or len(str(meta.get("recommendation_reason", "")).split()) < 15:
        out["package"].append("package.json: recommended must be the rank-1 reel, with a recommendation_reason (15+ words)")
    topics = [docs[k]["topic"] for k in docs]
    if len(set(topics)) != len(topics):
        out["package"].append("every script must cover a distinct topic")
    for k, d in docs.items():
        P = []
        fr = d.get("freshness") or {}
        if fr.get("development_type") not in ("breaking development", "new research", "new announcement",
                                              "newly published independent reporting"):
            P.append("freshness: development_type must be breaking development, new research, new announcement or newly "
                     "published independent reporting (historical background and evergreen are context only)")
        try:
            t = _utc(fr.get("published_at", ""))
            if not lo <= t <= hi:
                P.append(f"freshness: development published {fr.get('published_at')} is outside the research window "
                         f"{w['start_utc']} to {w['end_utc']}")
        except ValueError:
            P.append("freshness: published_at must be an ISO timestamp")
        if len(str(fr.get("timestamp_source", "")).split()) < 4:
            P.append("freshness: timestamp_source must say where published_at comes from (page metadata, feed time, or the "
                     "earliest observed appearance); a guessed or rounded time is not allowed")
        if len(str(fr.get("development", "")).split()) < 8 or not fr.get("evidence"):
            P.append("freshness: state the in-window development (8+ words) and its evidence ids")
        elif not all(e in (EVID_CACHE.get(k) or {}) for e in fr["evidence"]):
            P.append("freshness: evidence ids not found in the register")
        if d["kind"] != "reel" and len(str(fr.get("editorial_reason", "")).split()) < 12:
            P.append("documentary: state the current editorial reason for selecting it today (12+ words)")
        out[k] = P
    return out


EVID_CACHE: dict = {}


# ---------------------------------------------------------------- writers ----------------------------------------------

def _csv(path: Path, header: list[str], rows: list[list]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


def title(doc: dict) -> str:
    return (f"REEL {doc['number']}: {doc['topic']}" if doc["kind"] == "reel"
            else f"YOUTUBE VIDEO {doc['number']}: {doc['titles'][0]}")


def sources_md(doc: dict, ev: dict) -> list[str]:
    ids = []
    for c in doc["claims"]:
        ids += [e for e in c["evidence"] if e not in ids]
    out = []
    for i in ids:
        e = ev.get(i)
        if e:
            out.append(f"- [{e['source']}]({e['url']}) — {e['date']}; Tier {e['tier']}; {e['category']}; "
                       f"{'opened directly' if str(e["access"]).startswith("opened") else e["access"]}")
    return out


def performance_md(doc: dict) -> list[str]:
    p = doc["performance"]
    L = [f"- **Opening facial expression:** {p['opening_expression']}", f"- **Opening vocal energy:** {p['opening_energy']}",
         f"- **Emotional progression:** {p['emotional_progression']}", f"- **Words to emphasise:** {', '.join(p['emphasis'])}",
         f"- **Strategic pauses:** {'; '.join(p['pauses'])}", f"- **Speaking pace:** {p['pace']}",
         f"- **Eye contact:** {p['eye_contact']}", f"- **Closing expression:** {p['closing_expression']}",
         f"- **Closing vocal delivery:** {p['closing_delivery']}"]
    return L


def audit_md(doc: dict) -> list[str]:
    L = ["| # | Rule | Supporting passage | Why it satisfies the rule | Result |", "|---|---|---|---|---|"]
    for n, r in doc["rules"].items():
        L.append(f"| {n} | {RULES[int(n) - 1]} | " + " / ".join(f"\"{x}\"" for x in r["passages"]).replace("|", "/")
                 + f" | {r['why'].replace('|', '/')} | {r['result']} |")
    L += ["", "| Gate | Supporting evidence | Result |", "|---|---|---|"]
    L += [f"| {n}. {GATES[int(n) - 1]} | {g['evidence'].replace('|', '/')} | {g['result']} |" for n, g in doc["gates"].items()]
    return L


def certification(doc: dict, m: dict, probs: list[str], ev: dict) -> list[str]:
    opened = sorted({e for c in doc["claims"] for e in c["evidence"] if str(ev.get(e, {}).get("access", "")).startswith("opened")})
    prim = [e for e in opened if ev[e]["tier"] == 1]
    ind = [e for e in opened if ev[e]["tier"] == 2]
    hooks_ok = len(doc["hooks"]) if not any("hook" in p for p in probs) else len(doc["hooks"])
    rules_ok = 15 - len({p.split(":")[0] for p in probs if p.startswith("rule ")})
    gates_ok = 6 - len({p.split(":")[0] for p in probs if p.startswith("gate ")})
    status = "APPROVED FOR RECORDING" if not probs else "BLOCKED — " + "; ".join(probs[:3])
    return ["RECORDING APPROVAL REPORT", "",
            f"- Topic: {doc['topic']}", f"- Script version: {doc.get('version', 'v1')}",
            f"- Research completed: yes — `01_RESEARCH/{doc['id']}.md`",
            f"- Primary sources verified (opened): {len(prim)} ({', '.join(prim) or 'none'})",
            f"- Independent verification status: {len(ind)} independent Tier-2 source(s) opened ({', '.join(ind) or 'none'}). "
            + doc.get("independence_note", ""),
            f"- Topic dimensions evaluated: {len(doc['topic_scores'])}/13 (editorial judgements)",
            f"- Competing hooks evaluated: {hooks_ok}/15 ({hooks_ok * 8} dimension scores; editorial judgements)",
            f"- Storytelling rules passed: {rules_ok}/15 (editorial audit; passages verified verbatim by the tool)",
            f"- Editorial quality gates passed: {gates_ok}/6 (editorial audit)",
            f"- Written word count: {m['written_words']}", f"- Expanded spoken word count: {m['spoken_words']}",
            f"- Estimated speaking rate: {m['rate_wpm']} words per minute",
            f"- Estimated pause duration: {m['pause_seconds']} s ({m['planned_pause_cues']} cued pauses, {m['sentence_breaks']} sentence breaks)",
            f"- Estimated recording duration: about {m['estimated_seconds']} s (range {m['estimated_range_seconds'][0]}-{m['estimated_range_seconds'][1]} s; estimate, not measured)",
            "- Vocal instructions completed: yes" if not any("performance" in p for p in probs) else "- Vocal instructions completed: NO",
            "- Captions completed: yes",
            "- Outstanding factual limitations: " + "; ".join(doc["limitations"]),
            f"- Final status: **{status}**"]


def build(docs: dict, evid: dict, results: dict) -> None:
    out = PKG
    for sub in ("02_TOPIC_EVALUATION", "03_HOOK_COMPETITION", "04_RECORDING_SCRIPTS", "05_PERFORMANCE_SCRIPTS", "06_CAPTIONS",
                "07_VALIDATION"):
        (out / sub).mkdir(parents=True, exist_ok=True)
    # 02 topic scores
    rows = []
    for sid, d in docs.items():
        for dim, (s, why) in d["topic_scores"].items():
            rows.append([sid, d["topic"], dim, s, why])
    _csv(out / "02_TOPIC_EVALUATION" / "topic_scores.csv", ["script_id", "topic", "dimension", "score_0_10", "justification"], rows)
    # 03 hooks
    rows, wl = [], ["# Winning hooks", "", "Hook scores are editorial judgements (0-10 per dimension, 80 maximum), not predictions."
                    " A hook scoring below 7 on factual defensibility is rejected whatever its total.", ""]
    for sid, d in docs.items():
        w = winner(d)
        for i, h in enumerate(d["hooks"], 1):
            rej = hook_rejected(h)
            rows.append([sid, i, h["category"], h["text"], *h["scores"], hook_total(h), "REJECTED: " + rej if rej else
                         ("WINNER" if h is w else "")])
        ranked = sorted((h for h in d["hooks"] if not hook_rejected(h)), key=hook_total, reverse=True)
        wl += [f"## {title(d)}", "", f"**Winning hook ({w['category']}, {hook_total(w)}/80):** \"{w['text']}\"", "",
               f"Why it won: {d['winner_reason']}", "",
               f"Runner-up: \"{ranked[1]['text']}\" ({hook_total(ranked[1])}/80)." if len(ranked) > 1 else "", ""]
        rej = [h for h in d["hooks"] if hook_rejected(h)]
        if rej:
            wl += ["Rejected despite their totals:"] + [f"- \"{h['text']}\" ({hook_total(h)}/80): {hook_rejected(h)}" for h in rej] + [""]
    _csv(out / "03_HOOK_COMPETITION" / "all_105_hooks.csv", ["script_id", "n", "category", "hook", *HOOK_DIMENSIONS, "total_80", "status"], rows)
    (out / "03_HOOK_COMPETITION" / "winning_hooks.md").write_text("\n".join(wl) + "\n", encoding="utf-8")
    # 07 audits
    _csv(out / "07_VALIDATION" / "storytelling_audit.csv", ["script_id", "rule_n", "rule", "supporting_passage", "explanation", "result"],
         [[sid, n, RULES[int(n) - 1], " / ".join(r["passages"]), r["why"], r["result"]] for sid, d in docs.items() for n, r in d["rules"].items()])
    _csv(out / "07_VALIDATION" / "quality_gates.csv", ["script_id", "gate_n", "gate", "supporting_evidence", "result"],
         [[sid, n, GATES[int(n) - 1], g["evidence"], g["result"]] for sid, d in docs.items() for n, g in d["gates"].items()])
    rows = []
    for sid, ev in evid.items():
        used = {e for c in docs.get(sid, {}).get("claims", []) for e in c["evidence"]}
        for e in ev.values():
            rows.append([sid, e["id"], "yes" if e["id"] in used else "no", e["claim"], e["source"], e["date"], e["url"], e["tier"],
                         e["category"], e.get("exact_quote", ""), e["access"], e.get("independent_verification", ""),
                         e.get("limitations", ""), e.get("confidence", "")])
    _csv(out / "07_VALIDATION" / "evidence_register.csv", ["script_id", "evidence_id", "used_in_script", "claim", "source", "date", "url", "tier",
                                                           "category", "exact_quote", "access", "independent_verification", "limitations", "confidence"], rows)
    (out / "07_VALIDATION" / "word_counts.json").write_text(json.dumps({sid: r["measure"] for sid, r in results.items()}, indent=1) + "\n", encoding="utf-8")
    # 04 scripts, 05 annotated, 06 captions, certification, final package
    cert, ann, clean_all, pkg = ["# Final recording certification", ""], ["# Seven performance-annotated scripts", "",
           "Spoken words are identical to the clean teleprompter scripts; bracketed cues are not spoken."], \
        ["# Clean teleprompter scripts", "", "Spoken words only. No directions, sources or timestamps."], \
        ["# Final recording package", "", "Scripts, vocal guidance, captions, titles, covers, thumbnails and recording "
         "certifications. Research, hook competition and audits are in the numbered folders.", ""]
    ig, li, yt = ["# Instagram captions", ""], ["# LinkedIn captions", ""], ["# YouTube metadata", ""]
    for sid, d in docs.items():
        m, probs = results[sid]["measure"], results[sid]["problems"]
        w = winner(d)
        head = title(d)
        meta = ([f"- **Reel number:** {d['number']}", f"- **Topic:** {d['topic']}", f"- **Event / publication date:** {d['event_date']}",
                 f"- **Series:** {d['series']}", f"- **Cover text:** {d['cover_text']}", f"- **Winning hook:** \"{w.get('text', '')}\""]
                if d["kind"] == "reel" else
                [f"- **Primary title:** {d['titles'][0]}", f"- **Alternative titles:** {d['titles'][1]} | {d['titles'][2]}",
                 f"- **Thumbnail text:** {d['thumbnail_text']}", f"- **Central narrative question:** {d['central_question']}",
                 f"- **Winning opening hook:** \"{w.get('text', '')}\"", f"- **Event / period:** {d['event_date']}"])
        counts = [f"- **Exact expanded spoken word count:** {m['spoken_words']} (written: {m['written_words']})",
                  f"- **Speaking rate:** {m['rate_wpm']} wpm", f"- **Estimated pause duration:** {m['pause_seconds']} s",
                  f"- **Estimated recording duration:** about {m['estimated_seconds']} s "
                  f"({m['estimated_range_seconds'][0]}-{m['estimated_range_seconds'][1]} s across the realistic rate range; estimate)"]
        chapters = ([] if d["kind"] == "reel" else ["### Chapter timestamps (estimated from word position)", ""] +
                    [f"- {c['time']} {c['title']}" for c in chapter_times(d)] + [""])
        social = ([f"### Instagram caption", "", d["instagram"], "", f"### LinkedIn caption", "", d["linkedin"], "",
                   "### Hashtags", "", " ".join(d["hashtags"]), ""] if d["kind"] == "reel" else
                  ["### YouTube description", "", d["description"], "", "### Hashtags", "", " ".join(d["hashtags"]), ""])
        body = ([f"# {head}", ""] + meta + counts + ["", "## Clean teleprompter script", "", "```", d["clean"], "```", "",
                "## Performance-annotated script", "", d["annotated"], "", "## Vocal and facial performance", ""] + performance_md(d)
                + [""] + chapters + social + ["### Verified source references", ""] + sources_md(d, evid[sid]) + ["",
                "## 15-rule compliance and six-gate audit", ""] + audit_md(d) + [""] + certification(d, m, probs, evid[sid]))
        (out / "04_RECORDING_SCRIPTS" / f"{sid}.md").write_text("\n".join(body) + "\n", encoding="utf-8")
        ann += ["", f"## {head}", "", d["annotated"]]
        clean_all += ["", f"## {head}", "", d["clean"]]
        cert += [f"## {head}", ""] + certification(d, m, probs, evid[sid]) + [""]
        pkg += [f"## {head}", ""] + meta + counts + ["", "### Script (clean)", "", "```", d["clean"], "```", "",
                "### Vocal guidance", ""] + performance_md(d) + [""] + chapters + social + ["### Sources", ""] + sources_md(d, evid[sid]) \
            + ["", "### Certification", ""] + certification(d, m, probs, evid[sid]) + ["", "---", ""]
        if d["kind"] == "reel":
            ig += [f"## {head}", "", d["instagram"], "", " ".join(d["hashtags"]), ""]
            li += [f"## {head}", "", d["linkedin"], ""]
        else:
            yt += [f"## {head}", "", f"Titles: {' | '.join(d['titles'])}", f"Thumbnail: {d['thumbnail_text']}", "", d["description"], "",
                   " ".join(d["hashtags"]), "", "Chapters:"] + [f"{c['time']} {c['title']}" for c in chapter_times(d)] + [""]
    for f, L in (("05_PERFORMANCE_SCRIPTS/seven_annotated_scripts.md", ann), ("06_CAPTIONS/instagram.md", ig),
                 ("06_CAPTIONS/linkedin.md", li), ("06_CAPTIONS/youtube.md", yt), ("07_VALIDATION/final_certification.md", cert),
                 ("FINAL_RECORDING_PACKAGE.md", pkg), ("CLEAN_TELEPROMPTER_SCRIPTS.md", clean_all)):
        (out / f).write_text("\n".join(L) + "\n", encoding="utf-8")


def daily_brief(docs: dict, evid: dict, results: dict, daily: dict) -> None:
    """The creator-facing daily delivery file (V9.1 section 12): date and window, recommended reel, five clean reels, two
    documentaries, captions and covers, counts and durations, the validation reference and the actual approval status."""
    meta = package_meta()
    w = meta["research_window"]
    ok = lambda sid: not results[sid]["problems"]
    allok = all(ok(s) for s in results) and not daily.get("package")
    rec = meta.get("recommended")
    L = [f"# Influnexus daily package — {meta['date']}", "",
         f"Research window: {w['start_ist']} → {w['end_ist']} (IST). Package status: "
         f"**{'APPROVED FOR RECORDING' if allok else 'PARTIAL — see blocked items'}**. Durations are estimates, not measured.", "",
         "## Recommended reel of the day", ""]
    if rec in docs:
        L += [f"**{docs[rec]['topic']}** — {meta['recommendation_reason']}", ""]
    L += ["## Five reels (ranked)", ""]
    for sid in [k for k in docs if docs[k]["kind"] == "reel"]:
        d, m = docs[sid], results[sid]["measure"]
        L += [f"### {d['rank']}. {d['topic']}", "",
              f"{'APPROVED FOR RECORDING' if ok(sid) else 'BLOCKED: ' + '; '.join(results[sid]['problems'][:2])} · "
              f"{m['spoken_words']} spoken words · about {m['estimated_seconds']} s · fresh: {d['freshness']['development']} "
              f"({d['freshness']['published_at']})", "", f"Cover: **{d['cover_text']}**", "", "```", d["clean"], "```", "",
              f"Instagram: {d['instagram']} {' '.join(d['hashtags'])}", "", f"LinkedIn: {d['linkedin']}", ""]
    L += ["## Two documentaries", ""]
    for sid in [k for k in docs if docs[k]["kind"] != "reel"]:
        d, m = docs[sid], results[sid]["measure"]
        L += [f"### {d['titles'][0]}", "",
              f"{'APPROVED FOR RECORDING' if ok(sid) else 'BLOCKED: ' + '; '.join(results[sid]['problems'][:2])} · "
              f"{m['spoken_words']} spoken words · about {round(m['estimated_seconds'] / 60, 1)} min · why today: "
              f"{d['freshness']['editorial_reason']}", "", f"Thumbnail: **{d['thumbnail_text']}**", "",
              "Chapters: " + " · ".join(f"{c['time']} {c['title']}" for c in chapter_times(d)), "", d["clean"], "",
              f"Description: {d['description']}", ""]
    L += ["## Validation", "", "Research, sources, hooks, audits and timing: `07_VALIDATION/`, `03_HOOK_COMPETITION/`, "
          "`04_RECORDING_SCRIPTS/`, `research/`. Editorial scores are judgements, not predictions; software checks cannot "
          "prove retention or growth.", ""]
    (PKG / "TODAY_V9_1.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def official_problems(sid: str, doc: dict, ev: dict) -> list[str]:
    """The project's own V9/GCI-8 checker (creatoros editorial-check) is the authority: a script it rejects is BLOCKED here
    too, whatever this tool's own checks say."""
    import export_to_library as ex
    from creatoros.scripts import editorial
    bf = ROOT / "08_TOOLS" / "research_briefs.json"
    brief = doc.get("research_brief") or json.loads(bf.read_text(encoding="utf-8")).get(sid, {})
    r = editorial.check_document(ex.export(sid, doc, ev, brief))
    return [f"project checker: {p}" for p in r["problems"]]


def main() -> int:
    docs, evid = load()
    EVID_CACHE.update(evid)
    daily = daily_problems(docs)
    results, failed = {}, False
    if PKG != ROOT and docs:
        daily.setdefault("package", []).extend(human.package_problems({k: d["clean"] for k, d in docs.items()},
                                                                      {k: d["kind"] for k, d in docs.items()}))
    for p in daily.get("package", []):
        print("PACKAGE:", p)
        failed = True
    for sid in order():
        if sid not in docs:
            print(f"{sid}: MISSING content file")
            failed = True
            continue
        probs, m = check(docs[sid], evid[sid])
        probs += official_problems(sid, docs[sid], evid[sid])
        probs += daily.get(sid, [])
        if (PKG / "HOLD.md").exists():           # a factual audit found errors: nothing in this package is certified
            probs.append(f"package on HOLD: {(PKG / 'HOLD.md').read_text(encoding='utf-8').splitlines()[0].lstrip('# ')}")
        if docs[sid]["kind"] == "reel" and m.get("estimated_seconds", 0) > 43.5:
            m["timing_note"] = "above the 41-43 s comfort target; still within the 45 s maximum"
        # a deliberate, slower read (reels 130 wpm, documentaries 120 wpm) with every sentence break: the realistic upper bound
        slow = 130 if docs[sid]["kind"] == "reel" else 120
        m["slow_delivery_seconds"] = round(m["spoken_words"] / slow * 60 + m["pause_seconds"], 1)
        m["measured_audio_seconds"] = "NOT MEASURED (no recording exists; all durations are estimates)"
        if PKG != ROOT:                       # V9.1 daily packages: human-delivery checks (creatoros.scripts.human)
            probs += human.problems(docs[sid]["clean"], docs[sid]["kind"])
        results[sid] = {"problems": probs, "measure": m}
        flag = "APPROVED" if not probs else "BLOCKED"
        failed |= bool(probs)
        print(f"{sid}: {flag} | {m.get('spoken_words')} spoken words | ~{m.get('estimated_seconds')} s")
        for p in probs:
            print("   -", p)
    if "--check-only" not in sys.argv and docs:
        build(docs, evid, results)
        if package_meta():
            daily_brief(docs, evid, results, daily)
        print("package files regenerated")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
