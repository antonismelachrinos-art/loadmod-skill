# Example: design brief

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** The practice manager asked to "add a reschedule button to the app". Appointments can only be moved by phone, Mon–Fri 08:00–18:00. The call log shows about 40 reschedule calls a week last quarter. Changes inside 24 hours carry a €20 fee. The front desk lead says changes are confirmed by voice and some patients ring back to check. The app already lists upcoming appointments, and the booking system exposes free slots through an API. A dentist appointment stays with the same dentist; a hygiene appointment can move to any hygienist. Target from the practice manager: half of reschedules done in the app within three months, with no rise in no-shows. Out for now: cancelling, first bookings, changing dentist.

---

# Design brief: Move an appointment in the patient app

**In short:** Patients can only move an appointment by phone, in opening hours, without seeing which times are free. Ready to design once the fee question below is answered.

## Request and problem
- Asked for: "Add a reschedule button to the app."
- Problem behind it: A patient who cannot make an appointment has no way to move it outside opening hours, and cannot see what is free or what the change will cost.

## User and job
- User: Existing patient with an upcoming appointment. Opens the app a few times a year.
- Job story: When something comes up and I can't make my appointment, I want to move it to a time that works, so I can keep my treatment on track without phoning.
- How they think it works today: "I ring the desk and they find me another time." (assumed; check how callers phrase it)

## Where it breaks today
| Today | Where it breaks | Evidence |
|---|---|---|
| Patient phones the front desk | No way to change outside Mon–Fri 08:00–18:00 | Clinic hours |
| Front desk finds a new time by hand | Patients cannot see free times; about 40 reschedule calls a week | Call log, last quarter |
| €20 fee for changes inside 24 hours | Patients learn the cost on the call, after deciding to move | Clinic policy |
| Change confirmed by voice only | Some patients ring back to check the new time | Front desk lead |

The first three are about not seeing what is possible, or what it costs, before acting. The fourth is about not being sure what happened afterwards, so the design needs a confirmation the patient can keep.

## Constraints
- The app already lists upcoming appointments.
- The booking system exposes free slots through an API.
- A dentist appointment stays with the same dentist. A hygiene appointment can move to any hygienist.
- The late-change fee stays as it is.

## Success
- Measure: Half of all reschedules are completed in the app with no phone call, within three months of release.
- Must not get worse: no-shows.

## Out of scope
- Cancelling without rebooking. It stays on the phone, so staff can offer alternatives.
- Booking a first appointment.
- Changing dentist.

## Open questions
| Question | Why it changes the design | Who can answer |
|---|---|---|
| Is the fee charged in the app or added to the next invoice? | Decides whether the flow has a payment step | Practice manager |
| How far ahead can patients book? | Sets the date range and the "nothing free" case | Front desk lead |
| What happens to the reminder already sent for the old time? | Decides what the confirmation says | Booking system owner |

## Decisions for you
- **Framing.** I wrote this as the patient's problem. The clinic's version, staff time on calls, is served by the same measure, so it appears as a benefit and not as the problem. Say if the brief is for an audience that needs it the other way round.
- **The one assumption.** Check how patients describe the task before design starts, or leave it for the first test.
