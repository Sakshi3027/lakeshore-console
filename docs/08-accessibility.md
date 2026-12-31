# 8. Accessibility

An on-call tool has to work for everyone on the rota, including people who use a keyboard, a screen reader or high contrast, and it has to work at 2 a.m. in a dark room. I checked the prototype three ways: an automated scan with axe-core, a keyboard-only walk through the incident flow, and a manual review of contrast and labels.

## Automated scan

[axe-core](https://github.com/dequelabs/axe-core) 4.10 checked all nine screens against WCAG 2.1 A and AA plus best practices, in both light and dark themes.

| | Before | After |
|---|---|---|
| Violations | 1 rule, on 3 screens: the Pipeline, Tables and Add table pages had no level-one heading | **0**, on every screen, in both themes |

The scan was clean apart from headings because the visual system was built with contrast in mind from the start. Automated tools only catch part of the problems, though, so the next two checks matter more.

## Keyboard and screen reader review

| # | Problem | Who it affects | Fix |
|---|---|---|---|
| 1 | Table rows were clickable but couldn't be reached with Tab | Keyboard users | Rows take focus, open with Enter or Space, and announce where they lead ("orders: 14 min behind, open the incident") |
| 2 | Breadcrumbs and inline links were `<a>` tags without an `href`, so they were skipped by Tab | Keyboard users | They are real buttons now, styled as links |
| 3 | The Pipeline summary card on the overview was a clickable `<div>` | Keyboard and screen reader users | It's a button |
| 4 | The restart dialog didn't keep focus inside, and didn't return focus when closed | Keyboard and screen reader users | Focus starts on the safe action, Tab cycles within the dialog, and Escape closes it and returns focus to "Restart writer…" |
| 5 | Charts announced only a title | Screen reader users | Each chart describes itself, for example "Seconds behind over time. Highest 14 min at 02:28. Latest 14 min at 02:28." |
| 6 | No way past the navigation | Keyboard users | A "Skip to content" link |
| 7 | The current tab was shown only by a coloured underline | Screen reader users | The current tab is marked with `aria-current="page"` |
| 8 | Chart axis labels were light grey (3.1:1 against white) | Low vision | Darkened to 4.9:1 |
| 9 | Screen changes happened silently | Screen reader users | The main area announces changes |

**Keyboard-only test of the incident flow, after the fixes:**
1. One Tab reaches "See what's wrong".
2. Six more reach "Check catalog database".
3. Four more reach "Restart writer…".
4. The dialog opens with focus on "Check catalog".
5. Five Tabs later, focus is still inside the dialog.
6. Escape returns focus to "Restart writer…".

## What was already in place

- **No colour on its own.** Every status has a colour, an icon and a word: Healthy, Holding, Stuck, Waiting, Behind.
- **Visible focus.** Every control has a 3 px focus ring.
- **Reduced motion.** Animations turn off when the system asks for reduced motion.

## Dark theme

The dark theme isn't the light theme inverted. Each colour was chosen again for a dark surface. Status colours keep their meaning and clear contrast on dark backgrounds. The same axe scan passes with zero violations in dark mode. See [Design system](09-design-system.md).
