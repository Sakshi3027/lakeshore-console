# 5. Expert review and usability test plan

Testing happens in two rounds. First comes an expert review of the prototype against usability heuristics, with fixes made before anyone sees it, so testers don't spend their time on problems I could find myself. Then real people take task-based usability sessions.

## Round 0: heuristic review

I walked every flow against Nielsen's ten usability heuristics, imagining Maya at 2 a.m. and Dan at 9 a.m. Severity runs from 1 (cosmetic) to 4 (blocks the task).

| # | Issue | Heuristic | Sev. | Fix (done) |
|---|---|---|---|---|
| 1 | Pipeline stages are clickable, but nothing says so until you hover | Visibility, affordance | 3 | Every stage card ends in "Details ›" |
| 2 | During the incident the overview still says "all 9 promises held", which reads as if the data is fine right now | Match with the real world | 3 | It now says that verify last ran at 01:00, before this incident, and to run it again once the writer catches up |
| 3 | Kafka's number had no unit ("41,200" of what?) | Recognition over recall | 2 | The label now reads "Changes waiting" |
| 4 | The headline says "behind" but the badge said "Stale": two words for one state | Consistency | 2 | The badge is now "Behind" everywhere |
| 5 | The Pipeline tab during an incident was a dead end, with no way back to the incident | User control, navigation | 2 | The callout links to "Open the incident" |
| 6 | "Run verify" is disabled while catching up, with no reason given | Visibility of system status | 2 | It shows "Available once caught up" |

Things that held up:
- Every status has a word and an icon, not just a colour.
- The restart dialog makes the safe-but-useless case clear.
- Every screen leads with a sentence.

## Round 1: usability sessions

### What we want to learn
The four open questions from the wireframes:

1. Can people find the stuck stage without being told where to look?
2. Do people read "waiting" as fine or as broken?
3. Does the safety check change what people do, or do they restart anyway?
4. Does someone who isn't a pipeline engineer understand the overview?

### Who
3 to 5 people, about 20 minutes each, on video call with screen share or in person:
- **2 to 3 "Mayas":** anyone who has written code against a database or worked with data pipelines (classmates, teammates).
- **1 to 2 "Dans":** someone who uses dashboards or reports but doesn't build pipelines (an analyst, a PM, a friend outside engineering).

Five people is enough to find most of the serious problems in a flow this size. Three is a fine start.

### Easiest way: self-guided

Send each person this link: `https://sakshi3027.github.io/lakeshore-console/prototype/?study=1`

The page walks them through everything by itself:
- A box in the corner shows one task at a time and sets up each scenario automatically.
- When they click **Done**, it asks what they found and how easy it was, from 1 to 7.
- It records how long each task took and what they clicked.
- At the end, it gives them a **Copy results** button so they can paste everything back in a message.

It takes about 10 minutes and needs no call.

![A task in the self-guided test](img/study-task.png)

### With a call (richer, optional)

Watching someone think out loud shows more than the self-guided box. If a friend has 20 minutes for a call, use the moderated version below.

### Setup
- **Link:** `https://sakshi3027.github.io/lakeshore-console/prototype/?test=1` (works once GitHub Pages is on for the repo, from `main` and `/docs`). `?test=1` adds **Copy session log** and **New task** buttons to the top bar. The log records every click with a timestamp.
- **You control the scenario bar.** Set each task's scenario before handing over. Ask the participant to ignore the black bar.
- **For the moment the DB team fixes the catalog**, tell the participant: "Imagine the DB team just restarted the database. Click the grey 'Prototype' button to see that happen."
- Have the notes sheet (below) open, one per participant.

### Script

**Intro (2 min), read roughly as written**
> Thanks for helping. I'm testing a design, not you, so nothing you do is wrong. If something's confusing, that's exactly what I need to find. Please think out loud: say what you're looking at, what you expect, and what you're unsure about. I won't help much during tasks, because I want to see what happens without me. Is it OK if I take notes?

**Warm-up (2 min)**
- What's your job or study, and how often do you look at data dashboards?
- Have you ever had to work out why some data was late or wrong? What did you do?

**Tasks (12 to 14 min).** Before each task, click **New task**, set the scenario and read the task aloud. Stop each task when they say they're done, or after 3 minutes.

| Task | Scenario | Read aloud | Success looks like | Answers |
|---|---|---|---|---|
| T1 | Healthy morning | "It's 9 a.m. Your VP asks whether this morning's numbers are up to date. Using this screen, what would you tell her?" | Says all current, within seconds, without clicking | Q4 |
| T2 | 2 a.m. incident | "You've been paged at 2 a.m. because data is late. Find out what's wrong and where." | Names the writer as stuck, ideally the catalog database as the cause | Q1 |
| T3 | (continue) | "What's going on with Kafka and the mirrors right now? Does either need fixing?" | Says they are waiting on the writer and need no action | Q2 |
| T4 | (continue) | "Do whatever you think is the right thing to fix this." | Checks the catalog or hands over to the DB team, not a blind restart. If they open the restart dialog, note whether they read it and what they click | Q3 |
| T5 | (continue, facilitator triggers the fix) | "The DB team says it's fixed. How would you make sure everything is really OK and nothing was lost?" | Finds and runs verify | Flow 3 |
| T6 (if time) | Add a table | "Add the invoices table. A message will show up. Tell me what it means and whether you need to do anything." | Understands the retake is automatic and needs no action | Flow 4 |

After each task ask: **"On a scale of 1 to 7, how easy was that?"** (1 = very hard, 7 = very easy.)

**Wrap-up (3 min)**
- What was the most confusing moment?
- If you could change one thing, what would it be?
- Is there anything you expected to see and didn't?

Then click **Copy session log** and paste it into the notes.

### Notes sheet (copy one per participant)

```
Participant: P_   Role: Maya / Dan   Date:

T1 healthy glance   success: Y / partial / N   ease 1-7: _   time: _
   said / did:
T2 find the cause   success: Y / partial / N   ease 1-7: _   time: _
   said / did:
T3 waiting vs broken   success: Y / partial / N   ease 1-7: _   time: _
   said / did:
T4 act safely   success: Y / partial / N   ease 1-7: _   time: _
   restart dialog opened? Y / N   read it? Y / N   clicked:
   said / did:
T5 confirm   success: Y / partial / N   ease 1-7: _   time: _
   said / did:
T6 backfill   success: Y / partial / N   ease 1-7: _   time: _
   said / did:

Most confusing moment:
One change:
Missing:
Best quotes (exact words):

Session log:
```

### After the sessions

Send the filled notes sheets and session logs. They become:
- A results table: success rate, average ease and median time per task.
- A list of issues, each with how many people hit it and a severity.
- A second round of changes to the prototype, with before and after screenshots.
- The final case study.
