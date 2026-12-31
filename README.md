# lakeshore Console

A UX case study: designing the control room for a change data capture pipeline, built on real data from [lakeshore](https://github.com/Sakshi3027/lakeshore).

When a data pipeline falls behind, the on-call engineer has three questions: is the data stale, where is it stuck, and is it safe to act? Today the answers are spread across five tools. The console puts them on one screen, in plain words.

Work in progress.

## 1. Research

Problem, competitive review (Fivetran, Airbyte, Confluent, Debezium), two personas and design principles. [Full write-up](docs/01-research.md)

![Journey map of a stale-data incident](docs/img/journey-map.png)

## 2. User flows

Four flows. Flow 2, investigating stale data, is the core of the product. [Details](docs/02-user-flows.md)

![User flows](docs/img/user-flows.png)

## 3. Wireframes

Six screens in low fidelity, each with numbered design notes. [Decisions and open questions](docs/03-wireframes.md)

**Overview**
![Overview wireframe](docs/img/wf-1-overview.png)

**Incident**
![Incident wireframe](docs/img/wf-2-incident.png)

**Pipeline map**
![Pipeline map wireframe](docs/img/wf-3-pipeline.png)

**Stage detail**
![Stage detail wireframe](docs/img/wf-4-stage.png)

**Safe restart**
![Safe restart wireframe](docs/img/wf-5-restart.png)

**Backfill**
![Backfill wireframe](docs/img/wf-6-backfill.png)

## 4. Hi-fi prototype

A clickable prototype on real lakeshore data. Open [`docs/prototype/index.html`](docs/prototype/index.html) in a browser and switch scenarios from the bar at the top. [What changed from the wireframes, and why](docs/04-prototype.md)

**Overview during an incident**
![Overview during the incident](docs/img/hf-2-overview-incident.png)

**Incident: where it's stuck**
![Incident](docs/img/hf-3-incident.png)

**Writer detail: the likely cause and safe actions**
![Writer detail](docs/img/hf-5-stage.png)

**Safe restart check**
![Safe restart](docs/img/hf-6-restart.png)

**Recovery and verify**
![Recovery and verify](docs/img/hf-7-recovery.png)

**Backfill, retaking the snapshot**
![Backfill](docs/img/hf-8-backfill.png)

## Coming next

5. Usability testing
6. Case study
