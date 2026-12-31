# Case study: designing the control room for a data pipeline

**Role:** sole designer, covering research, flows, wireframes, prototype and testing.
**Built on:** [lakeshore](https://github.com/Sakshi3027/lakeshore), a change data capture pipeline I built that copies a Postgres database into an Apache Iceberg lakehouse through Kafka.
**Deliverables:** research, a journey map, four user flows, six wireframes, a clickable prototype on real pipeline data, a heuristic review, a self-guided usability test, test results and a second design round.

## The problem

When a data pipeline falls behind, the first person to notice is usually an analyst looking at yesterday's numbers. The on-call engineer then has to answer three questions under pressure. Is the data really stale? Where is it stuck? Is it safe to act? The tools that teams use today each show one stage of the pipeline, or show "syncs" rather than freshness. None of them says whether an action is safe, and none says whether the data is correct, only whether a process is running.

lakeshore already measures everything needed to answer those questions. It just prints them to a terminal across five commands. The design problem was to turn those measurements into answers a tired engineer can act on, and a non-engineer can read.

## Process

**Research.** I reviewed how Fivetran, Airbyte, Confluent Control Center and Debezium setups present pipeline health. The pattern was consistent: status per connector, lag per stage, sync history. What none of them did was tie the stages together, which is exactly what Fivetran's own users were asking for. From this I wrote two proto-personas: Maya, the on-call engineer, and Dan, the analytics lead. I also mapped Maya's journey through a stale-data incident. The low points were *locate* (five tools to find the stuck stage) and *act* (a restart made on faith).

**Flows.** Four flows came out of the journey: the daily glance, investigating stale data, restarting a stage safely, and backfilling a table that already has data. The investigation flow is the core of the product.

**Wireframes.** I made six low-fidelity screens, each with numbered notes on what it says first and why. Four rules shaped them:
- Lead with a sentence, not a chart.
- Measure in time, not offsets.
- Point at the one stage that's the cause, not at every stage that's affected.
- Never make restart the primary action when it won't help.

**Prototype.** I built a clickable prototype covering all four flows on real lakeshore output. The catch-up time and every verify result come from a chaos run where lakeshore survived nine injected faults. Freshness follows the behaviour measured in that run.

## Key decisions

**One cause, many symptoms.** In a real incident one stage breaks and every stage after it backs up. A dashboard that turns all of them red sends the engineer to the wrong place. The console marks only the cause as *Stuck*. Downstream stages read *Waiting*, in grey with a clock icon, and Kafka reads *Holding*, because it's doing its job. A callout says it in words: "Kafka and the mirrors are waiting on it, not broken."

**Safe isn't the same as useful.** The restart dialog runs a safety check written around the engineer's real fears: nothing half written, nothing lost, nothing doubled. Then it gives a verdict that tells "won't do harm" apart from "will fix it". In the scenario, restarting the writer is harmless but pointless because the catalog database is down. So the primary button checks the catalog, and "Restart anyway" stays visible but isn't the default.

**Correctness next to freshness.** "Caught up" only means the data is moving. lakeshore can prove the data is right, so the console puts that proof on the overview. Recovery ends with verify: each promise appears with its real count, such as nothing lost, nothing doubled and the mirrors equal to Postgres.

**Plain words for Dan.** The overview headline is something Dan can repeat to his VP as it is: "All 3 tables are current. The newest data is 2.6 s old."

## What real data caught

The wireframes showed an incident where two tables were behind and one was current. Once the prototype ran on lakeshore's real behaviour, that turned out to be impossible: the tables share one writer, so when the writer stops, every table stops. The headline changed to name all three tables and say why. The lesson I took from it is to design against the system's actual behaviour as early as possible, because a plausible mock-up can still describe a failure that can't happen.

## Review and testing

Before showing it to anyone, I reviewed the prototype against Nielsen's heuristics. That found six issues, and I fixed all of them. Examples:
- Stage cards that didn't look clickable.
- A correctness card that read as "fine" in the middle of an incident.
- A number without a unit.
- Two different words for one state.

The usability test plan has six task-based scenarios, each mapped to one of the four open questions. It covers participants with and without pipeline experience. The prototype has a test mode that logs every click with a timestamp, so results are measured, not remembered.

### What the first tester showed

The first participant answered "is the data current?" in 8 seconds. They also understood that Kafka "holding" changes meant it wasn't broken. Then they failed three tasks, while rating every task 7 out of 7:

- **They blamed the writer.** The overview said "the writer can't save", so they decided to fix the writer. The real cause, the catalog database, was two clicks away, and they never went there.
- **An old check looked like proof.** Asked to confirm nothing was lost, they quoted the correctness card: "All 9 promises held … Last verify today at 01:00". That verify ran before the incident started. The card was true and still misleading, because it didn't say *when* its truth applied.
- **They couldn't find how to add a table.**

Round 2 fixed all three:
- The headline now names the cause.
- The correctness card turns amber, "Not checked since the incident", and offers **Run verify now**.
- Adding a table got a full-size button and an explained empty row.

![Before and after](img/ba-2-verify.png)

The lesson I'm keeping is that a status is only as trustworthy as its timestamp, and people don't read timestamps. If a fact might be out of date, the design has to say so.

More sessions on the round 2 design are in progress. [Full results](06-test-results.md)

## Beyond the first round

- **Phone.** The incident flow works at 390 px. The cause comes before the map, which also fixed the laptop's ordering. ([7](07-phone.md))
- **Accessibility.** Zero axe-core violations in both themes, plus nine keyboard and screen reader fixes. ([8](08-accessibility.md))
- **Design system and dark mode.** Written rules for status, colour, type, components and words. ([9](09-design-system.md))
- **The alert.** Impact, cause, first step and a deep link, in chat and on the lock screen. ([10](10-alert.md))
- **Live.** Connected to a running lakeshore. A real catalog outage produced exactly the headline the design promised. Real data also caught two flaws in the cause rules, both now fixed and tested. ([11](11-live.md))

## What I'd do next

- Alert on freshness per table, linking straight to the incident view, which closes the first gap in the journey map.
- More usability sessions on round 2, especially to see whether people now run verify after an incident.
- Live verify from the console, so the Run verify button calls lakeshore instead of showing the command.
