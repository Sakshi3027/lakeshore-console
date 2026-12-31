"""Turns one lakeshore status sample into what the console shows.

The console's job is to point at the one stage that is the cause. This module holds
that logic, so it can be tested without a running pipeline: it takes the dict from
lakeshore's `status --json` and returns tables, stages, the cause and a headline.
"""

from __future__ import annotations

import datetime as dt

TABLES = ("orders", "payments", "customers")
STAGES = ("postgres", "capture", "kafka", "writer", "mirrors")
NAMES = {"postgres": "Postgres", "capture": "Capture", "kafka": "Kafka", "writer": "Writer", "mirrors": "Mirrors"}


def _ts(text):
    return dt.datetime.fromisoformat(text) if text else None


def _dur(s):
    if s is None:
        return "unknown"
    return f"{s:.1f} s" if s < 10 else (f"{s:.0f} s" if s < 60 else f"{round(s / 60)} min")


def _errors(sample):
    """lakeshore reports each part it couldn't reach as 'part: Type: message'."""
    out = {}
    for e in sample.get("errors", []):
        part, _, rest = e.partition(": ")
        out[part] = rest
    return out


def build(sample: dict, threshold: float = 30.0, stall: float = 20.0) -> dict:
    errs = _errors(sample)
    at = _ts(sample.get("at")) or dt.datetime.now(dt.UTC)
    fresh = sample.get("freshness", {})
    slots = sample.get("slots", {})
    writer = sample.get("writer", {})
    lag = sample.get("writer_lag_messages")
    catalog_down = any("15433" in v or "catalog" in v.lower() for k, v in errs.items() if k in ("lake", "kafka"))

    tables = []
    for t in TABLES:
        f = fresh.get(t)
        tables.append({"name": t, "behind": f, "state": "unknown" if f is None else ("behind" if f > threshold else "current")})

    slot_bytes = max((s.get("behind_bytes") or 0 for s in slots.values()), default=0)
    slot_active = any(s.get("active") for s in slots.values())
    last_commit = _ts(writer.get("last_commit"))
    since_commit = (at - last_commit).total_seconds() if last_commit else None
    mirror_fresh = [fresh.get(t) for t in TABLES if fresh.get(t) is not None]
    worst = max(mirror_fresh, default=None)

    problems = {}
    if "source" in errs:
        problems["postgres"] = ("Postgres isn't answering", errs["source"])
    # The slot is the ground truth: an active reader means capture is running, even if its
    # metrics endpoint can't be reached. Only a slot with no reader, falling behind, is stuck.
    if slots and not slot_active and (slot_bytes > 1 << 20 or "capture" in errs):
        problems["capture"] = ("capture isn't running", "the replication slot has no reader")
    if "kafka" in errs and not catalog_down:
        problems["kafka"] = ("Kafka isn't answering", errs["kafka"])
    if catalog_down:
        problems["writer"] = ("the catalog database isn't answering", errs.get("lake") or errs.get("kafka"))
    elif lag and since_commit is not None and since_commit > stall and (fresh.get("changelog") or 0) > threshold:
        problems["writer"] = (f"the writer hasn't committed for {_dur(since_commit)}", f"{lag} changes waiting in Kafka")
    if "writer" not in problems and worst is not None and worst > threshold and (fresh.get("changelog") or 0) <= threshold:
        problems["mirrors"] = ("the mirrors aren't applying the changelog", "the changelog is current but the mirrors are not")

    cause = next((s for s in STAGES if s in problems), None)
    after = STAGES[STAGES.index(cause) + 1:] if cause else ()

    est = bool(sample.get("estimated"))
    least = "at least " if est else ""

    def stage(sid, metric, value):
        if sid == cause:
            state, word = "crit", "Stuck"
        elif sid in after:
            state, word = "wait", "Waiting"
        elif sid == "kafka" and cause in ("writer", "mirrors") and lag != 0:
            state, word = "warn", "Holding"
        else:
            state, word = "good", "Healthy"
        return {"id": sid, "nm": NAMES[sid], "mt": metric, "v": value, "s": state, "w": word,
                "cause": sid == cause, "waiting": sid in after,
                "detail": problems.get(sid, (None, None))[1]}

    stages = [
        stage("postgres", "Slot holding", "unreachable" if "source" in errs else f"{slot_bytes / 1048576:.1f} MB"),
        stage("capture", "Slot reader", "running" if slot_active else "not running"),
        stage("kafka", "Changes waiting", "unreachable" if "kafka" in problems else ("unknown" if lag is None else f"{lag:,}")),
        stage("writer", "Behind", least + _dur(fresh.get("changelog"))),
        stage("mirrors", "Behind", least + _dur(worst)),
    ]

    behind = [t["name"] for t in tables if t["state"] == "behind"]
    incident = bool(cause) or bool(behind)
    if not incident:
        known = [t["behind"] for t in tables if t["behind"] is not None]
        headline = (f"All {len(tables)} tables are current. The newest data is {_dur(max(known))} old."
                    if known else "Waiting for the first data to reach the lake.")
    else:
        who = ("All 3 tables" if len(behind) == len(tables) else ", ".join(behind) or "The pipeline")
        how = f" {'are' if len(behind) != 1 else 'is'} {least}{_dur(max(t['behind'] or 0 for t in tables))} behind" if behind else " is stuck"
        headline = f"{who}{how}" + (f" because {problems[cause][0]}." if cause else ".")
    return {"at": sample.get("at"), "incident": incident, "headline": headline, "tables": tables, "stages": stages,
            "cause": cause, "cause_text": problems[cause][0] if cause else None, "threshold": threshold,
            "worst": worst, "estimated": est, "errors": sample.get("errors", [])}
