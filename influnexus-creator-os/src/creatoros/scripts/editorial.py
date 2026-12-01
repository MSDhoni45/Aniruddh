"""GCI-8: Global Creator Intelligence V8.0, the creator's owner-locked editorial standard (29 Nov 2026).

Package scheme "v12": required for every package dated 2026-11-30 or later (accepted on 2026-11-29 when a package carries
an `editorial` block). It replaces Storytelling V5.0 (v11) as the scriptwriting standard; V9/V10 production pieces
(recording directions, storyboard, music, handoff) and the tiered verification policy still apply unchanged.

Approval is pass/fail compliance, never a subjective score:
- all 15 storytelling layers, each mapped to the actual script sentence(s) that carry it (no layer may be skipped);
  every spoken sentence carries at least one layer (no filler);
- factual layers cite the claim ids that support them; every script claim has an evidence-register entry
  (publication date, event date, supporting evidence, corroboration, limitations, classification), with the healthcare,
  finance and national-comparison rules;
- at least 15 hooks, covering all 15 hook techniques; the payoff and the hook's promise are written first;
- six quality gates, each pass/fail with evidence: one failed gate blocks delivery;
- proven / unsolved / next / success / could-prevent; predictions phrased conditionally;
- a revision log (weaknesses found, what was rewritten) and a spoken-delivery review;
- short form 90-105 words and 35-45 s; long form 600-750 words (5 min) or 1,200-1,450 (10 min).
The same checks run on long-form scripts and on standalone revisions (`creatoros editorial-check --file`).
"""
from __future__ import annotations

import datetime as dt
import re

from . import lint
from . import storytelling as sv
from . import v9

FRAMEWORK = "GCI-8"
GCI8_FROM = "2026-11-29"          # mandatory from this IST date (the creator: "follow it from right now", 29 Nov 22:2x IST)
ACCEPTED_FROM = "2026-11-29"

LAYERS = ["pattern_interruption", "bold_claim", "credibility", "numerical_specificity", "curiosity_gap", "protagonist",
          "ambition", "impossible_challenge", "conflict_stakes", "mechanism", "unexpected_revelation", "verified_result",
          "future_prediction", "payoff", "follower_conversion"]
CLAIM_LAYERS = ["bold_claim", "credibility", "numerical_specificity", "verified_result"]   # must cite supporting claims
HOOK_TECHNIQUES = ["bold claim + payoff", "numerical claim + payoff", "credibility + numbers",
                   "impossible challenge + solution", "contradiction", "achievement", "personal relevance", "ambition",
                   "discovery", "historical comparison", "counterintuitive result", "prediction versus reality",
                   "hidden mechanism", "unexpected limitation", "future consequence"]
MIN_HOOKS = 15
GATES = {
    "uniqueness": "Meaningful insight beyond the headline",
    "curiosity_continuity": "Compelling reasons to keep watching throughout",
    "proof_before_prediction": "Claims supported; forecasts clearly distinguished",
    "hook_payoff_alignment": "The ending fulfils the opening promise",
    "audience_loyalty": "Distinctive creator identity and a reason to return",
    "professional_storytelling": "Natural rhythm, human connection, emotional progression, clarity, controlled reveals, closure",
}
CLASSIFICATIONS = ["demonstrated achievement", "company-reported result", "prototype", "announcement", "research finding",
                   "forecast", "official statistic", "historical fact"]
HEALTH_STAGES = ["laboratory research", "clinical trial", "regulatory approval", "patient outcomes"]
FINANCE_TYPES = ["historical result", "projection", "proven implementation"]
SERIES = ["The Global Technology Race", "How They Actually Did It", "Beyond the AI Hype", "The Impossible Made Possible",
          "What Nobody Is Explaining", "The Next Engineering Challenge", "Science Fiction Becoming Reality",
          "The Future of Money", "The Future of Healthcare", "Technology That Could Change Your Life"]
FUTURE_KEYS = ["proven", "unsolved", "next_milestone", "success_looks_like", "could_prevent"]
WINDOW_MODES = ["last_24h", "previous_calendar_day"]
BANNED = sorted(set(sv.BANNED_TRANSITIONS + ["you won't believe", "you wont believe", "this changes everything"]))
KINDS = {  # spoken words, seconds (None = from the words at the measured pace), minimum chapters
    "short": {"words": (90, 105), "seconds": (35, 45), "chapters": 0},
    "long_5": {"words": (600, 750), "seconds": (270, 330), "chapters": 3},
    "long_10": {"words": (1200, 1450), "seconds": (540, 660), "chapters": 5},
    "youtube": {"words": (650, 850), "seconds": (280, 400), "chapters": 3},      # V9 default long form: about 5-6 minutes
}
_NUM = re.compile(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|"
                  r"hundred|thousand|million|billion|trillion|half|quarter|percent|twice|double|triple|dozen)\b", re.I)
_CONDITIONAL = re.compile(r"\b(if|could|may|might|would|unless|aims?|plans?|expect\w*|next|whether|target\w*|"
                          r"by 20\d\d|should|hopes?|goal|will need|until)\b", re.I)
_COUNTRIES = re.compile(r"\b(india|china|chinese|indian|united states|america|american|u\.s\.|us|europe|european|eurozone|"
                        r"japan|japanese|korea|korean|taiwan|germany|uk|britain|france|russia|israel|uae|saudi)\b", re.I)
_COMPARE = re.compile(r"\b(than|versus|vs\.?|compared|ahead of|behind|outpac\w*|race)\b", re.I)
_HEALTH = re.compile(r"\b(patients?|clinical|fda|disease|cancer|therapy|treatment|drug|diagnos\w*|surgery|hospital)\b", re.I)
_FINANCE = re.compile(r"\b(revenue|profit|valuation|ipo|shares?|stock|investors?|funding|raised|forecast|projected|earnings)\b",
                      re.I)


def sentences(text: str) -> list[str]:
    from ..editing.align import script_sentences
    return script_sentences(text)


def kind_of(doc: dict) -> str:
    return (doc.get("editorial") or {}).get("kind") or doc.get("kind") or "short"


def spoken_text(doc: dict) -> str:
    if doc.get("chapters"):
        return " ".join(str(c.get("script", "")).strip() for c in doc["chapters"])
    return str(doc.get("script", ""))


def _ints(v) -> list[int]:
    return [x for x in (v if isinstance(v, list) else []) if isinstance(x, int) and not isinstance(x, bool)]


def previous_day_window(date: str) -> dict:
    """The 'yesterday's script' research window: the whole previous IST calendar day."""
    ist = dt.timezone(dt.timedelta(hours=5, minutes=30))
    d = dt.date.fromisoformat(date) - dt.timedelta(days=1)
    a = dt.datetime(d.year, d.month, d.day, tzinfo=ist)
    b = a + dt.timedelta(days=1)
    u = lambda x: x.astimezone(dt.timezone.utc).isoformat(timespec="seconds")
    return {"mode": "previous_calendar_day", "start_utc": u(a), "end_utc": u(b), "start_ist": a.isoformat(timespec="seconds"),
            "end_ist": b.isoformat(timespec="seconds"), "hours": 24}


def claim_problems(claims: list[dict], text: str) -> list[str]:
    """Evidence register: one entry per script claim, with the domain rules."""
    probs = []
    if not claims:
        return ["evidence register: no script claims; every central claim needs an entry"]
    for c in claims:
        cid = c.get("id", "?")
        ev = [e for e in (c.get("evidence") or []) if isinstance(e, dict)]
        if not ev or not all(str(e.get("url", "")).startswith("http") for e in ev):
            probs.append(f"claim {cid}: evidence needs source URLs")
        if ev and not all(e.get("date") for e in ev):
            probs.append(f"claim {cid}: each source needs its publication date")
        if not c.get("event_date"):
            probs.append(f"claim {cid}: event_date (when it happened, separate from when it was published)")
        for k in ("supporting_evidence", "corroboration", "limitations"):
            if len(str(c.get(k, "")).split()) < 2:
                probs.append(f"claim {cid}: {k} (say 'none found' rather than leave it blank)")
        if c.get("classification") not in CLASSIFICATIONS:
            probs.append(f"claim {cid}: classification must be one of {CLASSIFICATIONS}")
        dom = c.get("domain")
        if dom == "healthcare" and c.get("stage") not in HEALTH_STAGES:
            probs.append(f"claim {cid}: healthcare claims state the stage {HEALTH_STAGES}")
        if dom == "finance" and c.get("finance_type") not in FINANCE_TYPES:
            probs.append(f"claim {cid}: finance claims state whether it is a {FINANCE_TYPES}")
        if dom == "national_comparison" and (len(str(c.get("comparability", "")).split()) < 6
                                             or not str(c.get("reporting_periods", "")).strip()):
            probs.append(f"claim {cid}: national comparisons explain comparability (same metric, sector) and reporting_periods")
        if str(c.get("status", "CONFIRMED")).upper() not in ("CONFIRMED", "INDEPENDENTLY REPORTED", "REPORTED"):
            probs.append(f"claim {cid}: status {c.get('status')} is not supported; reject the claim or the story")
    doms = {c.get("domain") for c in claims}
    if len({m.group(0).lower() for m in _COUNTRIES.finditer(text)}) >= 2 and _COMPARE.search(text) \
            and "national_comparison" not in doms:
        probs.append("the script compares countries: mark the comparison claim domain national_comparison with comparability")
    if _HEALTH.search(text) and "healthcare" not in doms:
        probs.append("the script is about health: mark the health claim domain healthcare with its stage")
    if _FINANCE.search(text) and "finance" not in doms:
        probs.append("the script makes a financial claim: mark it domain finance with finance_type")
    return probs


def core_problems(doc: dict, claims: list[dict], chk: dict) -> list[str]:
    """Every GCI-8 check that applies to any script (short, long-form or a standalone revision)."""
    probs = []
    kind = kind_of(doc)
    if kind not in KINDS:
        return [f"editorial.kind must be one of {list(KINDS)}"]
    ed = doc.get("editorial") if isinstance(doc.get("editorial"), dict) else None
    if ed is None:
        return [f"editorial: missing ({FRAMEWORK}: layers, gates, payoff, future, revision log)"]
    text = spoken_text(doc)
    sents = sentences(text)
    n = len(sents)
    ids = {c.get("id") for c in claims}
    # length and duration (V9: spoken words with numbers and acronyms expanded; checked in v9.problems)
    strict = v9.applies(doc)
    lo, hi = KINDS[kind]["words"]
    if not strict and not lo <= chk["words"] <= hi:
        probs.append(f"{chk['words']} spoken words; {kind} needs {lo}-{hi}")
    slo, shi = KINDS[kind]["seconds"]
    if not strict and not slo <= chk["seconds"] <= shi:
        probs.append(f"about {chk['seconds']} s; {kind} needs {slo}-{shi} s at a natural pace")
    # payoff first, hook promise
    for k in ("payoff", "hook_promise"):
        if len(str(ed.get(k, "")).split()) < 6:
            probs.append(f"editorial.{k}: write it out before choosing the hook")
    if ed.get("payoff_decided_before_hook") is not True:
        probs.append("editorial.payoff_decided_before_hook: decide the payoff first, then choose the hook")
    # hooks
    hooks = doc.get("hooks") or []
    if len(hooks) < MIN_HOOKS:
        probs.append(f"evaluate at least {MIN_HOOKS} distinct hooks ({len(hooks)} given)")
    if len({str(h.get('text', '')).strip().lower() for h in hooks}) < len(hooks):
        probs.append("hooks must be distinct")
    missing = [t for t in HOOK_TECHNIQUES if t not in {h.get("technique") for h in hooks}]
    if missing:
        probs.append(f"hooks: test every technique; missing {missing}")
    hook = str(doc.get("hook", "")).strip()
    if hook not in {str(h.get("text", "")).strip() for h in hooks}:
        probs.append("the chosen hook must be one of the evaluated hooks")
    if not text.strip().startswith(hook):
        probs.append("the script must open with the chosen hook")
    if len(sv.opening_phrase(hook).split()) > sv.MAX_OPENING_PHRASE_WORDS:
        probs.append("the hook's opening phrase must land within about two seconds (8 words or fewer)")
    # banned phrases and generic calls to action
    low = re.sub(r"\s+", " ", text.lower().replace("’", "'"))
    probs += [f"empty phrase in the script: '{b}'" for b in BANNED if b in low]
    probs += [f"generic call to action: '{c}'" for c in sv.GENERIC_CTAS if c in low]
    # the 15 layers, mapped to real sentences
    layers = ed.get("layers") if isinstance(ed.get("layers"), dict) else {}
    covered = set()
    for k in LAYERS:
        L = layers.get(k) if isinstance(layers.get(k), dict) else None
        ss = _ints((L or {}).get("sentences"))
        if not L or not ss:
            probs.append(f"layer {k}: map it to the script sentence numbers that carry it (no layer may be skipped)")
            continue
        if any(not 1 <= s <= n for s in ss):
            probs.append(f"layer {k}: sentence numbers {ss} are outside 1-{n}")
            continue
        covered |= set(ss)
        if len(str(L.get("how", "")).split()) < 4:
            probs.append(f"layer {k}: say how those sentences deliver it")
        quoted = " ".join(sents[s - 1] for s in ss)
        if k in CLAIM_LAYERS:
            cl = L.get("claims") if isinstance(L.get("claims"), list) else []
            if not cl or any(c not in ids for c in cl):
                probs.append(f"layer {k}: cite the supporting script claim ids {sorted(ids)}")
        if k == "numerical_specificity" and not _NUM.search(quoted):
            probs.append("layer numerical_specificity: the mapped sentence has no number")
        if k == "future_prediction" and not _CONDITIONAL.search(quoted):
            probs.append("layer future_prediction: phrase the prediction conditionally (if, could, next, aims...)")
        if k == "pattern_interruption" and 1 not in ss:
            probs.append("layer pattern_interruption: it must be the opening sentence")
        tail = max(2, round(n * 0.25)) if kind == "short" else max(3, round(n * 0.1))
        if k in ("payoff", "follower_conversion") and max(ss) < n - tail + 1:
            probs.append(f"layer {k}: it belongs in the closing sentences (it is at {ss} of {n})")
    if kind == "short" and n and layers:
        idle = [i for i in range(1, n + 1) if i not in covered]
        if idle:
            probs.append(f"sentences {idle} carry no layer: every sentence must advance the narrative")
    vr = _ints((layers.get("verified_result") or {}).get("sentences")) if isinstance(layers.get("verified_result"), dict) else []
    fp = _ints((layers.get("future_prediction") or {}).get("sentences")) if isinstance(layers.get("future_prediction"), dict) else []
    if vr and fp and min(fp) < min(vr):
        probs.append("proof before prediction: the verified result must come before the future prediction")
    # curiosity renewals
    ren = ed.get("curiosity_renewals") if isinstance(ed.get("curiosity_renewals"), list) else []
    good = [r for r in ren if isinstance(r, dict) and isinstance(r.get("sentence"), int) and 1 < r["sentence"] < n
            and r.get("type") in sv.MICRO_HOOK_TYPES]
    need = 2 if kind == "short" else 2 * max(1, len(doc.get("chapters") or []))
    if len(good) < need:
        probs.append(f"editorial.curiosity_renewals: at least {need} mid-script renewals {{sentence, type from {sv.MICRO_HOOK_TYPES}}}")
    # future milestones, series, follow-up honesty
    fut = ed.get("future") if isinstance(ed.get("future"), dict) else {}
    miss = [k for k in FUTURE_KEYS if len(str(fut.get(k, "")).split()) < 3]
    if miss:
        probs.append(f"editorial.future: state {miss}")
    if ed.get("series") not in SERIES:
        probs.append(f"editorial.series must be one of {SERIES}")
    if len(str(ed.get("return_reason", "")).split()) < 6:
        probs.append("editorial.return_reason: the distinctive reason this viewer should come back")
    nl = ed.get("next_loop") if isinstance(ed.get("next_loop"), dict) else {}
    if sv._EPISODE.search(text) and nl.get("tracked") is not True:
        probs.append("the script promises future coverage: add it to the follow-up register (next_loop.tracked: true)")
    # six gates: pass/fail with evidence; one failure blocks delivery
    gates = ed.get("gates") if isinstance(ed.get("gates"), dict) else {}
    for k, q in GATES.items():
        g = gates.get(k)
        if not isinstance(g, dict) or not isinstance(g.get("pass"), bool) or len(str(g.get("evidence", "")).split()) < 8:
            probs.append(f"gate {k} ({q}): needs {{pass, evidence: what in the script shows it}}")
        elif not g["pass"]:
            probs.append(f"gate {k} FAILED ({g['evidence']}): revise before delivery")
    # the workflow actually ran: weaknesses found, rewrites made, spoken delivery reviewed
    rl = ed.get("revision_log") if isinstance(ed.get("revision_log"), list) else []
    if not rl or any(not isinstance(r, dict) or len(str(r.get("weakness", "")).split()) < 3
                     or len(str(r.get("change", "")).split()) < 3 for r in rl):
        probs.append("editorial.revision_log: at least one {weakness, change} from the identify-rewrite-revalidate pass")
    if len(str(ed.get("spoken_review", "")).split()) < 8:
        probs.append("editorial.spoken_review: read it aloud; note rhythm, pauses and any line that trips")
    if not isinstance(ed.get("limitations"), list):
        probs.append("editorial.limitations: a list of unresolved limitations (empty only if there are none)")
    if ed.get("window_mode", "last_24h") not in WINDOW_MODES:
        probs.append(f"editorial.window_mode must be one of {WINDOW_MODES}")
    # long form: chapters, guidance and YouTube copy
    if kind != "short":
        ch = doc.get("chapters") or []
        if len(ch) < KINDS[kind]["chapters"]:
            probs.append(f"{kind}: at least {KINDS[kind]['chapters']} chapters")
        for i, c in enumerate(ch, 1):
            for k in ("title", "script", "recording_guidance", "loop"):
                if len(str(c.get(k, "")).split()) < (2 if k == "title" else 4):
                    probs.append(f"chapter {i}: {k}")
        for k, m in (("youtube_title", 3), ("thumbnail_headline", 2), ("description", 40)):
            if len(str(doc.get(k, "")).split()) < m:
                probs.append(f"long form needs {k}")
        if not ed.get("counterarguments"):
            probs.append("long form needs editorial.counterarguments (the strongest objection and the evidence on it)")
    probs += claim_problems(claims, text)
    if strict:
        probs += v9.problems(doc, claims, text, kind)
    return probs


def package_problems(p: dict, chk: dict) -> list[str]:
    """GCI-8 on a daily package: the core checks plus the short-form delivery items."""
    claims = [c for c in p["factcheck"]["claims"] if c.get("in_script")]
    probs = core_problems({**p, "_package": True, "editorial": {"kind": "short", **(p.get("editorial") or {})}}
                          if p.get("editorial") else p, claims, chk)
    tags = (p.get("instagram") or {}).get("hashtags") or []
    if not 3 <= len(tags) <= 5:
        probs.append(f"instagram hashtags: 3-5 relevant ones ({len(tags)} given)")
    if len(str((p.get("linkedin") or {}).get("caption", "")).split()) < 25:
        probs.append("linkedin.caption: a professional LinkedIn caption (25+ words)")
    ed = p.get("editorial") or {}
    if ed.get("window_mode") == "previous_calendar_day":
        w, want = p.get("research_window") or {}, previous_day_window(p["date"])
        if str(w.get("start_utc", ""))[:16] != want["start_utc"][:16] or str(w.get("end_utc", ""))[:16] != want["end_utc"][:16]:
            probs.append(f"yesterday's script: research_window must be the previous IST calendar day "
                         f"({want['start_ist']} to {want['end_ist']})")
    return probs


def check_document(doc: dict) -> dict:
    """Standalone check for a long-form script or a revised script (`creatoros editorial-check --file`)."""
    text = spoken_text(doc)
    kind = kind_of(doc)
    chk = lint.check(text, doc.get("language", "english"), "v12")
    probs = list(chk["problems"]) if kind == "short" else [x for x in chk["problems"] if "hard maximum" not in x]
    if v9.applies(doc):
        probs = [x for x in probs if "hard maximum" not in x]     # V9 times the expanded spoken words instead
    claims = list(doc.get("claims") or [])
    probs += core_problems(doc, claims, chk)
    rec = record(doc, chk, probs, claims)
    if v9.applies(doc):
        rec["compliance"] = v9.compliance(doc, claims, text, probs)
    return {"approved": not probs, "problems": probs, "record": rec}


def record(doc: dict, chk: dict, probs: list[str], claims: list[dict]) -> dict:
    """The compact validation record kept with every script."""
    ed = doc.get("editorial") or {}
    sents = sentences(spoken_text(doc))
    layers = ed.get("layers") or {}
    lmap = {k: {"sentences": _ints((layers.get(k) or {}).get("sentences")) if isinstance(layers.get(k), dict) else [],
                "text": [sents[s - 1] for s in _ints((layers.get(k) or {}).get("sentences") if isinstance(layers.get(k), dict) else [])
                         if 1 <= s <= len(sents)]} for k in LAYERS}
    gates = {k: (ed.get("gates") or {}).get(k, {}).get("pass") if isinstance((ed.get("gates") or {}).get(k), dict) else None
             for k in GATES}
    hooks = doc.get("hooks") or []
    return {"framework": FRAMEWORK, "kind": kind_of(doc), "approved": not probs,
            "layers_satisfied": sum(1 for v in lmap.values() if v["sentences"]), "layers": lmap,
            "gates_passed": sum(1 for v in gates.values() if v is True), "gates": gates,
            "hooks_evaluated": len(hooks), "hook_techniques": sorted({h.get("technique") for h in hooks if h.get("technique")}),
            "chosen_hook": doc.get("hook"), "payoff": ed.get("payoff"), "words": chk["words"], "seconds": chk["seconds"],
            "evidence": [{"claim": c.get("id"), "classification": c.get("classification"), "event_date": c.get("event_date"),
                          "sources": [{"url": e.get("url"), "date": e.get("date"), "access": e.get("access")}
                                      for e in (c.get("evidence") or []) if isinstance(e, dict)]} for c in claims],
            "series": ed.get("series"), "future": ed.get("future"), "revision_log": ed.get("revision_log"),
            "limitations": ed.get("limitations"), "problems": probs}


def summary_lines(rec: dict) -> list[str]:
    c = rec.get("compliance")
    if c:                                             # V9 individual compliance summary (full report: compliance.md)
        return [f"- **{c['approval']}**", f"- Storytelling compliance: {c['storytelling']}",
                f"- Quality gates: {c['quality_gates']}", f"- Hooks evaluated: {c['hooks_evaluated']}",
                f"- Factual verification: {c['factual_verification']}",
                f"- Spoken-word count: {c['spoken_words']} (written {c['written_words']})",
                f"- Estimated recording duration: about {c['estimated_seconds']} s ({c['estimated_range'][0]}-{c['estimated_range'][1]} s; estimated, not measured)",
                f"- Remaining blockers: {'; '.join(c['blockers']) or 'none'}",
                "- Rule-by-rule and gate-by-gate report with the sentences quoted: `compliance.md`"]
    g = ", ".join(f"{k.replace('_', ' ')} {'PASS' if v else 'FAIL'}" for k, v in rec["gates"].items())
    return [f"- Framework: {rec['framework']} ({'APPROVED' if rec['approved'] else 'NOT APPROVED'})",
            f"- Storytelling layers: {rec['layers_satisfied']}/15, each mapped to script sentences (validation.json)",
            f"- Quality gates: {rec['gates_passed']}/6 ({g})",
            f"- Hooks evaluated: {rec['hooks_evaluated']} across {len(rec['hook_techniques'])}/15 techniques",
            f"- Evidence: {len(rec['evidence'])} claim(s), each with sources, publication and event dates",
            f"- Length: {rec['words']} words, about {rec['seconds']} s",
            f"- Revisions: " + "; ".join(f"{r.get('weakness')} → {r.get('change')}" for r in (rec.get("revision_log") or [])),
            f"- Unresolved limitations: " + ("; ".join(rec.get("limitations") or []) or "none")]


def story_record(p: dict, rec: dict) -> dict:
    ed = p["editorial"]
    chosen = next((h for h in p["hooks"] if h.get("text", "").strip() == p["hook"].strip()), {})
    return {"date": p["date"], "slug": p["slug"], "topic": p["topic"], "framework": FRAMEWORK, "series": ed["series"],
            "hook": p["hook"], "hook_technique": chosen.get("technique"), "payoff": ed["payoff"],
            "next_loop": ed.get("next_loop"), "next_milestone": ed["future"]["next_milestone"],
            "window_mode": ed.get("window_mode", "last_24h"), "words": rec["words"], "seconds": rec["seconds"],
            "state": "approved" if rec["approved"] else "drafted"}
