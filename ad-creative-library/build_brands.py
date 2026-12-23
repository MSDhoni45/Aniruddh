"""Validate brands.jsonl and rebuild the readable brands.md. Run: python3 build_brands.py"""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
FIELDS = ["group", "brand", "sector", "origin", "built_on", "ad_style", "sound", "codes", "campaign", "steal", "sources", "evidence"]

rows = [json.loads(line) for line in (HERE / "brands.jsonl").read_text().splitlines() if line.strip()]
names = Counter(r["brand"] for r in rows)
problems = [f"duplicate: {n}" for n, c in names.items() if c > 1]
for r in rows:
    problems += [f"{r['brand']}: missing {f}" for f in FIELDS if f not in r or (r[f] in ("", None))]
    if r["evidence"] not in ("SOURCED", "GENERAL KNOWLEDGE"):
        problems.append(f"{r['brand']}: bad evidence label")
    if r["evidence"] == "SOURCED" and not r["sources"]:
        problems.append(f"{r['brand']}: SOURCED without a source")
if problems:
    raise SystemExit("\n".join(problems))

count = Counter(r["evidence"] for r in rows)
out = [
    f"# Brand base: {len(rows)} brands",
    "",
    "Generated from `brands.jsonl` by `build_brands.py`; edit the JSONL, not this file.",
    "",
    f"**Evidence.** {count['SOURCED']} campaign entries have a source link, {count['GENERAL KNOWLEDGE']} do not. The link supports the *campaign* line only,",
    "and many were read as search summaries, not full pages. Origin, how the brand was built, ad style, sound and codes are general knowledge and editorial reading.",
    "The campaign films themselves were not watched. Check a fact again before using it in public or client work.",
    "",
]
for group in dict.fromkeys(r["group"] for r in rows):
    out += [f"## {group}", ""]
    for r in (x for x in rows if x["group"] == group):
        links = " ".join(f"[{i}]({u})" for i, u in enumerate(r["sources"], 1)) or "none"
        out += [
            f"### {r['brand']}",
            f"*{r['sector']} · {r['origin']}*",
            f"- **Built on:** {r['built_on']}",
            f"- **Ad style:** {r['ad_style']}",
            f"- **Sound:** {r['sound']}",
            f"- **Codes:** {', '.join(r['codes'])}",
            f"- **Campaign:** {r['campaign']} (source: {links})",
            f"- **Use it:** {r['steal']}",
            "",
        ]
(HERE / "brands.md").write_text("\n".join(out))
print(len(rows), "brands", dict(count))
