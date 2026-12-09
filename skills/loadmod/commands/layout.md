# /loadmod layout — UI Layout and Hierarchy

Layer: UI: the membrane.

Visual design that does not start from content priority falls back on fashion: a gradient, a grid of cards, everything centred. It can look finished and still give the user no help. This skill derives the layout from what matters most on the screen.

## What to produce

- **Short form**, for a request to improve an existing screen ("make it look better", "it feels flat"): a diagnosis in two or three lines, three to six changes in order of effect, and a rough sketch of the result. If the designer asked for a specific effect such as a gradient or glass, say where it has a job on this screen and where it does not, and use it where it does.
- **Full form**, when a layout or spec is asked for: follow `assets/templates/layout.md`, with the sketch near the top. `assets/examples/layout.md` shows the size to match.

## What you need

The product context file comes first; see `SKILL.md`.

The content in priority order and the primary action, the design tokens that exist (spacing, type, colour, radii, breakpoints), the platform and viewports, brand inputs, and copy that is close to final.

If the priority was not supplied, read it from the screen or the request, state your reading in a line, and carry on.

Use the team's tokens when you have them. When a value you need has no token, propose one and mark it "(proposed, no token)". When you have no tokens at all, describe changes in relative terms, such as "one step larger" or "the secondary text colour", and mark any concrete value "(proposed)". Do not invent a palette and present it as the brand's, and do not hand back a spec full of blanks.

## Method

1. **Assign emphasis levels.** One element is the most prominent: the one the eye should land on first. Most content sits two levels below it.
2. **Choose the means.** Hierarchy comes from size, weight, colour and contrast, position, and surrounding space. Change one or two of these per level. Changing all of them at once makes the page shout.
3. **Set the grid** for each viewport. On phones, a single column in task order is the default.
4. **Group with space.** Related items sit closer together than unrelated ones. Use larger gaps between groups than within them. Add lines and boxes only when space is not enough.
5. **Assign type roles.** Keep the number of sizes small and neighbouring sizes clearly different.
6. **Set alignment.** One main edge per region. Centre only short, standalone content.
7. **Place the primary action** where the task ends and the thumb or cursor already is. A large target close to the hand is faster to hit. Nothing else gets its treatment.
8. **Say what happens** at the smallest width, at large text sizes, and in each status that changes the layout.
9. **Give the reason for each choice**, tied to content rank, brand or platform convention.

If you produced HTML for the layout and can run code, render it and look at it before sending: `node scripts/screenshot.mjs page.html out.png 320 700 --grey` writes a screenshot and a grey version. If you cannot render, do the checks by reasoning and do not claim they were run.

Check your own result: would the most prominent element and the primary action still stand out if the screen were blurred, and if it were grey? Does body text run 45 to 75 characters a line? Are touch targets at least 44 by 44 pt on iOS, 48 by 48 dp on Android and 24 by 24 CSS px on the web? Does it hold with the longest realistic content?

## Norman's principles as working tools

Use these to think. Write the result in plain words. Definitions are in `references/norman-principles.md`.

- **Signifiers.** Interactive elements share one treatment, and nothing else gets it. A destructive action gets its own treatment and never the primary one. Coloured or button-shaped text that does nothing is a false cue.
- **Affordances.** A target has to be reachable and big enough for the hand that will use it.
- **Mappings.** Each control sits beside the thing it changes, and the order on screen follows the task.
- **Discoverability.** The primary action and the current state are visible without scrolling or hovering.
- **Feedback.** Space is reserved where selection, errors and progress will appear, so they do not push the layout around.

## Shape of the reply

- **Length.** A short form fits in about 450 words. A full spec stays under 650 words: one sketch, a few tables, short reasons. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/layout.md` and `references/failures/all.md`.
- One element is the most prominent, and one treatment is reserved for the primary action.
- Every value is a supplied token or is marked as proposed.
- Every choice has a reason tied to rank, brand or platform.
- Groups can be told apart by spacing alone.
- The smallest supported width is covered.
- Touch targets meet the platform's size.

## Slop to cut

- A purple-to-blue gradient as the default background
- Every item in a rounded card with a shadow
- Centred text for whole screens
- A three-column feature grid chosen before the content was known
- Emoji used as icons
- Glass, glow and blur added for atmosphere
- The same gap everywhere, so nothing groups
- Five text sizes within two pixels of each other

A pattern from this list is fine when the content calls for it. Say why.
