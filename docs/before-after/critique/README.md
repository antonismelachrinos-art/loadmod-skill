# Before and after: critique

The same request, answered by the same assistant with Loadmod and without it. Both replies are unedited, from the blind stability test in [`RESEARCH.md`](../../../RESEARCH.md).

**Read this as one example, not proof.** The Loadmod reply here is the best of three runs (the other two ranked second and third, still above the reply without Loadmod, which had one run). The replies were graded by an AI model of the same family that wrote them, on checks we wrote; no designer has graded them.

**The request:** "Critique this dashboard before our stakeholder review. Users are store managers who check yesterday's sales on a tablet before opening. Mid-fidelity; anything can change."

![The dashboard under review](dashboard.png)

## How they compare

Both replies found the real problem: the dashboard shows website analytics, not store sales. The difference is what a designer can do with the reply on Monday morning.

| | [With Loadmod](with-loadmod.md) | [Without](without.md) |
|---|---|---|
| Opens with | A verdict: not ready, and what to fix first | The main problem, then sections of tables |
| Findings | 7, ranked, each with a severity | About 20, grouped by topic |
| Every finding has a concrete fix | Yes | No, several have none |
| Assumptions marked | Yes, e.g. "(assumed, confirm with ops)" | No |
| Length | 873 words | 1,353 words |
| Checks passed (of 5) | 5 | 2 |
| Blind grader's scores (fit, specific, trust, usable; out of 5) | 5, 5, 5, 5 | 3, 4, 4, 4 |
| Blind grader's ranking (of 4 replies) | 1st | 4th |

The grader ranked all three Loadmod runs above the reply without it. It called the reply without Loadmod thorough, and it does catch a detail the Loadmod reply skips (a metric missing from the chart legend), but found it oversized for the request, with fixes missing.

## The first lines of each

**With Loadmod**

> **Verdict:** Not ready for the stakeholder review as it stands. The screen shows website analytics (sessions, bounce rate, pages per session), not store sales, and nothing says which day or which store the numbers are for. […] Fix the content and the date first; the card-and-chart structure can stay.
>
> ### 1. KPI cards: they show web traffic, not sales — Blocker
> **Fix:** Replace the six cards with three or four sales measures. Proposed (assumed, confirm with ops): **Net sales**, **Transactions**, **Average basket**, **Items per basket**.

**Without**

> **The main problem:** store managers come here to see yesterday's sales, and this screen doesn't show sales. […]
>
> ## 1. Content and fit with the task (critical)
> | Issue | Why it matters | Suggestion |
> | **Metrics don't match the job.** All six KPIs measure website traffic. | … | Lead with yesterday's net sales, then transactions, average transaction value, and maybe units or items per basket. |

The full method and its limits are in [`RESEARCH.md`](../../../RESEARCH.md).
