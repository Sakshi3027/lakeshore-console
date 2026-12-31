# 2. User flows

Four flows come out of the research. The second one is the core of the product: it covers the two worst moments in the journey, locating the stuck stage and acting on it.

![User flows](img/user-flows.png)

## Flow 1: Daily glance
**Who:** Dan or Maya, first thing in the morning.
**Goal:** know everything is current in ten seconds.
**Success:** the answer is a sentence at the top of the overview, and nobody has to click.
**Branch:** if a table is behind, it is named first with its delay, and one click opens Flow 2.

## Flow 2: Investigate stale data
**Who:** Maya, paged by an alert.
**Goal:** find the stuck stage and the reason in under a minute.
**Path:** alert → incident view (which tables, since when) → pipeline map (the stage holding things up is pointed at) → stage detail (reason in words, lag over time, last error) → decide.
**Branch:** if the cause is outside the pipeline (the database or the network), she copies the incident timeline and hands it over instead of acting.

## Flow 3: Restart a stage safely
**Who:** Maya.
**Goal:** act without losing or doubling data, and know it worked.
**Path:** restart → safety check (what's in flight, what will be re-read, whether repeats are dropped) → confirm in plain words → watch catch-up → verify.
**Branch:** when an action isn't safe, the console says why and what to do first. Example: the replication slot is close to filling the disk, so that comes before any restart.

## Flow 4: Bring in a table that already has data
**Who:** Maya.
**Goal:** start capturing a table that already has rows, without stopping writes.
**Path:** add table → review rows and time → snapshot copied in chunks with live progress → the stream takes over at the snapshot point → "backfill exact" passes.
**Branch:** if capture dies during the copy, the console shows "retaking the snapshot" with the reason, not an error she has to fix.

## What each flow needs from lakeshore

| Flow | Data it reads |
|---|---|
| 1 | freshness per table, overall health (`lakeshore status --json`) |
| 2 | slot lag, Kafka lag, writer lag, mirror lag over time, the last error per stage, chaos and incident timelines |
| 3 | in-flight transactions, committed offsets, whether repeats are dropped (the writer's dedupe), the verify promises |
| 4 | snapshot marks, chunk progress, the backfill check |

Every number the prototype shows comes from real lakeshore runs, so the designs are tested against data that actually looks like this.
