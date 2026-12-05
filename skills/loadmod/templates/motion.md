# Motion: [screen, page or product]

**In short:** [the one expressive moment, and what everything else does, in two lines]

## Budget
- Expressive moment: [one, or none]
- Everything else: feedback, state change, orientation or waiting

## Tokens
```css
:root {
  --dur-instant: 0ms;
  --dur-fast: 120ms;     /* hover, press */
  --dur-base: 200ms;     /* open, close, move */
  --dur-slow: 320ms;     /* the one expressive moment */
  --ease-out: cubic-bezier(0.2, 0, 0, 1);     /* entering */
  --ease-in: cubic-bezier(0.4, 0, 1, 1);      /* leaving */
  --ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);/* moving within the screen */
}
@media (prefers-reduced-motion: reduce) {
  :root { --dur-fast: 0ms; --dur-base: 0ms; --dur-slow: 0ms; }
}
```

## Motion
| Element | Trigger | Job | Property | Duration | Easing | Reduced motion |
|---|---|---|---|---|---|---|
| | | | | | | |

## CSS
```css
/* the rules for the elements above, using the tokens */
```

## Not animated, on purpose
- [element — why]

## Decisions for you
- [at most three, each with what would settle it]
