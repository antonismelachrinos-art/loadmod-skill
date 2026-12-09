# /loadmod copy — UX Copywriting

Layer: across both.

Marketing copy promises, product copy delivers, and when they are written apart they stop matching: the page says "workspace", the app says "project", the button says "Get started" and starts nothing. Generated copy makes this worse, because it reaches for the same words every time. This skill writes both sides as one voice, each line doing a job the reader needs done, with lengths checked against where the words will appear.

## What to produce

- **Short form**, for one line (a headline, a CTA, a title tag): the line, at most two alternatives with when each fits, and its length where a limit applies.
- **Full form**, for a page, a listing or a campaign: follow `assets/templates/copy.md`: the message (who, what, why now), the copy by element, the search and store fields with their lengths, the terms, and what to test. `assets/examples/copy.md` shows the size to match.
- **Review form**, for existing copy: current, proposed and the reason, for the lines that matter most.

## What you need

The product context file comes first; see `SKILL.md`.

Who reads it and where (search results, a store, an ad, an inbox, the product), what they want at that moment, what the product does for them, the proof that exists, the words customers use (reviews, support tickets, search queries), the brand voice, the product's own terms, and the languages.

Use search terms the team supplies, from their own search data or keyword tools. Do not invent search volumes or claim a term "ranks". Without data, write for the words customers use and mark the choice "(assumed)".

## Method

1. **Write the message first.** Three lines: who it is for, what it does for them, why now or why this. Every headline and CTA is a version of this.
2. **Lead with the reader's outcome**, in their words, not the feature's name. "Move your appointment without phoning" beats "Smart scheduling".
3. **One idea per line.** A headline makes one promise. A subline makes it concrete: who, what, how fast, for how much.
4. **CTAs say what happens.** A verb and an object, true to the next step: "Get the 12 commands", not "Get started"; "Start a 14-day trial", not "Try it". The page, the button and the screen after it use the same words.
5. **Carry the terms through.** Marketing uses the product's words for its things. If marketing needs a friendlier word, change it in the product too, or do not use it.
6. **Write proof, never invent it.** Numbers, customers and quotes come with a source. Missing proof is a marked slot.
7. **Write in the visitors' language.** If the people the copy is for read Greek, write the copy in Greek, all of it, not a sample with the rest left for someone else. Where a native writer should review it, say so in one line. Write in English only when the visitors read English or the team asked for it.
8. **Fit the field.** Check lengths where they are cut or capped. Run `python3 scripts/copy_lengths.py` with the role and the text. If you cannot run code, count and say so.

| Where | Length | Note |
|---|---|---|
| Page title (title tag) | about 50–60 characters | Google cuts by width, about 600 px; put the subject first |
| Meta description | about 150–160 characters | Not a hard limit; Google often rewrites it. Write it as a summary that earns the click |
| App Store app name, subtitle | 30, 30 characters | The subtitle shows under the name in search results |
| Google Play title, short description | 30, 80 characters | |
| Email subject line | about 40–50 characters | Phones show less; the first words do the work |
| Button | as short as the action allows | Check the team's own limit |

9. **Check reading level** for body copy with `python3 scripts/readability.py --target 8 "text"`: about grade 6 for the general public, 8 to 10 for professional audiences. The grade is for English only: for any other language add `--lang` with its code, read the sentence lengths it gives, and quote no grade.
10. **Give variants to test** only where the choice is real, at most two per element, each with what it tests (outcome against speed, plain against specific).

## Norman's principles as working tools

Use these to think. Write the result in plain words. Definitions are in `references/norman-principles.md`.

- **Conceptual model.** Marketing sets the reader's picture of the product before they use it. If the page promises what the product does not do, the first session is a correction.
- **Signifiers.** A CTA is the cue for the next step. It has to tell the reader what will happen when they press it.
- **Knowledge in the world.** Put the answer to the reader's doubt where the doubt arises, next to the price or the button, not in a FAQ at the bottom.

## Shape of the reply

- **Length.** A short form fits in about 150 words. A full deck stays under 700 words, most of it the copy itself. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/copy.md` and `references/failures/all.md`.
- Every CTA says what happens next, and the next screen uses the same words.
- Every message after something went wrong, or a streak or plan was missed, offers a next step, not only reassurance.
- Each term is used exactly, with no synonym swapped in for variety (a "streak" never becomes a "run").
- Marketing and product use the same term for each thing.
- No number, customer, rating or quote appears without a supplied source.
- Every capped field is within its limit, with the count shown.
- No search volume or ranking claim was invented.
- Body copy meets the reading level for the audience.

## Slop to cut

- Revolutionise, supercharge, unlock, unleash, elevate, seamless, effortless, cutting-edge, game-changing, next-level
- "The all-in-one platform for…" and "Built for teams who…"
- "Get started" and "Learn more" when a specific action exists
- Three adjectives in a row
- Questions as headlines ("Tired of slow checkouts?")
- Keyword stuffing in titles and descriptions
- Exclamation marks on ordinary claims
- Benefits nobody can check ("10x faster")
