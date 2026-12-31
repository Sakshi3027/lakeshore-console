# 10. The alert

The journey map's first low point is *Notice*. Alerts fire on lag counters, not on how stale the data is. The console can't fix that on its own, because the first thing Maya sees is the page on her phone or in the team chat. So the alert is part of the design.

![Before and after alert, and the lock screen](img/alert.png)

## Rules for the alert

1. **Lead with impact, in the console's words.** Tables and minutes ("orders, payments, customers are 5 min behind"), never a metric name like `ConsumerLagHigh`.
2. **Say the cause and the first step.** If the console knows the catalog database is down, the alert says so, and says that restarting the writer won't help. The right fix can start before the laptop is open.
3. **Answer the first fear.** "Data loss: none. Kafka is holding every change."
4. **Say whether it's getting worse.** "Getting worse by 1 min per min" tells her how urgent this is without opening a chart.
5. **Link deep.** "Open incident" opens the incident view directly ([try it](https://sakshi3027.github.io/lakeshore-console/prototype/?s=incident&v=incident)), not the home page.
6. **One message that updates.** It edits itself as things change, instead of a new alert every minute, so the channel stays readable.
7. **Fire on freshness per table.** The threshold is minutes behind, which is what the business feels, not messages queued.
8. **Close the loop.** The resolved message still asks for verify, because the round 1 test showed that "caught up" gets read as "correct".

## On the lock screen

About two lines show before the phone is unlocked. They carry the impact, the cause and the fact that no data is lost: "3 tables 5 min behind. Catalog database isn't answering. No data lost."
