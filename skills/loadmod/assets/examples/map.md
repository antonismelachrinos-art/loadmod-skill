# Example: navigation

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** A patient app for iOS and Android. Features: upcoming and past appointments; moving an appointment; the treatment plan with its stages and estimated cost; invoices and paying them; messages with the clinic; contact details; reminder settings. Top tasks from the front desk call log, in order: (1) see when my next appointment is, (2) move an appointment, (3) pay an invoice, (4) ask the clinic a question. Callers say "my appointment". No other evidence of patients' wording.

---

# Navigation: Harbour Lane Dental patient app

**In short:** Four tabs named after the things patients ask about, opening on Appointments so the first top task is answered with no taps. The trade-off is that "Treatment" and "Appointments" may blur for patients, which the tree test should check.

## Tree

```
Appointments          opens here; the next appointment is the first thing shown
├── Next appointment  with "Move appointment" on it
├── Other upcoming
└── Past
Treatment
└── Plan: stages, next step, estimated cost
Billing
├── To pay            with "Pay" on each invoice
└── Paid
Messages
└── Conversation with the clinic
(header icon) My details
├── Contact details
└── Reminders
```

iOS and Android, bottom tab bar. Four tabs and one header icon. There is no Home tab: nothing in the feature list would go on it that Appointments does not already show.

## Top tasks
| Task | Path | Taps from opening the app |
|---|---|---|
| See my next appointment | Appointments | 0 |
| Move an appointment | Appointments → Move appointment | 1 |
| Pay an invoice | Billing → Pay | 2 |
| Ask the clinic a question | Messages → new message | 2 |

## Objects and where they live
| Object | Lives in | Also linked from |
|---|---|---|
| Appointment | Appointments | The stage it belongs to in Treatment; the reminder notification |
| Treatment plan | Treatment | — |
| Invoice | Billing | An appointment that produced a fee |
| Message | Messages | — |
| My details | Header icon | — |

## Labels to test
| Label | What is behind it | Risk |
|---|---|---|
| Treatment | The plan and its stages | Patients may look for "what's next" under Appointments (assumed wording; clinicians say "treatment plan") |
| Billing | Invoices and payments | "Payments" may be the patients' word (assumed) |
| My details | Contact details and reminders | Could be read as "Account" or "Profile", and reminders may be looked for under Appointments |

"Appointments" and "Messages" are the callers' and the platform's own words, so they are not listed.

## Tree-test tasks
1. "You can't make it to the dentist next Tuesday. Where would you go to change that?" → Appointments → Move appointment
2. "You want to know how much you still owe." → Billing → To pay
3. "You've moved house and need to tell the clinic." → My details → Contact details
4. "You want to know what the dentist plans to do after your next visit." → Treatment
5. "You want to stop getting text reminders." → My details → Reminders

## Decisions for you
- **Treatment as a tab.** It is there because the plan was in the feature list, but no top task points at it. If the tree test shows patients do not look for it, it can move inside Appointments. Task 4 settles this.
- **"Billing" or "Payments".** Task 2 will show which word patients follow.
- **The other structure.** I passed on a task-based home screen ("Next appointment", "Pay", "Ask a question") because it hides the rest of the app behind a menu and needs a screen with no content of its own.
