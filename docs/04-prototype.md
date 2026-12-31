# 4. Hi-fi prototype

A clickable prototype of the whole console, built as one web page so testers can use it in a browser with nothing to install. Open [`docs/prototype/index.html`](prototype/index.html). A bar across the top switches between three scenarios:

- **Healthy morning:** Flow 1, the daily glance.
- **2 a.m. incident:** Flows 2 and 3. Investigate, check the restart, fix, watch the catch-up and run verify.
- **Add a table:** Flow 4, the backfill. The capture restart is built in.

## Built on real lakeshore data

- **Freshness** follows what lakeshore's chaos runs measured. The normal state is the real seed 1 baseline of 1 to 5 seconds behind. While the writer can't commit, freshness climbs one second per second. One commit after the writer resumes, it drops back to the baseline. The incident is stretched from seconds to minutes so it reads like a production night.
- **Catch-up time** (1.0 s) and **all nine verify promises** with their counts are the real output of chaos seed 1.
- **The backfill** retakes its snapshot after chunk 3, which is the same failure `scripts/backfill.sh` forces in lakeshore's CI.
- **The error** is the one lakeshore's writer raises when the catalog database is down. The writer then retries until it can commit.

## Screens

**Overview, healthy**
![Overview, healthy](img/hf-1-overview.png)

**Overview, during the incident**
![Overview during the incident](img/hf-2-overview-incident.png)

**Incident**
![Incident](img/hf-3-incident.png)

**Pipeline map**
![Pipeline map](img/hf-4-pipeline.png)

**Writer detail, after the catalog check**
![Writer detail](img/hf-5-stage.png)

**Safe restart check**
![Safe restart](img/hf-6-restart.png)

**Recovery and verify**
![Recovery and verify](img/hf-7-recovery.png)

**Backfill, retaking the snapshot**
![Backfill](img/hf-8-backfill.png)

## What changed from the wireframes

1. **Every table is behind, not just two.** When the screens were wired to real data, it became clear that one stuck writer stalls every table, because they share it. The wireframe headline ("customers is current") was wrong. The new headline names all three tables and says why: "they share one writer".
2. **A reassurance line moved onto the overview.** "Nothing is lost: Kafka is holding every change" now sits right under the headline. During an incident the first fear is losing data, not lateness, so that answer comes first.
3. **Recovery got its own screen.** The wireframes stopped at the fix. The real journey ends with confirming that nothing was lost, so recovery shows the catch-up live and then runs verify. Each promise appears with its real count.
4. **Kafka is "holding", in amber, not "healthy".** It's doing its job, but 41,200 waiting changes isn't normal, so it shouldn't look the same as a quiet day.

## Visual system

- **Status always has three channels:** a colour, an icon and a word (Healthy, Holding, Stuck, Waiting, Stale). Nothing depends on colour alone.
- **Waiting is grey with a clock**, deliberately not red. That way the eye goes to the one stage that is the cause.
- **Charts use a single blue series** with a dashed alert threshold and labelled event markers, and a crosshair tooltip on hover. Time is on one axis, in clock time, and the y axis is in minutes, never offsets.
- **Plain language over jargon** wherever a decision is made. The raw error and log are still there, one step down.

The source is in `prototype/` (`src.html` plus `data.json`). `python3 prototype/build.py` writes the page.
