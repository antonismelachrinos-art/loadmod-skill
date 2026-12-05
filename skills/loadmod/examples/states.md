# Example: state matrix

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** Four screens for moving an appointment, each designed in its ideal state only: Appointment details, Choose new time, Review change, Change confirmed. Free times come from the booking system in one request per day. A day has at most 18 free times. Clinician names run up to 60 characters. Changes less than 24 hours before the appointment cost €20. Not decided: whether the fee is charged in the app, how far ahead patients can book, and whether reminders update on their own. The clinic can cancel an appointment from its side at any time.

---

# States: Move an appointment

**In short:** Fourteen states are missing. Three need a decision before the rest can be drawn: what the app does when it does not know whether the change went through, whether a slot can be held during review, and what the confirmation says about the fee.

## States to design
| Where | State | When | User sees | User can do | Their work |
|---|---|---|---|---|---|
| Appointment details | Fee applies | The appointment is less than 24 hours away | The €20 fee, before any time can be chosen | Continue, or keep the appointment | Nothing entered |
| Choose new time | Loading | On arrival, and when the day changes | The appointment summary at once; placeholder rows where times will be | Go back, or pick another day | Day kept |
| Choose new time | Day just filled | The last free time on the shown day is taken. Days with no times are not offered, so this happens only while looking. | "This day is now full", and the next day with free times | Jump to that day | Nothing entered |
| Choose new time | Nothing free | No free times in the bookable range (open) | No times with this clinician; the appointment is unchanged | Call the clinic, or keep the appointment | Nothing entered |
| Choose new time | Failed to load | Booking system or connection failure | Times could not be loaded; the appointment is unchanged | Try again, or call the clinic | Day kept |
| Choose new time | Many times | A day with up to 18 free times | Times grouped as morning and afternoon | Scroll and choose | — |
| Choose new time | Long name | A clinician name of up to 60 characters | The name wraps to two lines and is never cut off | As normal | — |
| Review change | Confirming | Confirm pressed | Progress on the button, which locks so the change cannot be made twice | Wait | Pending |
| Review change | Time just taken | Someone else books the slot first | That time has gone; the appointment is unchanged | Choose another time on the same day | Day kept, time cleared |
| Review change | Result unknown | Connection lost while confirming | The app is checking whether the change went through | Wait, or call the clinic | Pending until checked |
| Review change | Appointment gone | The clinic cancelled it in the meantime | The appointment was cancelled by the clinic | See appointments, or call the clinic | Lost, and the message says so |
| Any step | Session expired | Sign-in times out | Sign-in | Sign in and return to the same step | Day and time kept |
| Change confirmed | Moved | The change succeeded | The new date and time, and [that reminders are updated] | Add to calendar; done | Saved |
| Change confirmed | Moved, with fee | The change succeeded inside 24 hours | As above, plus the fee and [where it will appear] | Done | Saved |

## Not needed
Partial loading, because times arrive in one request. Permission states, because every signed-in patient can move their own appointment. An empty state on "Change confirmed", because the screen exists only after a success.

## Limits used
- At most 18 free times in a day
- Clinician names up to 60 characters
- The bookable range (open; front desk lead)
- How long the status check takes after a lost connection (open; booking system owner)

## Decisions for you
- **Result unknown.** What does the app do if the check has not answered after a set wait: keep waiting, or tell the patient they will be notified? It depends on how long the check takes.
- **Time just taken.** If the booking system can hold a slot for a few minutes during review, this state disappears. Worth asking before designing it.
- **Fee wording.** The two bracketed items on "Change confirmed" depend on facts that are not decided: where the fee appears, and whether reminders update on their own.
