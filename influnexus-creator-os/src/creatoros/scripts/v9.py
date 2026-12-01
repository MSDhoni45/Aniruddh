"""V9: Global AI & Technology Creator Operating System (the creator's execution contract, 1 Dec 2026).

Layered on GCI-8 (editorial.py). The rules, gates, hook types, topic dimensions and research questions are loaded from the
version-controlled files in `editorial/` so that the policy and the validator cannot drift apart. V9 adds:
- a 15-hook competition: every hook type, each hook scored on the 8 V9 criteria; misleading hooks are rejected and the
  chosen hook must be the strongest non-misleading one;
- deterministic spoken-word counting (numbers, percentages, years and acronyms expanded as spoken) and a duration range;
- the 12-question research brief and the 13-dimension topic score;
- an evidence register with source type, independence (independently verified vs self-reported) and numeric traceability;
- delivery items (cover headline, captions, hashtags, vocal guidance; YouTube title, thumbnail, description, chapters);
- an individual compliance report, and approved/draft routing with a revision retry limit.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache

from .. import config

V9_FROM = "2026-12-01"            # mandatory for packages from this IST date, and for every standalone script document
MAX_FAILED_ATTEMPTS = 3           # failed revalidations of one script before the angle must change or a blocker is disclosed
SPEAKING_RATE = (130, 160)        # words per minute: a realistic range; 140 is the planning midpoint
PLANNING_WPM = 140
PAUSE_PER_SENTENCE = 0.35
DELIVERY_SHORT = ["cover_headline", "instagram_caption", "linkedin_caption", "hashtags", "vocal_guidance", "series"]
DELIVERY_YOUTUBE = ["youtube_title", "thumbnail_headline", "description", "hashtags", "vocal_guidance", "chapters"]
INDEPENDENCE = ["independently verified", "self-reported"]
SPOKEN_REVIEW = ["written review", "audio test"]
SAID_AS_WORDS = {"NASA", "NATO", "ISRO", "OPEC", "UNESCO", "NAND", "DRAM", "LIDAR", "RAM", "ROM", "SIM", "GIF", "JPEG",
                 "SaaS", "ASIC", "CERN", "ESA", "JAXA", "DARPA", "FIFA", "UNICEF", "COVID", "LASER", "RADAR", "SONAR", "SpaceX"}


@lru_cache(maxsize=None)
def policy(name: str) -> dict:
    return json.loads(config.path("editorial", name).read_text(encoding="utf-8"))


def rule_ids() -> list[str]:
    return [r["id"] for r in policy("storytelling-rules.json")["rules"]]


def gate_ids() -> list[str]:
    return [g["id"] for g in policy("quality-gates.json")["gates"]]


def hook_types() -> list[str]:
    return [h["id"] for h in policy("hook-competition.json")["hook_types"]]


def hook_criteria() -> list[str]:
    return policy("hook-competition.json")["criteria"]


def topic_dimensions() -> list[str]:
    return policy("topic-scoring.json")["dimensions"]


def brief_questions() -> dict:
    return policy("research-brief.json")["questions"]


# ---- deterministic spoken-word counting -----------------------------------------------------------------------------

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def int_words(n: int) -> list[str]:
    """English words for a non-negative integer (hyphenated tens count as one word: 'twenty-six')."""
    if n < 20:
        return [_ONES[n]]
    if n < 100:
        return [_TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else "")]
    if n < 1000:
        return [_ONES[n // 100], "hundred"] + (int_words(n % 100) if n % 100 else [])
    for size, name in ((10 ** 12, "trillion"), (10 ** 9, "billion"), (10 ** 6, "million"), (1000, "thousand")):
        if n >= size:
            return int_words(n // size) + [name] + (int_words(n % size) if n % size else [])
    return []


def number_words(tok: str) -> list[str]:
    """How a numeric token is spoken: 11,000 -> eleven thousand; 2026 -> twenty twenty-six; 3.5 -> three point five; 44% -> forty-four percent."""
    pct = tok.endswith("%")
    core = tok.rstrip("%").lstrip("$€£₹")
    money = tok[:1] in "$€£₹"
    m = re.fullmatch(r"(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?(st|nd|rd|th|s|x|k|m|b|bn)?", core, re.I)
    if not m:
        return [tok]
    whole, frac, suf = int(m.group(1).replace(",", "")), m.group(2), (m.group(3) or "").lower()
    if "," not in m.group(1) and not frac and not pct and not money and 1100 <= whole <= 2099 and whole % 100 and suf in ("", "s"):
        words = int_words(whole // 100) + int_words(whole % 100) if whole % 100 >= 10 else int_words(whole // 100) + ["oh"] + int_words(whole % 100)
    else:
        words = int_words(whole)
        if frac:
            words += ["point"] + [_ONES[int(d)] for d in frac]
    if suf in ("k",):
        words += ["thousand"]
    elif suf in ("m",):
        words += ["million"]
    elif suf in ("b", "bn"):
        words += ["billion"]
    elif suf == "x":
        words += ["times"]
    if pct:
        words += ["percent"]
    if money:
        words += ["dollars" if tok[0] == "$" else "euros" if tok[0] == "€" else "pounds" if tok[0] == "£" else "rupees"]
    return words


def spoken_tokens(text: str) -> list[str]:
    out = []
    for raw in re.findall(r"[^\s—–]+", text):
        tok = raw.strip(".,;:!?\"'()[]“”‘’")
        if not tok:
            continue
        if re.search(r"\d", tok):
            for part in re.split(r"[-/]", tok):           # 24/7, 2025-26
                if part:
                    out += number_words(part)
        elif re.fullmatch(r"[A-Z]{2,6}s?", tok) and tok.rstrip("s") not in SAID_AS_WORDS:
            out += list(tok.rstrip("s"))                  # spelled out: AI -> A I; GPUs -> G P U
        else:
            out.append(tok)
    return out


def measure(text: str) -> dict:
    """Written and spoken word counts and an estimated duration range (never a measured recording time)."""
    from ..editing.align import script_sentences
    written = len(re.findall(r"[^\s—–]+", text))
    spoken = len(spoken_tokens(text))
    pauses = PAUSE_PER_SENTENCE * max(len(script_sentences(text)) - 1, 0)
    est = lambda wpm: round(spoken / wpm * 60 + pauses, 1)
    return {"written_words": written, "spoken_words": spoken, "seconds": est(PLANNING_WPM),
            "seconds_range": [est(SPEAKING_RATE[1]), est(SPEAKING_RATE[0])],
            "basis": f"estimated: spoken words ÷ {PLANNING_WPM} wpm × 60 plus {PAUSE_PER_SENTENCE}s per sentence break "
                     f"(range {SPEAKING_RATE[0]}-{SPEAKING_RATE[1]} wpm); not a measured recording"}


LENGTH = {"short": ((90, 105), (35, 45)), "youtube": ((650, 850), (280, 400)),
          "long_5": ((650, 850), (280, 400)), "long_10": ((1200, 1450), (540, 660))}


# ---- the V9 checks --------------------------------------------------------------------------------------------------

def applies(doc: dict) -> bool:
    ed = doc.get("editorial") or {}
    return ed.get("framework") == "V9" or str(doc.get("date", "")) >= V9_FROM


def hook_problems(doc: dict) -> list[str]:
    probs, hooks, crit = [], doc.get("hooks") or [], hook_criteria()
    totals = []
    for h in hooks:
        sc = h.get("scores") if isinstance(h.get("scores"), dict) else {}
        bad = [c for c in crit if not isinstance(sc.get(c), (int, float)) or not 0 <= sc[c] <= 10]
        if bad:
            probs.append(f"hook '{str(h.get('text', ''))[:30]}': score {bad} (0-10)")
            continue
        if not isinstance(h.get("misleading"), bool):
            probs.append(f"hook '{str(h.get('text', ''))[:30]}': state misleading true/false")
            continue
        totals.append((sum(sc[c] for c in crit), h))
    chosen = next((h for h in hooks if str(h.get("text", "")).strip() == str(doc.get("hook", "")).strip()), None)
    if chosen is None or probs:
        return probs
    if chosen.get("misleading"):
        probs.append("the chosen hook is marked misleading: reject it regardless of engagement potential")
    if chosen["scores"]["factual_defensibility"] < 8:
        probs.append("the chosen hook's factual_defensibility is under 8: choose a defensible hook")
    eligible = [(t, h) for t, h in totals if not h.get("misleading") and h["scores"]["factual_defensibility"] >= 8]
    if eligible and sum(chosen["scores"][c] for c in crit) < max(t for t, _ in eligible):
        probs.append("the chosen hook is not the strongest eligible hook in the competition: pick the top total or rescore honestly")
    return probs


_DIGITS = re.compile(r"\d[\d,]*(?:\.\d+)?")


def evidence_problems(doc: dict, claims: list[dict], text: str) -> list[str]:
    """V9 register checks plus the repository's tiered verification gate (search excerpts never verify a claim; every
    central claim needs a source opened directly; extraordinary claims need primary and independent confirmation)."""
    from ..factcheck import evidence as ev
    probs = []
    if not doc.get("_package"):                      # daily packages already run the gate in the readiness check
        for c in claims:
            for i, it in enumerate(c.get("evidence") or []):
                probs += [f"claim {c.get('id')}: {x}" for x in ev.item_problems(it, i)]
            probs += [f"verification: {r}" for r in ev.gate(c, str(doc.get("date") or V9_FROM), extraordinary_rule=True)]
    for c in claims:
        if c.get("independence") not in INDEPENDENCE:
            probs.append(f"claim {c.get('id')}: independence must be one of {INDEPENDENCE}")
        for e in c.get("evidence") or []:
            if isinstance(e, dict) and not (e.get("kind") or e.get("source_type")):
                probs.append(f"claim {c.get('id')}: each source needs its source type (kind)")
                break
    pool = " ".join(" ".join([str(c.get("text", "")), str(c.get("supporting_evidence", ""))]) for c in claims).replace(",", "")
    for n in sorted({m.group(0).rstrip(",") for m in _DIGITS.finditer(text)}):
        if n.replace(",", "") not in pool:
            probs.append(f"number {n} in the script has no traceable source in the evidence register")
    return probs


def problems(doc: dict, claims: list[dict], text: str, kind: str) -> list[str]:
    ed = doc.get("editorial") or {}
    probs = []
    m = measure(text)
    (wlo, whi), (slo, shi) = LENGTH.get(kind, LENGTH["short"])
    if not wlo <= m["spoken_words"] <= whi:
        probs.append(f"{m['spoken_words']} spoken words (numbers and acronyms expanded); {kind} needs {wlo}-{whi}")
    if not slo <= m["seconds"] <= shi:
        probs.append(f"estimated {m['seconds']} s; {kind} needs about {slo}-{shi} s")
    probs += hook_problems(doc)
    rb = ed.get("research_brief") if isinstance(ed.get("research_brief"), dict) else {}
    miss = [k for k in brief_questions() if len(str(rb.get(k, "")).split()) < 2]
    if miss:
        probs.append(f"editorial.research_brief: answer {miss} ('unknown' rather than a guess)")
    ts = ed.get("topic_scores") if isinstance(ed.get("topic_scores"), dict) else {}
    bad = [k for k in topic_dimensions() if not isinstance(ts.get(k), (int, float)) or not 0 <= ts[k] <= 10]
    if bad:
        probs.append(f"editorial.topic_scores: score {bad} from 0 to 10 (editorial judgement)")
    layers = ed.get("layers") if isinstance(ed.get("layers"), dict) else {}
    thin = [k for k in rule_ids() if isinstance(layers.get(k), dict) and len(str(layers[k].get("how", "")).split()) < 6]
    if thin:
        probs.append(f"rules {thin}: explain how each contributes meaningfully (mentioning it is not enough)")
    if ed.get("spoken_review_method") not in SPOKEN_REVIEW:
        probs.append(f"editorial.spoken_review_method: {SPOKEN_REVIEW} (never claim an audio test that did not happen)")
    elif ed["spoken_review_method"] == "audio test" and not str(ed.get("audio_evidence", "")).strip():
        probs.append("an audio test needs audio_evidence (a file or measured timing); otherwise say 'written review'")
    if len(ed.get("revision_log") or []) > 6:
        probs.append("more than 6 revisions: change the angle or disclose the blocker instead of looping")
    need = DELIVERY_SHORT if kind == "short" else DELIVERY_YOUTUBE
    if doc.get("_package"):                         # daily packages carry their delivery items in package fields
        need = []
    for k in need:
        v = doc.get(k) if k != "series" else ed.get("series")
        if not v or (isinstance(v, str) and len(v.split()) < (25 if k == "linkedin_caption" else 1)):
            probs.append(f"delivery: {k}")
    if not doc.get("_package") and not 3 <= len(doc.get("hashtags") or []) <= 5:
        probs.append("delivery: 3-5 relevant hashtags")
    probs += evidence_problems(doc, claims, text)
    return probs


# ---- the individual compliance report -------------------------------------------------------------------------------

def compliance(doc: dict, claims: list[dict], text: str, probs: list[str]) -> dict:
    from ..editing.align import script_sentences
    ed = doc.get("editorial") or {}
    sents = script_sentences(text)
    rules = {r["id"]: r for r in policy("storytelling-rules.json")["rules"]}
    gates = {g["id"]: g for g in policy("quality-gates.json")["gates"]}
    layers = ed.get("layers") or {}
    rule_rows = []
    for rid, r in rules.items():
        L = layers.get(rid) if isinstance(layers.get(rid), dict) else {}
        ss = [s for s in (L.get("sentences") or []) if isinstance(s, int) and 1 <= s <= len(sents)]
        failed = [p for p in probs if rid in p]
        rule_rows.append({"rule": r["number"], "id": rid, "title": r["title"], "sentences": ss,
                          "text": [sents[s - 1] for s in ss], "contribution": L.get("how", ""),
                          "pass": bool(ss) and not failed})
    gate_rows = []
    for gid, g in gates.items():
        a = (ed.get("gates") or {}).get(gid) or {}
        gate_rows.append({"gate": g["number"], "id": gid, "title": g["title"], "pass": a.get("pass") is True and not any(gid in p for p in probs),
                          "evidence": a.get("evidence", "")})
    crit = hook_criteria()
    hooks = [{"text": h.get("text"), "type": h.get("technique"), "total": sum((h.get("scores") or {}).get(c, 0) for c in crit),
              "misleading": h.get("misleading"), "chosen": str(h.get("text", "")).strip() == str(doc.get("hook", "")).strip()}
             for h in doc.get("hooks") or []]
    covered = {h["type"] for h in hooks if h["type"] in hook_types()}
    m = measure(text)
    fact = "SUPPORTED" if not any("claim" in p or "number" in p or "evidence" in p for p in probs) else "NOT SUPPORTED"
    approved = not probs
    return {"framework": "V9", "rules": rule_rows, "storytelling": f"{sum(r['pass'] for r in rule_rows)}/15",
            "gates": gate_rows, "quality_gates": f"{sum(g['pass'] for g in gate_rows)}/6",
            "hooks": hooks, "hooks_evaluated": f"{len(covered)}/15", "factual_verification": fact,
            "claims": [{"id": c.get("id"), "status": c.get("status"), "independence": c.get("independence"),
                        "classification": c.get("classification"),
                        "sources": [{"url": e.get("url"), "date": e.get("date"), "type": e.get("kind") or e.get("source_type"),
                                     "access": e.get("access")} for e in (c.get("evidence") or []) if isinstance(e, dict)]}
                       for c in claims],
            "spoken_words": m["spoken_words"], "written_words": m["written_words"], "estimated_seconds": m["seconds"],
            "estimated_range": m["seconds_range"], "duration_basis": m["basis"],
            "spoken_review": f"{ed.get('spoken_review_method', 'unstated')}: {ed.get('spoken_review', '')}",
            "blockers": probs, "approval": "APPROVED FOR RECORDING" if approved else "NOT APPROVED: RETURNED TO REVISION"}


def compliance_markdown(c: dict, title: str) -> str:
    L = [f"# V9 compliance report: {title}", "", f"**{c['approval']}**", "",
         f"- Storytelling compliance: {c['storytelling']}", f"- Quality gates: {c['quality_gates']}",
         f"- Hooks evaluated: {c['hooks_evaluated']}", f"- Factual verification: {c['factual_verification']}",
         f"- Spoken-word count: {c['spoken_words']} (written {c['written_words']})",
         f"- Estimated recording duration: about {c['estimated_seconds']} s (range {c['estimated_range'][0]}-{c['estimated_range'][1]} s; {c['duration_basis']})",
         f"- Spoken review: {c['spoken_review']}",
         f"- Remaining blockers: {'; '.join(c['blockers']) if c['blockers'] else 'none'}", "", "## The 15 storytelling rules", ""]
    for r in c["rules"]:
        L.append(f"**{r['rule']} {r['title']}: {'PASS' if r['pass'] else 'FAIL'}** (sentence {', '.join(map(str, r['sentences'])) or 'none'})")
        for t in r["text"]:
            L.append(f"> {t}")
        L += [f"{r['contribution']}", ""]
    L += ["## The six quality gates", ""]
    for g in c["gates"]:
        L += [f"**{g['gate']} {g['title']}: {'PASS' if g['pass'] else 'FAIL'}**", g["evidence"], ""]
    L += ["## Hook competition", "", "| Type | Hook | Total /80 | Misleading | Chosen |", "|---|---|---|---|---|"]
    for h in sorted(c["hooks"], key=lambda h: -h["total"]):
        L.append(f"| {h['type']} | {h['text']} | {h['total']} | {'yes' if h['misleading'] else 'no'} | {'✔' if h['chosen'] else ''} |")
    L += ["", "## Evidence register", ""]
    for cl in c["claims"]:
        L.append(f"- {cl['id']}: {cl['status']}, {cl['independence']}, {cl['classification']}")
        for s in cl["sources"]:
            L.append(f"  - {s['url']} ({s['type']}; {s['date']}; {s['access']})")
    return "\n".join(L) + "\n"


# ---- approved / draft routing for standalone scripts -----------------------------------------------------------------

def route(doc: dict, result: dict, compliance_md: str) -> dict:
    """Write a standalone script to library/approved/SLUG or library/drafts/SLUG. A failed script never sits in approved/;
    the third failed revalidation of one slug requires a new angle or a disclosed blocker."""
    import shutil
    slug = re.sub(r"[^a-z0-9-]+", "-", str(doc.get("slug") or "untitled").lower()).strip("-")
    approved, drafts = config.path("library", "approved", slug), config.path("library", "drafts", slug)
    audit = config.path("audits", f"{slug}.jsonl")
    audit.parent.mkdir(parents=True, exist_ok=True)
    prior = [json.loads(x) for x in audit.read_text(encoding="utf-8").splitlines() if x.strip()] if audit.exists() else []
    import datetime as dt
    row = {"at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "approved": result["approved"],
           "problems": result["problems"]}
    fails = sum(1 for r in prior if not r["approved"]) + (0 if result["approved"] else 1)
    with open(audit, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    target, other = (approved, drafts) if result["approved"] else (drafts, approved)
    shutil.rmtree(other, ignore_errors=True)
    target.mkdir(parents=True, exist_ok=True)
    (target / "script.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (target / "compliance.md").write_text(compliance_md, encoding="utf-8")
    (target / "validation.json").write_text(json.dumps(result["record"], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    note = None
    if not result["approved"] and fails >= MAX_FAILED_ATTEMPTS:
        note = (f"{fails} failed revalidations of '{slug}': stop looping; change the angle (keep the requested topic where "
                "evidence allows) or disclose the blocker")
    return {"folder": str(target), "failed_attempts": fails, "retry_limit": note}
