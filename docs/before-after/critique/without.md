# Dashboard critique: Metricly home

**The main problem:** store managers come here to see yesterday's sales, and this screen doesn't show sales. Every metric is web analytics: Sessions, Users, Bounce rate, Avg. time, Pages/session, New users. There's no revenue, transactions, average basket, units sold or comparison to target. As it stands, a manager can't answer "how did we do yesterday?" from this page. Fix that before any visual polish. The other issues below matter less if the content changes.

If this is a generic template you plan to fill in with sales data later, say so at the review. Otherwise stakeholders will critique the wrong numbers.

---

## 1. Content and fit with the task (critical)

| Issue | Why it matters | Suggestion |
|---|---|---|
| **Metrics don't match the job.** All six KPIs measure website traffic. | The manager's question (yesterday's sales) goes unanswered. | Lead with **yesterday's net sales**, then transactions, average transaction value, and maybe units or items per basket. Add only what a manager can act on before opening, such as staffing or stock. |
| **No time frame anywhere.** Is 48,210 yesterday, this month, or all time? | Numbers without a period can't be read and erode trust. | Add a clear label such as "Yesterday · Tue 14 Oct" and show when the data was last synced ("Updated 06:00"). |
| **No comparison.** Raw numbers alone don't say whether a day was good or bad. | Managers judge performance relative to something. | Show the change vs. the same day last week and/or vs. target (for example "▲ 6% vs last Tue · 94% of target"). Pair the colour with an arrow and a sign so it doesn't rely on colour alone. |
| **No store context.** | Managers of multi-store chains need to know whose numbers they're looking at. | Show the store name in the header, and add a store switcher if anyone manages more than one. |
| **"Recent activity" is system noise.** Report generated, data sync, user invited. | It takes about a third of the content area and doesn't help the morning check. "Data sync completed 06:00" is the only useful item, and it belongs next to the data as a freshness stamp. | Replace it with something actionable: hourly sales for yesterday, top or bottom products, sales by category, or notes from HQ. Move system events to Settings or a notifications menu. |

## 2. Hierarchy (high)

- **Six equal-weight KPI cards with no lead metric.** Every card has the same size and style, so nothing tells the eye where to start. Make one hero metric (yesterday's sales, large, with its comparison) and keep 2–3 supporting metrics smaller. Six is too many for a glance before opening.
- **The greeting takes the prime spot.** "Welcome back, Alex! 👋" sits where the most important information should go. Shrink it or swap it for "Yesterday at [Store] · Tue 14 Oct". A friendly tone is fine, but it shouldn't cost space above the fold.
- **The chart is visually dominant but carries the least information** (see next section). The biggest component should answer the main question.

## 3. The Overview chart (high)

- **Five metrics with different units share one axis:** counts (sessions, users), a percentage (bounce rate) and a duration (avg. time). Plotting them together makes the lines' positions relative to each other meaningless. A reader might conclude "bounce rate is lower than sessions", which means nothing.
- **No axes, gridlines, labels or dates.** It's impossible to tell the period, the scale, or which point is yesterday.
- **The lines are nearly identical and tangled.** All five rise together, so the chart reads as decoration. Five colours, two of them similar blues/purples and a red/green pair that colour-vision-deficient users can confuse, make it harder to read.
- **Pages/session appears in the cards but not in the legend.** It's a small inconsistency, but stakeholders will spot it.
- **Suggestion:** show one metric per chart, such as sales by hour yesterday, or the last 7 days with yesterday highlighted and the same day last week as a faint comparison line. Add a labelled y-axis, date or time on the x-axis, and tap-to-reveal values (tablets have no hover). If people need several metrics, use small multiples or a metric toggle instead of overlaying them.

## 4. Tablet fit (high)

The mock looks like a desktop layout (wide canvas, fixed sidebar, six-across cards). On a tablet:

- **Six cards across won't fit** at a readable size in portrait (about 768–834 px wide). They'll either shrink until the numbers are cramped or wrap unevenly (4 + 2). Design for portrait and landscape explicitly. A 2×2 or 1 + 3 grid works well.
- **The persistent sidebar takes about 15% of the width** for navigation the morning check doesn't need. Collapse it into an icon rail or a bottom tab bar on tablet, or hide it behind a menu.
- **Touch targets:** the download button and avatar look like about 44 px, which is borderline. Check that nav items and any chart interactions meet 44×44 pt minimums with enough spacing.
- **Large empty areas** (below the content, and at the bottom of the activity panel) waste valuable screen space on a smaller display.
- **Glance-ability:** managers may check this standing up, in a stockroom, or under bright store lighting. Favour large numbers, strong contrast, and an "all good / needs attention" signal they can read from arm's length.

## 5. Accessibility and legibility (medium)

- **Light grey text** (KPI labels, activity timestamps, legend labels) looks low-contrast on white and on the light grey background. Check it against WCAG AA (4.5:1 for small text). The KPI labels are small and pale, and they're what tells you what each number means.
- **Colour-only meaning in the chart legend.** Label the lines directly, or reduce to one or two series.
- **Emoji in the heading** will be read aloud by screen readers ("waving hand"). It's minor, but worth knowing.

## 6. Smaller details (low)

- **Unlabelled download icon:** download what, in which format? Add a tooltip or text label ("Export"), or drop it if managers don't export on tablets.
- **Avatar is an empty circle.** Fine at mid-fi, but put in initials so the review doesn't stall on it.
- **"Home" vs "Overview" vs "Reports":** when sales data is the focus, check whether "Reports" duplicates Home. Nav items such as Audiences, Campaigns and Integrations suggest a marketing persona, not a store manager. Consider a role-specific nav, or hide what managers don't use.
- **Number formatting:** "2m 14s" and "3.1" have no units or context. That's moot if the metrics change, but sales figures will need a currency and consistent decimals.

---

## A suggested direction (rough wireframe)

```
┌─────────────────────────────────────────────┐
│ Downtown store · Yesterday, Tue 14 Oct      │
│ Updated 06:00                       [store▾]│
├─────────────────────────────────────────────┤
│  NET SALES                                  │
│  €12,480     ▲ 6% vs last Tue · 94% target  │
├──────────────┬──────────────┬───────────────┤
│ Transactions │ Avg. basket  │ Items/basket  │
│ 412  ▲3%     │ €30.29 ▲2%   │ 2.4  ▼1%      │
├──────────────┴──────────────┴───────────────┤
│ Sales by hour (yesterday vs last Tue)       │
│ [single clear chart, labelled axes]         │
├─────────────────────────────────────────────┤
│ Needs attention: top/bottom categories,     │
│ low-stock bestsellers, HQ notes             │
└─────────────────────────────────────────────┘
```

## Questions that would sharpen the next round

1. **Is this the real metric set, or placeholder content?** If it's placeholder, say so at the review. If it's real, there's a product-definition gap to resolve first.
2. **What decision does the manager make after looking?** For example adjusting staffing, chasing a category, or briefing the team. The answer should decide the secondary content.
3. **Do they have targets or budgets** to compare against, or only historical data?
4. **One store or several per manager?**
5. **Which tablet, and which orientation?** Is it mounted, handheld, or shared at the till?
6. **Is there a separate persona** (marketing or HQ) this dashboard is also serving? The nav suggests there might be, and that would explain the web-analytics content.

**Priority for the stakeholder review:** (1) swap in sales metrics with a time frame and comparison, (2) give one hero number, (3) replace the multi-metric chart and the activity feed, (4) show a tablet-sized layout. Leave the smaller details for the next round.
