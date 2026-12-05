# Example: critique

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** A first draft of the "choose a new time" screen for moving an appointment, as a static mockup in one state. It has the title "Reschedule", a line under it naming the appointment being moved, a full month calendar, a row of small grey time chips under the calendar, and three full-width buttons of equal weight at the bottom: "Continue", "Cancel appointment" and "Call us". The €20 fee for changes inside 24 hours appears on the next screen. Users are patients on their phones. Detailed design stage. Structure and wording are open. The same-clinician rule and the fee policy are fixed. Cancelling is out of scope for this release.

---

# Critique: Choose a new time (first draft)

**Verdict:** Two things need fixing before the review. A button that cancels the appointment sits beside the main action and looks the same, and the €20 fee is hidden until after the patient has chosen a time. The day-then-time structure works and should stay.
**Reviewed as:** A patient moving an existing appointment on a phone, at detailed design, from one static state.

## Fix first

### 1. "Cancel appointment" button: looks like the main action — Blocker if it cancels without a confirmation step, which this state does not show
A patient backing out of the change is likely to read "Cancel" as "cancel this change" and lose the appointment instead.
**Fix:** Remove it. Cancelling is out of scope for this release, and leaving the screen is what the back control is for.

### 2. Late-change fee: not shown until the next screen — Major
Inside 24 hours the patient picks a time before learning that it costs €20, and the cost bears on whether they want to move it at all.
**Fix:** State the fee above the day chooser whenever it applies.

## Then

### 3. Three equal buttons: nothing marks the main action — Major
The patient likely has to read all three to find the one that moves them forward.
**Fix:** One filled button. Make "Call the clinic" a text link that appears with the no-times message, where it is needed.

### 4. "Continue": does not say what happens next — Minor
It is likely unclear whether pressing it commits the change.
**Fix:** "Review change".

### 5. Month calendar: mostly days that cannot be chosen — Minor
With few free days, most of the grid is unavailable cells, and it likely pushes the times off the first screen on small phones.
**Fix:** A row of the days that have free times. If the calendar has to stay, open it on the first available day and make available days stand out.

### 6. Time chips: small and grey — Minor, estimated from the mockup and not measured
Likely mis-taps on neighbouring times, and hard to read outdoors.
**Fix:** One full-width row per time, at least 44 pt tall, with text at 4.5:1 contrast or better.

Since wording is open, the labels I would use: title "Choose a new time", main button "Review change", link "Call the clinic".

## What works
- Day first, then time, matches how people ask for a change ("can I come Thursday instead?").
- The appointment being moved is named under the title, so the patient can check they are changing the right one.

## Could not judge from this
- Whether the patient can tell which time they picked, and whether that works without colour. No selected state is shown.
- Loading, empty and error states, and what happens when a chosen time is taken.

## Decisions for you
- **Where "Cancel appointment" came from.** If a stakeholder asked for it, it needs its own flow with a confirmation, not a button on this screen.
- **Calendar or day row.** The day row suits a short bookable range. If patients can book months ahead, the calendar may be the better fit.
