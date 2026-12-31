# 7. The phone version

Maya is paged at 2 a.m. The first screen she sees is her phone, not her laptop. If the console is only usable on a laptop, the most important minute of the incident happens without it. So the incident flow is designed for a 390 px wide screen.

![The incident flow on a phone](img/mobile.png)

## What changes on a phone

- **The answer comes first.** The headline and the cause fill the first screen. On a laptop the pipeline map sits next to the explanation. On a phone the map would push the cause three screens down, so the explanation and the two actions ("Check catalog database", "Open the writer") come before the map.
- **The map turns vertical.** The five stages stack top to bottom with arrows between them. Each stage is one compact row: name and status on the left, its number on the right. The whole card can be tapped, so the separate "Details" link is gone.
- **Only what fits on one line.** The freshness table drops its sparkline column and keeps table, delay and status. The chart redraws at the phone's width.
- **The restart check is a bottom sheet.** It rises from the bottom, where a thumb can reach "Check catalog". The three buttons share the width evenly.
- **Every target is at least 40 px tall.** Text inputs use 16 px type so iOS doesn't zoom in when one is focused.

## What changed on the laptop because of it

Designing for the phone exposed an ordering problem on the laptop too. The incident page used to show the map first and the cause under it. Now the cause and the actions come first everywhere, and the map follows as the evidence. "Answer first, then the evidence" was already a design principle. The phone layout made it impossible to break.

## Try it

Open the prototype on a phone, or narrow your browser below 700 px:
https://sakshi3027.github.io/lakeshore-console/prototype/?s=incident
