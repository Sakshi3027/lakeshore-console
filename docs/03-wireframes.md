# 3. Wireframes

Six screens, low fidelity on purpose: grey boxes, no colour, placeholders where charts go. At this stage the questions are what each screen says first and what order things come in, not how it looks. Numbered notes next to each screen give the reasoning.

All six use one incident from a real lakeshore failure mode. The catalog database stops answering, so the lake writer can't commit. Kafka keeps the changes, and orders and payments fall behind while customers stays current.

## Overview (Flow 1)
![Overview wireframe](img/wf-1-overview.png)

## Incident (Flow 2, step 1)
![Incident wireframe](img/wf-2-incident.png)

## Pipeline map (Flow 2, step 2)
![Pipeline map wireframe](img/wf-3-pipeline.png)

## Stage detail (Flow 2, step 3)
![Stage detail wireframe](img/wf-4-stage.png)

## Safe restart (Flow 3)
![Safe restart wireframe](img/wf-5-restart.png)

## Backfill (Flow 4)
![Backfill wireframe](img/wf-6-backfill.png)

## Decisions made at this stage

- **Sentences lead, charts follow.** Each screen opens with a one-line answer. That applies the first design principle, and it's the main thing usability testing will check.
- **Downstream stages are labelled "waiting", not failed.** In the incident only one stage is broken. If everything after it turned red too, there would be four alarms for one cause.
- **Restart is never the primary button when it won't help.** The safety check tells apart "won't do harm" and "will fix it", because a harmless restart that changes nothing still costs time at 2 a.m.
- **Correctness sits on the overview.** None of the tools reviewed shows whether data is right, only whether a process is running.

## Open questions for testing

1. Can people find the stuck stage from the overview without being told where to look?
2. Do people read "waiting" as fine or as broken?
3. Does the safety check change what people do, or do they restart anyway?
4. Does Dan, who isn't a pipeline engineer, understand the overview with no explanation?

The source files are in `design/wireframes/`.
