# Example: copy for a flow

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** Four screens for moving an appointment (Appointment details, Choose new time, Review change, Change confirmed) and their states: fee applies, day just filled, nothing free, failed to load, time just taken, result unknown, appointment cancelled by the clinic, moved, moved with fee. No brand voice guide. English, to be translated into Greek. Buttons up to 24 characters, titles up to 30. Changes less than 24 hours before the appointment cost €20. Callers say "my appointment". Not decided: where the fee appears, whether reminders update on their own, how far ahead patients can book, and what the app does after checking an unknown result.

---

# Copy: Move an appointment

**In short:** Copy for all four screens and their states, ready to place. Five pieces contain a fact in [brackets] that is not confirmed; they are listed under "To confirm". There is no voice guide, so the copy is plain.

## Copy
| Screen · state | Element | Copy | Note |
|---|---|---|---|
| Appointment details | Button | Move appointment | |
| Appointment details · fee applies | Notice | Your appointment is in less than 24 hours. Moving it costs €20. | The cost comes before the choice |
| Appointment details · fee applies | Buttons | Choose a new time · Keep my appointment | |
| Choose new time | Title | Choose a new time | |
| Choose new time | Button | Review change | Nothing is final yet, and the label says so |
| Choose new time · day just filled | Message | Thursday 12 March is now full. The next day with free times is Friday 13 March. | |
| Choose new time · day just filled | Button | Show Friday 13 March | |
| Choose new time · nothing free | Message | Dr. Papadimitriou-Konstantinou has no free times [in the next 8 weeks]. Your appointment hasn't changed. | |
| Choose new time · nothing free | Buttons | Call the clinic · Keep my appointment | |
| Choose new time · failed to load | Message | We couldn't load the free times. Your appointment hasn't changed. | |
| Choose new time · failed to load | Button | Try again | |
| Review change | Title | Review your change | |
| Review change | Labels | New time · Replaces | "Replaces" makes clear the old time goes away |
| Review change | Button | Confirm new time | This is the commitment |
| Review change | Link | Choose a different time | |
| Review change · time just taken | Message | 14:00 on Thursday 12 March has just been taken. Your appointment hasn't changed. | |
| Review change · time just taken | Button | Choose another time | |
| Review change · result unknown | Message | We lost connection while moving your appointment. We're checking whether it went through. [You don't need to do anything yet.] | Says plainly that the result is not known |
| Review change · appointment cancelled | Message | The clinic has cancelled this appointment, so it can't be moved. [Call the clinic to book a new one.] | |
| Change confirmed | Title | Your appointment has moved | |
| Change confirmed | Body | Thursday 12 March at 14:00 with Dr. Papadimitriou-Konstantinou. [We've updated your reminders.] | |
| Change confirmed · with fee | Body | A €20 late-change fee will appear [on your next invoice]. | |
| Change confirmed | Buttons | Add to calendar · Done | |

Every message about a failure says what became of the appointment, because that is the patient's first question.

## Terms
| We say | Not |
|---|---|
| appointment | booking, visit, slot |
| move | reschedule, rebook, amend |
| time, free times | slot, availability |
| late-change fee | penalty, charge, fine |
| the clinic | the practice, the surgery |

## To confirm
- Where the fee appears. Affects the fee line on "Change confirmed". Practice manager.
- Whether reminders update on their own. Affects the confirmation body. Booking system owner.
- How far ahead patients can book. Affects the "nothing free" message. Front desk lead.
- What the app does after checking an unknown result. Affects the last sentence of that message. Booking system owner.
- What a patient should do when the clinic has cancelled. Affects the last sentence of that message. Front desk lead.

## Decisions for you
- **"Move" or "reschedule".** I used "move" because it is the plainer word. If the call notes show patients say "reschedule", swap it everywhere, including the first button.
- **Greek.** Two messages put a date in the middle of a sentence ("Thursday 12 March is now full", "14:00 on Thursday 12 March has just been taken"). Ask the translator whether the word order survives.
