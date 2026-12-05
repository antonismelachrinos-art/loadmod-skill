# Example: motion spec

> Fictional. Harbour Lane Dental and everything about it is invented. The CSS below passes `scripts/motion_lint.py`.
>
> **What the designer supplied:** The "Choose new time" and "Change confirmed" screens of the patient app (iOS and Android, built as a web view). Elements: a row of days, a list of time rows, a "Review change" button pinned at the bottom, and the confirmation screen with a check icon and the new time. The brand is calm. Patients are all ages and some use older phones. "Make it feel less static, but nothing flashy."

---

# Motion: Move an appointment

**In short:** One expressive moment: the check on "Change confirmed" draws in once. Everything else is feedback under 200 ms. Selecting a time is the interaction patients repeat most, so it gets the most care and the least movement.

## Budget
- Expressive moment: the confirmation check, once
- Everything else: feedback on press and selection, and the day change

## Tokens
```css
:root {
  --dur-fast: 120ms;
  --dur-base: 200ms;
  --dur-slow: 320ms;
  --ease-out: cubic-bezier(0.2, 0, 0, 1);
  --ease-in: cubic-bezier(0.4, 0, 1, 1);
}
@media (prefers-reduced-motion: reduce) {
  :root { --dur-fast: 0ms; --dur-base: 0ms; --dur-slow: 0ms; }
}
```

## Motion
| Element | Trigger | Job | Property | Duration | Easing | Reduced motion |
|---|---|---|---|---|---|---|
| Time row | Press | Feedback | transform: scale(0.98) | 120 ms | ease-out | Background darkens, no scale |
| Time row | Selected | State change | background, border colour; check fades in | 120 ms | ease-out | Instant |
| Times list | Day changed | Orientation | opacity 0 → 1, translateY 4 px → 0 | 200 ms | ease-out | Instant |
| "Review change" | Becomes available | State change | opacity 0.4 → 1 | 200 ms | ease-out | Instant |
| "Review change" | Press | Feedback | transform: scale(0.98) | 120 ms | ease-out | Background darkens |
| Confirmation check | Screen opens | Expressive | stroke draws in, opacity | 320 ms | ease-out | Shown at once |
| New time | Screen opens | Orientation | opacity, translateY 8 px → 0, 60 ms after the check | 200 ms | ease-out | Instant |

## CSS
```css
.time-row { transition: transform var(--dur-fast) var(--ease-out), background-color var(--dur-fast) var(--ease-out), border-color var(--dur-fast) var(--ease-out); }
.time-row:active { transform: scale(0.98); }
.time-row .check { opacity: 0; transition: opacity var(--dur-fast) var(--ease-out); }
.time-row[aria-checked="true"] .check { opacity: 1; }

.times.is-changing { animation: settle var(--dur-base) var(--ease-out); }
@keyframes settle { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: none; } }

.review-button { transition: opacity var(--dur-base) var(--ease-out), transform var(--dur-fast) var(--ease-out); }
.review-button:disabled { opacity: 0.4; }
.review-button:active:not(:disabled) { transform: scale(0.98); }

.confirm-check path { stroke-dasharray: 48; stroke-dashoffset: 48; animation: draw var(--dur-slow) var(--ease-out) forwards; }
@keyframes draw { to { stroke-dashoffset: 0; } }
.confirm-time { animation: settle var(--dur-base) var(--ease-out) 60ms both; }

@media (prefers-reduced-motion: reduce) {
  .time-row:active, .review-button:active:not(:disabled) { transform: none; }
  .confirm-check path { stroke-dashoffset: 0; animation: none; }
  .times.is-changing, .confirm-time { animation: none; }
}
```

## Not animated, on purpose
- The day row scrolling: the platform's own scroll already feels right.
- Loading of times: the response is usually fast, and a skeleton that flashes for 150 ms is noisier than nothing. If loads take longer than about a second, show placeholder rows without shimmer.
- The fee notice: it carries a cost and should be read, not noticed in motion.

## Decisions for you
- **The check.** Keep it as the one expressive moment, or make the confirmation entirely still for a calmer feel. The check is the only motion a patient would remember.
- **Haptics.** On iOS a light tap on selection would do more than any animation. It needs the web view's native bridge.
