# lakeshore Console

A UX case study: designing the control room for a change data capture pipeline, built on real data from [lakeshore](https://github.com/Sakshi3027/lakeshore).

When a data pipeline falls behind, the on-call engineer has three questions: is the data stale, where is it stuck, and is it safe to act? Today the answers are spread across five tools. The console puts them on one screen, in plain words.

**[Case study](https://sakshi3027.github.io/lakeshore-console/)** · **[Try the prototype](https://sakshi3027.github.io/lakeshore-console/prototype/)** · **[Design system](https://sakshi3027.github.io/lakeshore-console/design-system/)**

| Phase | What's in it |
|---|---|
| [1. Research](docs/01-research.md) | Problem, competitive review, personas, journey map, principles |
| [2. User flows](docs/02-user-flows.md) | Daily glance, investigate, safe restart, backfill |
| [3. Wireframes](docs/03-wireframes.md) | Six screens with design notes and open questions |
| [4. Prototype](docs/04-prototype.md) | Clickable, on real lakeshore data, and what changed from the wireframes |
| [5. Review and test plan](docs/05-review-and-test-plan.md) | Heuristic review with fixes, usability script, tasks, notes sheet |
| [6. Test results and round 2](docs/06-test-results.md) | What the first tester showed, three fixes, before and after |
| [7. Phone](docs/07-phone.md) | The incident flow at 390 px, and what it changed on the laptop |
| [8. Accessibility](docs/08-accessibility.md) | axe-core audit, keyboard and screen reader fixes |
| [9. Design system and dark mode](docs/09-design-system.md) | Status, colour, type, components, words |
| [10. The alert](docs/10-alert.md) | The page that starts the incident, in chat and on the lock screen |
| [11. Live](docs/11-live.md) | Wired to a running lakeshore pipeline, tested against a real outage |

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

A clickable prototype on real lakeshore data. [Open it](https://sakshi3027.github.io/lakeshore-console/prototype/) and switch scenarios from the bar at the top. [What changed from the wireframes, and why](docs/04-prototype.md)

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

## 5. Review and testing

A heuristic review found six issues before anyone saw the prototype, and all six are fixed. The usability sessions use six tasks, each tied to an open question from the wireframes. A test mode (`?test=1`) logs every click with a timestamp. [Review, script and notes sheet](docs/05-review-and-test-plan.md)

Testers can run the study on their own: `?study=1` walks them through six tasks and gives them their results to copy and send back.

## 6. Test results and round 2

The first tester answered "is the data current?" in 8 seconds and understood that "waiting" means not broken. They also blamed the wrong stage, trusted a verify from before the incident, and missed "Add table", all while rating every task 7 out of 7. Round 2 fixes all three. [Results and findings](docs/06-test-results.md)

**Before and after: a check is only as good as its timestamp**
![Before and after: verify](docs/img/ba-2-verify.png)

**Before and after: name the cause, not the symptom**
![Before and after: cause](docs/img/ba-1-cause.png)

**Recovery: catching up, then verify**
![Catching up](docs/img/hf-7b-catching-up.png)

## 7. Phone

The first screen Maya sees at 2 a.m. is her phone. On a phone, the cause and the actions come before the map, and the map turns vertical. [Details](docs/07-phone.md)

![Phone screens](docs/img/mobile.png)

## 8. Accessibility

axe-core finds zero violations on all nine screens, in light and dark. A keyboard and screen reader review fixed nine more problems: rows that couldn't be reached with Tab, a dialog that let focus escape, charts that announced only a title, and others. [Audit](docs/08-accessibility.md)

## 9. Design system and dark mode

Every screen follows written rules: five statuses with a colour, an icon and a word; colour with contrast ratios; type; components; and words, with do and don't pairs from testing. Dark mode is designed separately, not inverted. [Design system page](https://sakshi3027.github.io/lakeshore-console/design-system/)

![Dark mode](docs/img/dark-2-pipeline.png)

## 10. The alert

The incident starts with the page on Maya's phone, so the alert is designed too. It leads with impact, gives the cause and the first step, says no data is lost, and links straight into the incident. [Alert rules](docs/10-alert.md)

![Alert](docs/img/alert.png)

## 11. Live: wired to the real pipeline

`live/serve.py` reads a running lakeshore every two seconds. `live/model.py`, which is tested, turns the readings into the console's language: which stage is the cause and which are only waiting. I stopped the catalog database in the lab and the console said exactly what the design promised. [Details](docs/11-live.md)

![Live outage](docs/img/live-2-incident.png)

```
../lakeshore/.venv/bin/python live/serve.py      # then open http://localhost:8800/prototype/?live=1
../lakeshore/.venv/bin/python -m pytest live/   # the cause-finding rules
```

## Running it

The prototype is one HTML file with no build tools or dependencies. To change it, edit `prototype/src.html`, then run:

```
python3 prototype/build.py
```

This inlines the real lakeshore run data from `prototype/data.json` and writes `docs/prototype/index.html`.
