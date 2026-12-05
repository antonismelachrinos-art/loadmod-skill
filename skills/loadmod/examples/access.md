# Example: accessibility review

> Fictional. Harbour Lane Dental and the draft under review are invented. The contrast ratios are real and were calculated with `scripts/contrast.py`.
>
> **What the designer supplied:** A first high-fidelity draft of "Choose new time", iOS and Android, with values from the design file. Time rows: white, 40 pt high; the selected row has a #DBEAFE fill and no icon. Time labels #1F2937 on #FFFFFF, 17 px. Button "Review change": #FFFFFF on #2F80ED, 16 px regular; unavailable until a time is chosen. Weekday captions #9CA3AF on #FFFFFF, 12 px. Appointment summary #6B7280 on a #F3F4F6 panel, 14 px. Load-error message #EF4444 on #FFFFFF, 14 px, with an icon and a "Try again" button. Previous-week and next-week arrows 20 by 20 pt, 2 pt apart. No focus states were drawn.

---

# Accessibility review: Choose new time (first high-fidelity draft)

**In short:** Six failures against WCAG 2.2 AA in the checks made, and one item that passes but sits below platform guidance. The two that matter most: the selected time is close to invisible (1.22:1) and the main button's label fails contrast (3.86:1). A design review does not establish conformance.
**Reviewed from:** Design file values.

## Findings
| # | Issue | Where | Criterion | Measured | Required | Fix that passes |
|---|---|---|---|---|---|---|
| 1 | The selected time differs only by a pale tint | Time rows: #DBEAFE against #FFFFFF | 1.4.11, 1.4.1 | 1.22:1 | 3:1, and a cue besides colour | Outline the selected row in #1D4ED8 (6.70:1 against white) and add a check icon |
| 2 | Button label too low in contrast | "Review change": #FFFFFF on #2F80ED, 16 px regular | 1.4.3 | 3.86:1 | 4.5:1 | Fill #1D4ED8 → 6.70:1 |
| 3 | Weekday captions too light | #9CA3AF on #FFFFFF, 12 px | 1.4.3 | 2.53:1 | 4.5:1 | #6B7280 → 4.83:1 |
| 4 | Summary text fails on the tinted panel | #6B7280 on #F3F4F6, 14 px | 1.4.3 | 4.39:1 | 4.5:1 | #4B5563 → 6.86:1. The same grey passes on white (4.83:1), so it needs a rule for tinted surfaces. |
| 5 | Error text too light | #EF4444 on #FFFFFF, 14 px | 1.4.3 | 3.76:1 | 4.5:1 | #B91C1C → 6.47:1 |
| 6 | Week arrows small and close together | 20 by 20 pt, 2 pt apart | 2.5.8 | 20 by 20 | 24 by 24, or spacing so that 24 px circles do not overlap | 44 by 44 pt targets around the same icons |
| 7 | Time rows below platform guidance | 40 pt high | 2.5.8 | 40 | 24 for WCAG, which this passes; 44 pt on iOS and 48 dp on Android | 48 high |

## Passed
Time labels, #1F2937 on #FFFFFF, are 14.67:1. The load error has an icon and text, so it does not rely on colour, and it says what to do.

## Not designed yet
- **Focus state**, for every interactive element (2.4.7). A 2 pt ring in #1D4ED8 would be 6.70:1 on white and 6.08:1 on the #F3F4F6 panel.
- **Why "Review change" is unavailable.** Nothing tells the patient to choose a time first. Add a hint such as "Choose a time to continue" that assistive technology can read.

## Only the build can prove
- Screen-reader names, roles and order. The times should be exposed as a labelled single-choice group.
- Whether selection, loading and errors are announced, not only shown.
- Whether a pinned action bar covers the focused row while scrolling.
- The layout at 200% text size.

## Decisions for you
- **Is #2F80ED a brand colour that has to stay?** If so, keep it for large text and graphics, where 3.86:1 meets the 3:1 threshold, and either darken the button or set its label at 18.66 px bold or larger.
- **Dark theme.** If there is one, every ratio above has to be calculated again for it.
