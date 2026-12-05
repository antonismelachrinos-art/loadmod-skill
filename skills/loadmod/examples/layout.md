# Example: layout spec

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** The "Choose new time" screen, iOS and Android, portrait only, 320 to 430 pt wide. Content in order of importance: (1) free times for the chosen day, (2) the days that have free times, (3) the appointment being moved, (4) the €20 fee notice, shown only inside 24 hours. Primary action: "Review change". A day has at most 18 free times. Clinician names run up to 60 characters. Tokens: `space.1` 4, `space.2` 8, `space.4` 16, `space.6` 24; `type.title`, `type.body-large`, `type.body`, `type.caption`; `color.text` #1F2937, `color.text-secondary` #4B5563, `color.action` #1D4ED8, `color.on-action` #FFFFFF, `color.action-tint` #EFF6FF, `color.surface` #FFFFFF, `color.background` #F3F4F6; `size.row` 48, `size.icon` 24; `radius.2` 8.

---

# Layout: Choose new time

**In short:** The times lead, in full-width rows. "Review change" is pinned at the bottom and is the only filled element. The trade-off is that the pinned bar takes space from the list on the smallest phones.

## Sketch (320 pt)

```
┌──────────────────────────────┐
│ ‹  Choose a new time         │  type.title
│                              │
│ Moving: Check-up with        │  type.caption, secondary colour
│ Dr. Alexandra Papadimitriou- │
│ Konstantinou · Tue 10 Mar    │
│ A €20 late-change fee applies│  type.body, only inside 24 h
│                              │
│ ┌─────┐ ┌─────┐ ┌─────┐      │
│ │Thu12│ │Fri13│ │Mon16│  →   │  day row, scrolls sideways
│ └─────┘ └─────┘ └─────┘      │
│ Morning                      │  type.body, secondary colour
│ ┌──────────────────────────┐ │
│ │ 08:30                    │ │  time row, size.row
│ └──────────────────────────┘ │
│ Afternoon                    │
│ ┌──────────────────────────┐ │
│ │ 14:00                  ✓ │ │  selected: tint, outline, check
│ └──────────────────────────┘ │
├──────────────────────────────┤
│ [      Review change       ] │  pinned
└──────────────────────────────┘
```

## Hierarchy
| Level | Element | How it gets its weight | Why |
|---|---|---|---|
| 1 | The times for the chosen day. Once one is picked, the selected row. | The largest text on the screen (`type.body-large`) and the most space. The selected row adds `color.action-tint`, an outline in `color.action` and a check. | They are the answer the patient came to give |
| 2 | "Review change" | The only filled element, pinned at the bottom | The end of the task, within reach of the thumb |
| 3 | Day row, "Morning" and "Afternoon", fee notice | `type.body` | They support the choice. The fee ranks last in content but is a cost, so it is set at reading size and not as a caption. |
| 4 | The appointment being moved | `type.caption` in `color.text-secondary` | Context to check, not to act on |

## Spacing and type
| Region | Space above | Space within | Type role | Alignment |
|---|---|---|---|---|
| Appointment summary | `space.4` | `space.1` | `type.caption` | Left |
| Fee notice | `space.2` | — | `type.body` | Left |
| Day row | `space.6` | `space.2` between days | `type.body` | Left, scrolls sideways |
| Times | `space.4` | `space.2` between rows, `space.6` between Morning and Afternoon | `type.body-large` | Left |
| Action bar | Pinned | `space.4` padding | `type.body-large` | Full width |

Screen margins are `space.4`. The gap between the two groups of times is three times the gap between rows, so the groups read without a divider. The larger gap above the day row separates what the patient checks from what they choose.

## Primary action
Pinned bar, full width, filled `color.action` with a `color.on-action` label, `size.row` high. It is unavailable until a time is chosen. Nothing else on the screen is filled: the selected time uses a tint and an outline, so selecting and confirming do not look like the same thing.

## Small screens, large text, other statuses
- At 320 pt, day items show the weekday over the date.
- At the largest text setting, time rows grow in height, the clinician's name wraps to three lines, and the button label stays on one line.
- With 18 times in a day, the list scrolls under the pinned bar. Bottom padding equal to the bar's height keeps the last row clear of it.
- Selection, the fee notice and error messages each have a reserved place, so they do not shift the rows when they appear.

## Values with no token
- Outline and focus ring width: 2 pt (proposed, no token)
- Unavailable button: `color.background` fill with a `color.text-secondary` label (proposed, no token for a disabled state)

## Decisions for you
- **Pinned bar or button at the end of the list.** Pinned keeps the action in reach while scrolling. At the end of the list it frees space on a 320 pt phone but disappears on long days.
- **Rows or a three-column grid of chips.** I passed on chips. They show more times at once, but rows give larger targets, room for the check, and hold at the largest text size. With at most 18 times, the scroll is short.
