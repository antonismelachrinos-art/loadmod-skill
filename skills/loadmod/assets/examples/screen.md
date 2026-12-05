# Example: screen blueprint

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** The "Choose new time" screen in the flow for moving an appointment. iOS and Android, 320 pt at the narrowest. The patient arrives from appointment details. Data: the appointment being moved (type, clinician, date and time), the free times per day from the booking system, and whether the appointment is less than 24 hours away, in which case a €20 fee applies. A dentist appointment stays with the same dentist. The next screen is "Review change". The designer mentioned a month calendar as one possibility.

---

# Screen: Choose new time

**Purpose:** This screen lets a patient pick a new time for their appointment.
**Arrives asking:** "When can I come instead?"
**Primary action:** Review change · **Secondary:** Call the clinic, shown only when no listed time works

## Content, in order of importance
| Rank | Element | Sample content | If missing |
|---|---|---|---|
| 1 | Free times for the chosen day | 08:30 · 09:15 · 14:00 · 16:45 | Message with "Try again" |
| 2 | Days that have free times | Thu 12 Mar · Fri 13 Mar · Mon 16 Mar | Message with "Try again" |
| 3 | The appointment being moved | Check-up with Dr. Alexandra Papadimitriou-Konstantinou, Tue 10 Mar, 10:30 | Cannot be missing |
| 4 | Late-change fee, inside 24 hours only | "A €20 late-change fee applies." | Hidden when it does not apply |

## Sketch

```
┌────────────────────────────────┐
│ ‹  Choose a new time           │
│ Moving: Check-up with          │
│ Dr. Alexandra Papadimitriou-   │
│ Konstantinou · Tue 10 Mar 10:30│
│ A €20 late-change fee applies. │
├────────────────────────────────┤
│ [Thu 12] [Fri 13] [Mon 16]  →  │
│ Morning                        │
│   08:30                        │
│   09:15                        │
│ Afternoon                      │
│   14:00                    ✓   │
│   16:45                        │
├────────────────────────────────┤
│ [        Review change       ] │
└────────────────────────────────┘
```

The order follows the task, not the ranking. The appointment being moved comes first, small, so the patient can check they are changing the right one. The fee comes before the choice, because the cost has to be known before a time is picked. The times get the most space.

## States to design
- Times loading, on arrival and when the day changes
- A day that filled up while the patient was looking at it
- No free times at all
- Times failed to load
- A chosen time that was taken before the patient confirmed, on return from "Review change"

## Left out
- Month calendar. With few free days, most of a month grid would be days that cannot be chosen. A row of days that have free times shows only what is possible (assumed to scan faster; worth checking in a test).
- Clinician chooser. The rule keeps a dentist appointment with the same dentist, and the system knows the appointment type.

## Assumed
- The primary action stays unavailable until a time is chosen.
- Days and times come back in one response, so the screen loads as a whole.

## Decisions for you
- **Day row or month calendar.** If the bookable range turns out to be long, patients may think in months and the calendar becomes the better choice. The front desk lead knows the range.
- **"Call the clinic".** Shown only in the no-times state, or always? Always is safer for patients who give up; it also competes with the main action.
