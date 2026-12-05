# Example: task flow

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** Patients should be able to move an upcoming appointment in the app. The app already shows appointment details. The booking system returns free slots. A dentist appointment stays with the same dentist; a hygiene appointment can move to any hygienist. Changes less than 24 hours before the appointment cost €20. Whether that fee is charged in the app or added to the next invoice is not decided. How far ahead patients can book is not known. Cancelling is out of scope.

---

# Task flow: Move an appointment

**In short:** Four steps, with a review step before the change is made. One open question shapes the end of the flow: whether the fee is charged in the app.

- User and goal: A patient with an upcoming appointment wants a time that works.
- Ways in: Appointment details in the app. The links in the reminder notification and email also land there, after sign-in if needed (assumed).
- The system already knows: the patient, the appointment and its type, the clinician, and how long until it starts.

## Happy path
| # | User does | System responds | Where |
|---|---|---|---|
| 1 | Opens the appointment and chooses to move it | Checks the time left and loads free times | Appointment details |
| 2 | Chooses a day, then a time | Shows that day's free times and marks the chosen one | Choose new time |
| 3 | Checks the old time against the new one and confirms | Books the new slot and releases the old one | Review change |
| 4 | Reads the confirmation | Shows the new time and offers add-to-calendar | Change confirmed |

The app never asks for the clinician or the appointment type, because it has both.

## Decisions
| After step | If | Then | Otherwise |
|---|---|---|---|
| 1 | The appointment is less than 24 hours away | Show the €20 fee before any time can be chosen. The patient continues to the next check, or keeps the appointment (end: kept original). | Go to the next check |
| 1 | There are free times in the bookable range | Step 2 | End: nothing available |
| 3 | The chosen slot is still free at the moment of confirming | Step 4 | Back to step 2 on the same day, with a message |

## What can go wrong
| At step | What happens | User sees | User can do | Their input |
|---|---|---|---|---|
| 1 | Free times fail to load | Times could not be loaded; the appointment is unchanged | Try again, or call the clinic | Nothing entered yet |
| 2 | Taps the wrong day or time | Nothing at this step; step 3 shows old and new together | "Choose a different time" at step 3 | Day kept |
| 3 | Someone else takes the slot | That time has gone; the appointment is unchanged | Pick another time on the same day | Day kept, time cleared |
| 3 | Connection drops while confirming | The app is checking whether the change went through | Wait, or call the clinic | Kept until the result is known |
| Any | Session expires | Sign-in | Sign in and return to the same step | Day and time kept |

Prevented by design: days with no free times are not offered. Times with a different dentist are not offered. Step 3 cannot be reached without a chosen time. Confirm locks after one press, so the change cannot be made twice.

## Leaving midway
Back goes one step and keeps the chosen day. Cancelling or closing the app at steps 1 to 3 leaves the original appointment untouched and keeps nothing. After step 4 there is nothing to undo; the patient moves the appointment again.

## End states
- Change confirmed
- Kept original: the patient declined the fee or left before confirming
- Nothing available: the patient can call the clinic or keep the appointment

## Rules I assumed
- Reminder links land on appointment details.
- A bookable range exists. Its length is open (front desk lead), so the flow says "the bookable range".

## Diagram

```mermaid
flowchart TD
  A[Appointment details] --> B{Less than 24h away?}
  B -- Yes --> C[Show the fee]
  C -- Keeps appointment --> K[End: kept original]
  C -- Continues --> D{Free times in range?}
  B -- No --> D
  D -- No --> N[End: nothing available]
  D -- Yes --> E[Choose day and time]
  E --> F[Review change]
  F -- Leaves --> K
  F -- Confirms --> G{Slot still free?}
  G -- No --> E
  G -- Yes --> H[End: change confirmed]
```

## Decisions for you
- **The fee.** Charged in the app, or added to the next invoice? A charge adds a payment step after step 3. The practice manager can settle it.
- **Review step or undo.** I kept a review step because the old slot is released at once and could be taken, so an undo cannot be promised. If the booking system can hold the old slot for a few minutes, change-then-undo is one step shorter.
- **Nothing available.** Offering a waiting list here would help, but it is outside what was asked.
