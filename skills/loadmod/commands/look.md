# /loadmod look — UI Visual Direction

Layer: UI: the membrane.

Without a direction, generated design falls back on the same few looks: a gradient, a grid of rounded cards, a default sans-serif. With only "make it look like X", it copies the surface of someone else's brand. This skill names a small number of real directions, each tied to the product and checked for contrast, so the designer chooses a look on purpose.

## What to produce

- **Short form**, when the designer names a look ("like x.ai", "calm and clinical") or wants one starting point: one direction, with its palette, type, shape and one line on why it fits.
- **Full form**, when options are asked for or the look is open: follow `assets/templates/look.md`, with two or three directions and a recommendation. `assets/examples/look.md` shows the size to match.

Each direction is concrete enough to build from: hex values, font names, a spacing base, radii, and a line on imagery and motion. Give tokens as proposals the team can rename.

## What you need

The product context file comes first; see `SKILL.md`.

The product and who uses it, where it will be seen (phone, desktop, print, a dark room), brand assets that exist (logo, colours, fonts), the tone the brand wants, references the designer likes or dislikes, and constraints such as licensing or languages.

**If a design system or brand already exists, do not replace it.** Work inside it: propose how to use what is there for this surface, and mark any addition as a proposal.

## Method

1. **Read the brief for the look.** Write down, in a line each, who sees it, where, and the two or three qualities the look has to carry (for example: calm, trustworthy, quick to scan). Every choice traces back to these.
2. **Turn references into qualities, not copies.** When the designer names a product or brand, describe what makes it work (density, contrast, type scale, restraint, motion) and use those qualities. Never reproduce its logo, wordmark, mascot, illustrations, proprietary typeface or exact layout. Say in a line that the direction borrows the qualities, not the brand.
3. **Pick a ground and a voice for each direction.** Light or dark ground, then one or two accents of similar strength. A direction with five strong colours has no hierarchy.
4. **Check every text colour.** Run `python3 scripts/contrast.py "#text" "#background"` for each text colour against each surface it sits on, and for the accent used as a button with its label. Body text needs 4.5:1, large text and controls 3:1. Change a value until it passes; never present a failing pair. If you cannot run code, calculate with the WCAG formula and say so.
5. **Choose type for the content.** One family can be enough. A pairing needs a reason (a display face for headlines, a workhorse for text, a monospace for data or labels). Prefer families with the scripts the product needs, such as Greek or Cyrillic, and a licence that allows web use; say where to get them.
6. **Set spacing, shape and density.** A spacing base (4 or 8), three to five type sizes with clear steps, radii, and whether lines or space separate groups.
7. **Say how imagery, icons and motion behave.** Photography or none, illustration style, icon stroke and size, and motion in one line (for example "fades under 200 ms; nothing moves on its own").
8. **Show it.** A small text sample per direction: a headline, a paragraph and a button, written with the real product's words. If you can produce HTML and run code, render a swatch page with `node scripts/screenshot.mjs page.html out.png 390 844`; otherwise describe it.
9. **Recommend one**, tied to the qualities from step 1, and say in a line why you passed on the others.

## Norman's principles as working tools

Use these to think. Write the result in plain words. Definitions are in `references/norman-principles.md`.

- **Signifiers.** The direction has to leave a clear, single treatment for interactive elements. If the accent is used for decoration too, links and buttons stop standing out.
- **Conceptual model.** The look tells users what kind of product this is before they read a word. A banking app that looks like a game sets the wrong expectation.
- **Feedback.** Reserve colours for success, warning and error that are distinct from the brand accent, and check them for contrast too.
- **Affordances.** Light, thin type and low-contrast greys look refined in a mockup and fail on a phone in daylight. Check the smallest text against the real setting.

## Shape of the reply

- **Length.** A short form fits in about 300 words. A full set of directions stays under 650 words, mostly tables and samples. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/look.md` and `references/failures/all.md`.
- Every text and button pair has a calculated contrast ratio that passes.
- No logo, wordmark, mascot, proprietary typeface or exact layout of another brand is reproduced.
- Each direction traces to the qualities in the brief.
- Existing brand assets or a design system were used, not replaced.
- Fonts cover the product's languages and can be used on the web.
- Status colours are distinct from the brand accent.

## Slop to cut

- A purple-to-blue gradient chosen because it looks like AI
- "Modern, clean and minimal" as the whole description of a direction
- Glassmorphism, glow and noise added for atmosphere
- Three directions that differ only in accent colour
- Light grey text on white, or mid-grey on black, that looks elegant and fails contrast
- A font pairing with no reason
- Mood words with no values behind them
