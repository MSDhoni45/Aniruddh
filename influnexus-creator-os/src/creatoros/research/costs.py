"""Model-usage ledger (token policy, Dec 2026): what each workload actually cost, by run, stage and model.

logs/costs.jsonl, append-only. `usd` is the billed or reported cost when the platform reports one (session metadata
cost_usd); `estimated` marks a figure computed from token counts. Subscription-equivalent usage and billed spend are kept
apart (`basis`). Budgets: config/budgets.json. Savings are claimed only by comparing recorded runs of the same workload.
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

BASES = ("billed", "reported-session-cost", "estimated-from-tokens", "subscription-equivalent")


def add(log: Path, workload: str, stage: str, model: str, basis: str, usd: float | None = None, input_tokens: int = 0,
        output_tokens: int = 0, cache_read_tokens: int = 0, run_id: str = "", source: str = "") -> dict:
    if basis not in BASES:
        raise ValueError(f"basis must be one of {BASES}")
    if not source.strip():
        raise ValueError("source: where the number came from (session metadata, provider invoice, agent usage line)")
    rec = {"at_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "workload": workload, "stage": stage,
           "model": model, "basis": basis, "usd": usd, "input_tokens": input_tokens, "output_tokens": output_tokens,
           "cache_read_tokens": cache_read_tokens, "run_id": run_id, "source": source}
    log.parent.mkdir(parents=True, exist_ok=True)
    with open(log, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec) + "\n")
    return rec


def report(log: Path, budgets: dict) -> dict:
    recs = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines() if x.strip()] if log.exists() else []
    out = {}
    for r in recs:
        w = out.setdefault(r["workload"], {"runs": {}, "by_stage": {}, "by_model": {}})
        key = r["run_id"] or r["at_utc"][:10]
        run = w["runs"].setdefault(key, {"usd": 0.0, "tokens": 0, "bases": set()})
        run["usd"] += r["usd"] or 0
        run["tokens"] += r["input_tokens"] + r["output_tokens"]
        run["bases"].add(r["basis"])
        for k, v in (("by_stage", r["stage"]), ("by_model", r["model"])):
            w[k][v] = round(w[k].get(v, 0) + (r["usd"] or 0), 2)
    for name, w in out.items():
        b = budgets.get(name, {})
        for run in w["runs"].values():
            run["bases"] = sorted(run["bases"])
            run["usd"] = round(run["usd"], 2)
            if b.get("usd_per_run") is not None:
                known = any(x in run["bases"] for x in ("billed", "reported-session-cost", "estimated-from-tokens"))
                run["over_budget"] = (run["usd"] > b["usd_per_run"]) if known else "UNKNOWN (no USD figure recorded)"
        w["budget"] = b
    return out
