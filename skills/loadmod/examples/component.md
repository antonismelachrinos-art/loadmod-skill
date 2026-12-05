# Example: component spec

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** A row for choosing one time from a day's free times, on iOS and Android, touch first with external keyboards supported. A day has at most 18 times. The system already has `List item` (default and pressed states, full-row target, no selected state) and `Radio` (the target is the control only; its label uses `type.body`). Tokens: `space.2` 8, `space.4` 16; `type.body-large`, `type.body`; `color.text` #1F2937, `color.action` #1D4ED8, `color.action-tint` #EFF6FF, `color.surface` #FFFFFF, `color.background` #F3F4F6; `size.row` 48, `size.icon` 24; `radius.2` 8. There is no token for a pressed surface or a focus ring. The app is used in English and Greek.

---

# Component: List item, selectable variant

**In short:** Extend `List item` with a "selectable" variant. `Radio` has the right behaviour, but its target is the control only and its label is too small for the main content of a screen. A new component would duplicate `List item` for a single use.

## Use
- Use when: the user picks exactly one option from a short list, and each option fits on one line.
- Not when: several options can be chosen → use `Checkbox row`. More than about 20 options → a list with search.

## Anatomy
| # | Part | Required | Notes |
|---|---|---|---|
| 1 | Container | Yes | Full width of the content column |
| 2 | Label | Yes | The time, in the device's 12- or 24-hour format |
| 3 | Selection mark | When selected | A check at the trailing edge. Its space is always reserved, so labels do not shift. |

## Variants
| Variant | Use case that needs it |
|---|---|
| Selectable | The list of times on "Choose new time" |

## States
| State | What changes | Token | Cue besides colour |
|---|---|---|---|
| Default | Container and label at rest | `color.surface`, `color.text` | — |
| Hover | Does not apply: touch first | | |
| Focus | 2 pt ring outside the container | `color.action` | The ring |
| Pressed | Container darkens one step | #E5E7EB (proposed, no token) | — |
| Selected | Tinted container, 2 pt outline, check shown | `color.action-tint`, `color.action` | Outline and check |
| Disabled | Does not apply: a time that is taken is removed from the list. A greyed-out time the patient cannot have is noise. | | |
| Loading | A placeholder row of the same height | `color.background` | — |
| Error | Does not apply at row level: a failed choice is reported for the whole screen | | |

## Behaviour
| Input | Result |
|---|---|
| Tap anywhere on the row | Selects it at once, clears any other selection, and makes "Review change" available |
| Tap the selected row | No change. A choice is replaced, not cleared. |
| External keyboard | Arrow keys move between rows and select. Tab leaves the group. |

## Content
- Shortest and longest: "8:30" and "12:45 μ.μ." (Greek, 12-hour)
- When too long: cannot happen at supported widths. At the largest text setting the row grows in height.

## Accessibility
- Role and name: a radio button in a radio group named for the day, such as "Times on Thursday 12 March". The name is the time.
- Announced: selected or not selected, and the position in the list.
- Focus: the ring is 6.70:1 against `color.surface` and 6.08:1 against `color.background`.
- Target size: the whole row, `size.row`.

## Tokens
| Part | Property | Token |
|---|---|---|
| Container | Minimum height | `size.row` |
| Container | Horizontal padding | `space.4` |
| Container | Corner radius | `radius.2` |
| Label | Type | `type.body-large` |
| Selection mark | Size | `size.icon` |
| Between rows | Gap | `space.2` |
| Outline and ring | Width | 2 pt (proposed, no token) |

## Do and don't
- Do: group rows under "Morning" and "Afternoon" when a day has more than six times.
- Don't: show taken times struck through. The patient is looking for what they can have.

## Decisions for you
- **Removing taken times.** Check that this matches how the rest of the product treats options that are not available. If other lists disable them, this one should too.
- **A focus token.** Reuse `color.action` for the ring, as here, or add a dedicated token so focus can change without changing the brand colour.
