# 1. Research

## The problem

A company copies its application database into a lakehouse so analysts can query it. When that copy falls behind or breaks, nobody notices the pipeline. They notice a dashboard that shows yesterday's revenue, or a finance report that doesn't add up. By then the on-call data engineer is answering three questions under pressure:

1. **Is the data actually stale, and which tables?**
2. **Where is it stuck?** The source database, capture, Kafka, the lake writer or the mirrors.
3. **Is it safe to act?** Will restarting a stage lose changes, write them twice, or make things worse?

[lakeshore](https://github.com/Sakshi3027/lakeshore) already measures everything needed to answer them: slot lag, writer lag, freshness per table, the verify promises, the timeline of every fault. Today all of it is terminal output from five different commands. The console is the product that turns it into answers.

**Problem statement.** On-call data engineers can't tell quickly and confidently whether pipeline data is stale, where it's stuck and what is safe to do about it, so incidents take longer than they should and fixes are made by guesswork.

## What exists today

I reviewed how the tools people already use present pipeline health, from their own documentation.

| Tool | What it shows well | What it leaves to the engineer |
|---|---|---|
| [Fivetran](https://fivetran.com/docs/getting-started/fivetran-dashboard/connectors/status) | A status per connection (active, delayed) and a sync history chart with failed syncs in red, each sync broken into extract, process and load | Batch-sync thinking: it shows syncs, not continuous freshness. Its own community asks for the current table being processed and where a sync stalled ([request](https://support.fivetran.com/hc/en-us/community/posts/38197036572055-Other-Improve-Connector-Sync-Logging-Visibility-in-the-Fivetran-UI)) |
| [Airbyte](https://docs.airbyte.com/platform/cloud/managing-airbyte-cloud/review-connection-status) | A health dashboard across connections, a status per stream, and a timeline of syncs with their attempts | Also sync shaped; healthy means "the last sync succeeded", not "the data is current" |
| [Confluent Control Center](https://docs.confluent.io/control-center/current/clients/consumers.html) | Consumer lag per group and per partition, and alerts on lag | One stage only. Lag in messages, not in time, and nothing about the database before Kafka or the tables after it |
| Debezium | No first-class console; teams assemble [Grafana dashboards from JMX metrics](https://risingwave.com/blog/monitoring-debezium-cdc-pipelines) | Everything. As one guide puts it, connector status is a liveness check, not a health check |

**The gap.** Every tool shows one stage, or shows syncs. None answers the question the engineer actually has: *how far behind is this table, end to end, and why?* None tells them whether an action is safe. And none shows whether the data is correct, only whether a process is running.

## Who it's for

Two proto-personas. They are built from the incident flow above and from what the tools' own communities ask for, and they are assumptions until usability testing confirms or corrects them.

**Maya, data platform engineer, on call this week**
- Owns the CDC pipeline among five other systems. Knows Postgres and Kafka well, Iceberg less.
- Paged by an alert, or by a message from an analyst, often outside working hours.
- Needs: the stuck stage in under a minute, the reason, and an action she's sure won't make it worse.
- Fears: restarting the wrong thing and losing or doubling data she then has to explain.

**Dan, analytics lead**
- Owns dashboards the business reads every morning. Not a pipeline engineer.
- Needs: "is my data current?" answered per table, in words he can repeat to his VP, without reading lag graphs.
- Fears: presenting numbers that turn out to be a day old.

## The journey today

![Journey map of a stale-data incident today](img/journey-map.png)

The worst moments are **locate** and **act**: five tools to find the stuck stage, then a restart made on faith. That's where the console has to be strongest.

## Opportunities

1. **Freshness first, in time, per table.** Lead with "orders is 14 minutes behind", not with offsets and bytes.
2. **One map of the pipeline** that points at the stage holding things up, with the reason in words.
3. **Say whether an action is safe** before it runs, using what lakeshore already knows: what is in flight, what will be resent, whether repeats are dropped.
4. **Show correctness, not just liveness.** lakeshore proves nothing was lost or doubled; the console should make that visible after every incident.
5. **A view for Dan.** A plain freshness answer per table that needs no pipeline knowledge.

## Design principles

- **Answer the question, then show the evidence.** Every screen leads with a sentence, then the chart that backs it.
- **Time over counters.** Seconds behind, not bytes or offsets, wherever a person decides something.
- **Point, don't list.** Show where the problem is on the map; don't make people scan twelve green tiles for the one red one.
- **Make the safe path the obvious one.** Destructive actions are explained before they're offered, never after.
- **Never colour alone.** Every state has a word and an icon too.
