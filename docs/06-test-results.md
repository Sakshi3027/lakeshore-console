# 6. Test results and round 2

## Round 1 so far

| | |
|---|---|
| Method | Self-guided test (`?study=1`), six tasks, a free-text answer and a 1 to 7 ease rating after each task |
| Participants | 1 so far (P1). More sessions are being collected |
| Raw data | [`sessions/p1.txt`](sessions/p1.txt) |

### What happened

| Task | Result | Time | Ease | What P1 did |
|---|---|---|---|---|
| T1 Is the data current? | ✅ Pass | 8 s | 7 | Answered from the headline without clicking |
| T2 What's wrong, and where? | 🟡 Partial | 24 s | 7 | Named the writer as the stage holding things up, from the overview alone. Didn't find the cause: the catalog database |
| T3 Do Kafka and the mirrors need fixing? | ✅ Pass | 54 s | 7 | "kafka is holding 41,200 changes for writer and when the writer starts working again kafka will clear everything" |
| T4 Fix it | ❌ Fail | 11 s | 7 | "I will fix the writer." Never opened the writer page, so never saw the cause or the safety check |
| T5 Make sure nothing was lost | ❌ Fail | 11 s | 7 | Trusted "All 9 promises held … Last verify today at 01:00", a check from *before* the incident. Didn't run verify |
| T6 Add a table | ❌ Fail | 5 s | 7 | "I dont know about this." No clicks |

**The ratings don't match what happened.** P1 rated every task 7 out of 7, including the three they failed. Friends tend to be kind, so the findings below come from what P1 did and said, not from the scores.

**Answered:** open question 2. "Waiting" and "Holding" read as *not broken*, which is what they were designed for.

### Findings

| # | Finding | Evidence | Severity |
|---|---|---|---|
| F1 | The overview names the symptom ("the writer can't save"), so people blame the writer and stop looking | T2 partial, T4 fail | 4: leads to the wrong fix |
| F2 | A verify result from before the incident reads as proof that nothing was lost tonight | T5 fail, quoted it word for word | 4: false confidence about data loss |
| F3 | The way into adding a table is easy to miss | T6, no clicks in 5 s | 3 |

F2 is the most important finding of the project so far. It's a design that tells the truth (verify did pass at 01:00) and still misleads, because it doesn't say *when* that truth applied.

## Round 2 changes

### F1: name the cause, not the symptom
![Before and after: the cause](img/ba-1-cause.png)

The overview headline now says *why*: "All 3 tables are 14 min behind because the catalog database isn't answering". The line under it says the writer itself is fine. The incident page leads with **Check catalog database** as the primary action, and "Open the writer" comes second.

### F2: a check is only as good as its timestamp
![Before and after: verify](img/ba-2-verify.png)

During and after an incident, the correctness card turns amber: **"Not checked since the incident."** It explains that the 01:00 run can't speak for tonight. Once the pipeline has caught up, the card offers **Run verify now**. The overview headline also asks for verify: "Run verify to confirm nothing was lost." The card only returns to green after a verify that ran after the incident.

### F3: make adding a table obvious
![Before and after: add table](img/ba-3-addtable.png)

The **+ Add table** button is now full size. Under the table list there is a dashed row that explains what happens: "Add a table that already has data. lakeshore copies its rows first, with no downtime." The task wording in the self-guided test is also clearer.

## Next

- Collect more sessions on the round 2 design to see whether T2, T4 and T5 now pass.
- If T6 still fails, test whether the problem is finding the Tables tab or understanding the copy.
