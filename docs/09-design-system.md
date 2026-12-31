# 9. Design system and dark mode

Every screen follows one written set of rules. **[Open the design system page](https://sakshi3027.github.io/lakeshore-console/design-system/)**

It covers:

- **Principles.** Answer then evidence, point at the cause, time not counters, and one added after testing: *a fact carries its timestamp*.
- **Status.** Five states (Healthy, Holding, Stuck, Waiting, Behind), each with a colour, an icon and a word. Each one says when to use it and when never to.
- **Colour.** Surfaces, brand, the one chart series, and the fixed status colours. Each has a light value and a separately chosen dark value, with contrast ratios.
- **Type.** One family, with a scale for headlines, stage values, body and labels. Numbers use tabular figures.
- **Components.** Stage card, buttons, callouts and chart rules, each with how it behaves.
- **Words.** Do and don't pairs taken from the actual product, including the two that real testing changed.

![Design system page](img/design-system.png)

## Dark mode

The prototype follows the system setting, or you can choose from the Theme buttons in the top bar. The dark palette was picked step by step for a dark surface, not produced by inverting the light one:

- **Lift text, darken backgrounds.** Status text gets lighter on dark (Stuck goes from `#a82526` to `#ff9d9d`) and badge backgrounds get darker, so every pair stays above 4.5:1. For example, Holding text on its badge is 9.4:1.
- **The primary button flips.** On dark, the primary button is the light shore green with dark text (9.4:1). A dark green button would disappear on a dark page.
- **Charts and grid lines use theme colours,** so axes stay readable and grid lines stay quiet.
- **Checked by the same audit.** axe-core finds zero violations in dark mode on all nine screens.

![Dark mode](img/dark-2-pipeline.png)
