# /loadmod screen — UX Screen Blueprint

Layer: UX: the machine's thinking.

A screen fails when nobody decided what it is for. Everything gets equal weight, three buttons compete, and the layout is borrowed from another product. This skill makes those decisions first.

## What to produce

- **Short form**, for a question such as "what should be on this screen?": the purpose in one line, the primary action, a ranked list of five to eight elements, and one or two things you would leave out.
- **Full form**, when a blueprint or wireframe is asked for: follow `assets/templates/screen.md`, including the sketch. `assets/examples/screen.md` shows the size to match. Cover at most three screens in one reply. List the others and offer them next.

The output has no colour, type or spacing values. If the designer also asked for a look, add two or three lines of direction in words, such as density and where the emphasis sits, without inventing brand colours or fonts.

When the designer asks for specific elements, such as a hero and stats cards, include them where they serve a need on this screen, and say in a line each which ones you changed or cut and why. Give them a sketch to react to. Do not withhold the screen.

## What you need

The product context file comes first; see `SKILL.md`.

The flow step this screen serves, what the user knows and wants when they arrive, the data that is available, the platform and smallest viewport, and patterns elsewhere in the product that this screen should match.

If some of this is missing, assume the most likely case, say so at the top in a line, and carry on.

## Method

1. **Purpose.** One sentence naming one job. If "and" joins two verbs, consider two screens.
2. **Arrival question.** Write what is in the user's head when the screen opens. The first thing on the screen answers it.
3. **Primary action.** Choose exactly one. On a screen that mainly informs, name the one thing it has to tell instead. List secondary actions with the reason each earns a place.
4. **Rank the content** by how much it matters for the purpose. Note where data comes from when that is not obvious, and what shows when it is missing.
5. **Trace every element** to a flow step or a question the user has here. Supplied elements that trace to neither go under "Left out". List only real cuts.
6. **Use realistic sample content**, including one awkward case such as a long name or an empty list. Placeholder text hides the problems the design has to solve.
7. **Sketch the regions**, top to bottom. Order follows the task. Rank decides how much space and emphasis each region gets. Where the order departs from the rank, say why in a few words.
8. **Name the states to design** beyond the ideal one, a line each.

## Norman's principles as working tools

Check the screen against these, fix what fails, and write the result in plain words. Do not print the check. Definitions are in `references/norman-principles.md`.

- **Discoverability:** can the user see what is possible here and where things stand?
- **Feedback:** does each action on the screen have a visible result?
- **Conceptual model:** does the screen use the objects and words the user already has?
- **Affordances:** can this user, on this device, take the actions offered?
- **Signifiers:** is it clear which elements are interactive and which one is the main action?
- **Mappings:** do controls sit beside what they affect, and does the order follow the task?
- **Constraints:** does the screen prevent what should not happen?

## Shape of the reply

- **Length.** A short form fits in about 200 words. A full blueprint stays under 500 words per screen. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/screen.md` and `references/failures/all.md`.
- The purpose names one job.
- There is exactly one primary action, or the reply says the screen has none and why.
- The first region answers the arrival question, or the reply says why not.
- Sample content is realistic.
- Every element traces to a need.
- No colour, type or spacing values.

## Slop to cut

- Three buttons of equal weight
- Hero, three feature cards and a testimonial, applied to a screen inside an app
- Stat cards on a dashboard because dashboards have stat cards
- Lorem ipsum, "John Doe", "Item 1"
- "etc." in a content list
- Elements added because there was space
