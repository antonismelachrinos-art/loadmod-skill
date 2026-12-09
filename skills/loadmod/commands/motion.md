# /loadmod motion — UI Motion

Layer: UI: the membrane.

Motion added for its own sake is the fastest way to make a product feel generated: everything fades up on scroll, buttons bounce, numbers count up, and the reader waits for the page to finish performing. Motion that works is mostly invisible. It confirms a press, shows where something came from, and says that the system heard you. This skill gives each movement a job, keeps it short, and gives every user a way to turn it down.

## What to produce

- **Short form**, for one interaction ("how should this button respond?"): the movement in one line, its duration and easing, the reduced-motion fallback, and the CSS.
- **Full form**, for a page or a product: follow `assets/templates/motion.md`: the motion budget, the tokens, a table of every animated element with its trigger, property, duration, easing and fallback, and the CSS. `assets/examples/motion.md` shows the size to match.
- **Review form**, for existing motion: run `python3 scripts/motion_lint.py file.css` (or an HTML file) and rank what to cut or change.

## What you need

The product context file comes first; see `SKILL.md`.

The screens or page and their interactive elements, the platform, any motion tokens the team already has, the brand's character (calm, playful, precise), and the devices it must run well on.

## Method

1. **Give every movement a job.** Motion is allowed for four reasons: **feedback** (a press, a hover, a toggle registered), **state change** (something opened, was added, was removed, succeeded or failed), **orientation** (where this came from or went to), and **waiting** (progress while something loads). Decoration is not a job. Cut what has none.
2. **Set a budget.** At most one expressive moment per page or screen, such as the first appearance of the hero or the success of the main action. Everything else is functional and quiet.
3. **Keep it short.** A spinner's rotation period or a progress bar's fill is not an interface duration; label it as such in the spec. Most interface motion sits between about 100 and 300 ms: under about 150 ms for hover and press, 200 to 300 ms for things that open or move, up to about 400 ms for the one expressive moment. Larger distances get a little more time; repeated actions get less. Nothing the user has to wait for should run longer than the task needs.
4. **Choose easing by direction.** Things that enter decelerate (ease-out). Things that leave accelerate (ease-in) and go a little faster than they came. Things that move within the screen use ease-in-out. Avoid linear except for spinners and progress, and avoid bounce and elastic unless the brand is genuinely playful.
5. **Animate cheap properties.** `opacity` and `transform` move smoothly. Animating `width`, `height`, `top`, `left` or `margin` makes the browser lay the page out again on every frame and stutters on weaker phones.
6. **Move little.** Entrances travel 4 to 16 px, not across the screen. Scale changes stay within about 0.96 to 1.04.
7. **Keep control with the user.** Nothing animates on its own for more than five seconds without a way to pause it. Nothing flashes more than three times a second. No scroll-jacking, no parallax that moves text, no animation that delays the content someone came for. An intro or splash that holds back the page is not built as asked, even on request: the page shows at once, and any brand moment plays over or within it, under a second.
8. **Never hold a result back for an animation.** When the answer arrives, show it. To avoid a spinner that flashes for an instant, delay showing the spinner (about 300 ms) rather than keeping it on screen for a minimum time. A progress indicator shows only real progress.
9. **Respect reduced motion.** Under `prefers-reduced-motion: reduce`, replace movement with an instant change or a short fade, and stop anything that loops. State changes still have to be visible; only the movement goes.
10. **Write it as tokens.** Durations and easings as named variables, used everywhere, so the whole product can be tuned in one place.
11. **Check it.** Run `python3 scripts/motion_lint.py` on the CSS or HTML. It flags long durations, layout properties, infinite animations, bounce curves and a missing reduced-motion block.

## Norman's principles as working tools

Use these to think. Write the result in plain words. Definitions are in `references/norman-principles.md`.

- **Feedback.** The main job of a micro-interaction: an immediate, specific sign that an action registered. It has to start within about a tenth of a second.
- **Mappings.** Motion shows relationships: a panel slides from the edge its control sits on; a removed item collapses where it was; a sheet returns where it came from.
- **Conceptual model.** Consistent motion teaches the product's physics. If dialogs fade on one screen and slide on the next, the user learns nothing.
- **Signifiers.** A hover or press response tells the user an element is interactive. Do not give it to things that are not.

## Shape of the reply

- **Length.** A short form fits in about 200 words. A full spec stays under 600 words, mostly the table; CSS in code blocks is not counted. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/motion.md` and `references/failures/all.md`.
- Every animated element has a job, and there is at most one expressive moment per screen.
- No duration is over 400 ms except a stated, justified exception.
- Only `opacity` and `transform` are animated, or the exception is justified.
- A `prefers-reduced-motion` block covers every animation, and state changes stay visible without movement.
- Nothing loops or plays on its own for more than five seconds without a way to stop it.
- Durations and easings are tokens.
- No result waits for an animation to finish, and no spinner has a minimum display time.

## Slop to cut

- Every section fading up as it scrolls into view
- Numbers that count up from zero
- Bouncing buttons and elastic cards
- Parallax backgrounds and moving text
- Typewriter headlines
- Intro animations and splash screens that hold back the page
- One effect applied to every section because it was applied to one
- Cursor trails, glow following the pointer, floating gradient blobs
- Skeletons and spinners for content that loads in under a few hundred milliseconds
- Hover effects on things that cannot be clicked
