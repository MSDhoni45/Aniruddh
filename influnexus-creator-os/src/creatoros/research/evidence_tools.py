"""Deterministic evidence tools (token policy, Dec 2026): work that LLM agents used to do by re-opening pages.

  fetch(url)                 page text from a local cache (.cache/pages/), fetched once per TTL
  verify_quotes(pkg)         every evidence quote checked verbatim against the page it cites (MATCH / MISSING / UNREACHABLE)
  timestamps(pkg)            publication time read from each freshness source's own metadata
  traction(pkg)              public Hacker News points/comments per story (Algolia API); Reddit and X stay UNKNOWN

No model is involved. An LLM fact-check is then only needed for what a string match cannot judge: MISSING quotes and
whether a script sentence fairly represents its quote.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

CACHE = Path(__file__).resolve().parents[3] / ".cache" / "pages"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"}
TTL_HOURS = 24
_META = [r'"datePublished"\s*:\s*"([^"]+)"', r'article:published_time"\s*content="([^"]+)"', r'"postDateTime"\s*:\s*"([^"]+)"',
         r'<meta[^>]+name="(?:date|publish-date|pubdate)"[^>]+content="([^"]+)"', r'<time[^>]*datetime="([^"]+)"']


def _key(url: str) -> str:
    return hashlib.sha256(url.encode()).hexdigest()[:24]


def _text(raw: str) -> str:
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw))).strip()


def fetch(url: str, ttl_hours: int = TTL_HOURS, opener=None) -> dict:
    """{url, status, fetched_utc, text, published_meta, cached}. One network call per URL per TTL."""
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / f"{_key(url)}.json"
    if f.exists():
        rec = json.loads(f.read_text(encoding="utf-8"))
        age = dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(rec["fetched_utc"])
        if age < dt.timedelta(hours=ttl_hours):
            return {**rec, "cached": True}
    status, raw = 0, ""
    try:
        if url.lower().endswith(".pdf"):
            raise ValueError("pdf")
        r = (opener or urllib.request.urlopen)(urllib.request.Request(url, headers=UA), timeout=30)
        status, raw = r.status, r.read(6_000_000).decode("utf-8", "ignore")
    except ValueError:
        status, raw = _pdf(url)
    except Exception as e:  # noqa: BLE001 - an unreachable page is a result, not a crash
        status = getattr(e, "code", 0) or 0
    meta = sorted({m for p in _META for m in re.findall(p, raw)})[:5]
    rec = {"url": url, "status": status, "fetched_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
           "text": _text(raw) if not url.lower().endswith(".pdf") else raw, "published_meta": meta}
    f.write_text(json.dumps(rec), encoding="utf-8")
    return {**rec, "cached": False}


def _pdf(url: str) -> tuple[int, str]:
    import subprocess
    import tempfile
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)
        with tempfile.NamedTemporaryFile(suffix=".pdf") as t:
            t.write(r.read(30_000_000))
            t.flush()
            out = subprocess.run(["pdftotext", t.name, "-"], capture_output=True, text=True, timeout=60).stdout
        return r.status, re.sub(r"\s+", " ", out)
    except Exception as e:  # noqa: BLE001
        return getattr(e, "code", 0) or 0, ""


def _norm(s: str) -> str:
    s = s.lower().translate(str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", " ": " "}))
    s = re.sub(r"\[\s*\d+\s*\]", " ", s)            # footnote markers such as [2]
    s = re.sub(r"(?<=[a-z])'(?=[a-z])", "", s)         # don't / dont
    return re.sub(r"[^a-z0-9%$]+", " ", s).strip()      # compare word sequences, not punctuation or spacing


def quote_found(quote: str, text: str) -> bool:
    """Every substantial segment of the quote (split on ellipses or [...]) must appear in the page text."""
    page = _norm(text)
    segs = [_norm(x) for x in re.split(r"\[\s*(?:\.\.\.|…)\s*\]|…|\.\.\.", quote)]
    segs = [s for s in segs if len(s) >= 20] or [_norm(quote)]
    return all(f" {s} " in f" {page} " for s in segs)


def _packages(pkg: Path) -> list[tuple[Path, list[dict]]]:
    research = pkg / "research" if (pkg / "research").exists() else pkg / "01_RESEARCH"
    return [(f, json.loads(f.read_text(encoding="utf-8"))) for f in sorted(research.glob("*.evidence.json"))]


def verify_quotes(pkg: Path, fetcher=fetch) -> dict:
    rows, pages = [], {}
    for f, ev in _packages(pkg):
        for e in ev:
            if not str(e.get("access", "")).startswith("opened") or not e.get("exact_quote") or not e.get("url"):
                continue
            url = e["url"]
            if url not in pages:
                pages[url] = fetcher(url)
            p = pages[url]
            if p["status"] != 200 or len(p["text"]) < 200:
                verdict = "UNREACHABLE"
            else:
                verdict = "MATCH" if quote_found(e["exact_quote"], p["text"]) else "MISSING"
            rows.append({"file": f.name, "id": e["id"], "url": url, "verdict": verdict, "http": p["status"],
                         "cached": p.get("cached", False)})
    summary = {v: sum(r["verdict"] == v for r in rows) for v in ("MATCH", "MISSING", "UNREACHABLE")}
    return {"package": str(pkg), "checked": len(rows), "pages": len(pages),
            "network_fetches": sum(not p.get("cached") for p in pages.values()), "summary": summary, "rows": rows}


def timestamps(pkg: Path, fetcher=fetch) -> dict:
    out = {}
    ev_all = {e["id"]: e for _, ev in _packages(pkg) for e in ev}
    for f in sorted((pkg / "content").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        fr = d.get("freshness") or {}
        found = []
        for eid in fr.get("evidence", []):
            e = ev_all.get(eid)
            if e and e.get("url"):
                p = fetcher(e["url"])
                found.append({"evidence": eid, "url": e["url"], "published_meta": p["published_meta"], "http": p["status"]})
        out[d["id"]] = {"published_at": fr.get("published_at"), "timestamp_source": fr.get("timestamp_source"), "sources": found}
    return out


def traction(queries: dict[str, list[str]], since_utc: str, opener=None) -> dict:
    """Hacker News stories per script id from the public Algolia API. Media coverage is not traction."""
    since = int(dt.datetime.fromisoformat(since_utc.replace("Z", "+00:00")).timestamp())
    out = {}
    for k, qs in queries.items():
        hits = {}
        for q in qs:
            u = "https://hn.algolia.com/api/v1/search?" + urllib.parse.urlencode(
                {"query": q, "tags": "story", "numericFilters": f"created_at_i>{since}"})
            try:
                d = json.load((opener or urllib.request.urlopen)(urllib.request.Request(u, headers=UA), timeout=20))
                for h in d.get("hits", [])[:5]:
                    hits[h["objectID"]] = {"points": h["points"], "comments": h["num_comments"], "posted_utc": h["created_at"],
                                           "title": h["title"], "url": f"https://news.ycombinator.com/item?id={h['objectID']}"}
            except Exception as e:  # noqa: BLE001
                hits[f"error:{q}"] = {"error": str(e)[:120]}
        out[k] = {"hacker_news": sorted(hits.values(), key=lambda x: -x.get("points", 0))[:3] or "none found",
                  "reddit": "UNKNOWN", "x": "UNKNOWN",
                  "retrieved_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    return out
