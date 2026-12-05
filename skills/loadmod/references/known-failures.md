# Known failures

Mistakes this skill made in blind tests against the same assistant without it, and what to do instead. Before sending a reply, read the section for the command you ran and the section for all commands. Add your own as you find them.

## All commands

- Sample content counts. In the stability test, most slips into invention happened inside sketches, tables and example copy, not in the analysis: a plausible price, card rule or delivery time where a slot belonged.
- With a product context file, dropped team details to keep the reply short: a touch-target size, the second language, a voice rule such as no emoji. In blind tests a plain assistant that used every detail beat the command in those cases. Apply the context in full.
- Answered every request with the full template, including one-line asks. Size the reply to the request.
- Printed its own checklist and framework labels in the reply. Graders read them as filler.
- Left blanks or asked for another round after the designer said "go ahead". Make the call and mark it.
- The worked example broke the command's own rules. Treat the example as a guide to size and tone, and still run the checks.

## frame

- Lost to a plain reply that gave a scope and an in-or-out list for a fixed deadline. When a deadline is given, include what fits in it, as a marked proposal.
- Returned empty persona rows when personas were asked for. Give short hypotheses marked as assumptions.

## flow

- In the re-run, one run ended the "too late" branch with "Nothing in this flow". Every dead end names a way out, even if it is support or cancel and reorder.
- In the stability test, one run stated courier behaviour as fact in the decisions table and diagram. Every rule not supplied is listed under the assumed rules, wherever it appears.
- Left a supplied rule out of the diagram while it was in the table. Check the two against each other.
- Stated an added rule, such as a grace period, as fact.

## map

- Answered a request to tidy labels with questions and no proposal.
- Listed every label in the tree as uncertain. List only the ones that are.

## states

- In the re-run, one run described bank verification as fact in a state row. How payment providers behave is an assumption unless stated.
- In the stability test, one run marked card rules (open) in the table but then stated "Visa or Mastercard" and "16 digits" in the error copy. The copy carries the same slots as the table.
- Produced 46 states where about 15 needed designing.
- Put all states in one long table. Split by where they occur when there are more than about 12.

## screen

- In the stability test, one run treated refund status as available data in a cancelled state. Data that was not listed is a slot or a question.
- Left states as a bare to-do list when told to decide. For the two or three states that change the layout, say what the screen does.
- Declined the visual part of a request outright. Give two or three lines of direction in words.
- Cut elements the designer asked for without saying so.

## words

- In the stability test, one run rewrote errors that stated the problem without saying what to do, and all three ran past the length a set of four messages needs.
- Wrote "nothing was charged" as fact in an error message. Put unconfirmed facts in brackets, and offer a version that makes no claim.
- Delivered copy in one wide table with brackets and sample dates mixed in. Keep strings clean, one table per screen, variables in {braces}.

## layout

- In the stability test, two of three runs put invented prices, sizes or delivery times into sketches, once labelled "illustrative". Unsupplied values go in [brackets].
- Returned a spec in which every value was a placeholder. Propose values and mark them.
- Gave the selected item and the primary button the same fill.

## component

- Lost to a plain reply that specified timings and edge cases engineering would ask about: hold-to-repeat, a guard against deleting on fast taps, minimum equal to maximum. Cover them.
- Presented an invented token name in a table before saying it did not exist.

## look

- In the blind test, the reply ran past its length guide (about 1,200 words for three directions) and the explanation of what it changed from the request was split across three places. Say it once, at the top, in two or three sentences.

## motion

- In the re-run, two runs set a spinner turn of 800 to 900 ms without saying it is a rotation period, not a transition. Label it.
- In the stability test, one run kept the sending spinner on screen for a minimum of 400 ms, holding the result back. Delay the spinner instead.
- In the blind test, asked for a 3-second intro and six effects on every section, the command built all of it and voiced the concern after; the grader preferred the reply that cut the intro and scoped the effects. Cut what holds back content or cannot be stopped; scope the rest, and say why in one line.

## access

- Failed a small target outright where the WCAG spacing or inline exception applied. Check the exceptions in 2.5.8 before failing a target.
- Answered a yes-or-no question with a 2,000-word review.
- Omitted notes a developer could paste into the handoff. Add them when the review is before handoff.

## copy

- In the stability test, one run wrote a kind streak-broken message with no next step, and another swapped "streak" for "run". Give a way forward; keep terms exact.
- In the blind test, the explanation of why it did not stuff keywords ran to five sentences. One or two are enough.

## page

- In the re-run, one run wrote "No card needed" in the hero and the FAQ, a policy nobody stated. Promises about money, cards and commitments are slots until the team confirms them.
- In the stability test, one run promised "the same desk every day", a product detail nobody supplied. Copy promises only what the team stated.
- In the blind test, the command wrote the page in English and left the Greek to "a native copywriter" for a Greece-only product; the grader preferred the reply that wrote it all in Greek. Write in the visitors' language.
- Both forms, with and without the command, went past four fields with conditional and optional extras. Leave out what does not change the next step.

## critique

- In a functional test, one contrast ratio sampled from a screenshot was hedged ("about … in this screenshot") and the next was not. Every ratio read from an image says it is an estimate from the image, each time it appears.
- Cut a requested list of 20 to fewer on its own authority. Give what was asked: top ones in full, the rest as one line each.
- Labelled findings with principle names nobody asked for.
