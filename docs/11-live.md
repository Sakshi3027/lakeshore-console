# 11. Wired to the real pipeline

The prototype tells a scripted story. Live mode connects the same screens to a running lakeshore pipeline, so the console is a working tool, not only a design.

## What it does

`live/serve.py` samples lakeshore every two seconds, using the same sampler as `lakeshore status`, and keeps fifteen minutes of history. It serves the console with an `/api/status` endpoint, and the page switches to live data with `?live=1`.

The interesting part is `live/model.py`, which turns raw numbers into the console's language: which stage is the cause, which stages are only waiting, and a headline sentence. It's the design's main rule ("point at the cause, not the symptoms") written as code and covered by tests:

| Situation | What the console says |
|---|---|
| Catalog database down | Writer is **Stuck**, Kafka **Holding**, mirrors **Waiting**: "All 3 tables are at least 1 min behind because the catalog database isn't answering." |
| Writer stopped, no errors | Writer **Stuck**: "the writer hasn't committed for 2 min" |
| Capture stopped | Capture **Stuck**, and every stage after it **Waiting** |
| Mirrors behind while the changelog is current | Mirrors **Stuck** |
| Postgres down | Postgres is the cause, even though every other part complains too |

## A real outage

I ran the lab pipeline with live traffic, then stopped the catalog database.

![Live: the catalog database is stopped](img/live-2-incident.png)

![Live: the pipeline map points at the writer](img/live-3-pipeline.png)

Then I started the catalog again. The writer caught up on its own within a few seconds:

![Live: recovered](img/live-4-recovered.png)

## What running it for real caught

Running it against real data showed two problems the scripted prototype never could:

1. **Capture was blamed for nothing.** The first live reading said "capture isn't running", because capture's metrics endpoint wasn't switched on. Capture itself was fine. The rule now uses the replication slot as the truth (an active reader means capture is running), and a test covers it.
2. **"Unknown" isn't an answer.** With the catalog down, lakeshore can't read how fresh the lake is, so every delay showed "unknown", which is exactly when people need a number. The server now remembers the last freshness it saw and reports a floor: "at least 1 min behind". The design states what it knows and labels what it estimates.

## Run it

```
# with the lakeshore lab up and the pipeline running
../lakeshore/.venv/bin/python live/serve.py
# open http://localhost:8800/prototype/?live=1

# tests for the cause-finding rules
../lakeshore/.venv/bin/python -m pytest live/
```
