# Task flow: [goal]

**In short:** [how many steps, the one structural choice, and anything that blocks the flow]

- User and goal: [ ]
- Ways in: [in-app, notification, email link]
- The system already knows: [ ]

## Happy path
| # | User does | System responds | Where |
|---|---|---|---|
| 1 | | | |

## Decisions
| After step | If | Then | Otherwise |
|---|---|---|---|
| | | | |

## What can go wrong
| At step | What happens | User sees | User can do | Their input |
|---|---|---|---|---|
| | | | | |

Prevented by design: [the errors the flow rules out, and how]

## Leaving midway
[One rule, or a line per step: what back, cancel and closing the app do, and what is kept.]

## End states
- [each one, including the unsuccessful ones]

## Rules I assumed
- [any rule that was not supplied, with its value left as a slot and who could settle it]

## Diagram

Include when the flow has three or more branches, or when asked.

```mermaid
flowchart TD
  A[Entry] --> B{Decision?}
  B -- Yes --> C[Step]
  B -- No --> D[End state]
```

## Decisions for you
- [at most three, each with what would settle it]
