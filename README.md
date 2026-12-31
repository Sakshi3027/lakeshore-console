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

## Coming next

4. Hi-fi clickable prototype
5. Usability testing
6. Case study
