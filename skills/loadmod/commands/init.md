# /loadmod init — Describe the product once

Layer: across both. Run once per product, then update it when something changes.

Every other command reads `product-context.md` first. In blind tests, the same commands passed 56 of 59 checks with this file and 31 of 59 without it. This command writes it.

## What to produce

A `product-context.md` in the project root, following `references/product-context-template.md`, filled from what is already known, with every gap marked. Then, in the reply, the three to five gaps that would change the most if they were answered.

## Method

1. **Read what exists first.** Look in the project for `product-context.md`, `.loadmod/learnings.md`, `PRODUCT.md`, `DESIGN.md`, a README, design tokens (CSS variables, a tokens JSON, a Tailwind config), component names, copy files and locale folders. Ask only for what none of these answer.
2. **Ask little, and only once.** If the person is present, ask at most five questions in one message, the ones whose answers change the most: who uses it and for what, the business goal, the languages, the decisions already made, and what "good" and "rejected" look like for this team. If they cannot answer now, write the file anyway.
3. **Write what was stated, mark what was not.** Supplied facts go in as written. Inferences from the code go in with "(from the code)". Unknowns go in as `[open: who can answer]`. Do not fill a gap with a plausible guess.
4. **Keep it short.** One to two pages. It is read before every command, so every line has to earn its place.
5. **Record the team's preferences for replies** if they state any: language, length, format, bilingual strings side by side, words to avoid.
6. **Fold in the learnings.** Move each line of `.loadmod/learnings.md` that still holds into the right section of the file, then say which lines the designer can now delete from the learnings file. Do not delete them yourself.

## Before sending

- Nothing in the file was invented; every unknown is a marked gap.
- The file follows the template's sections, so other commands find what they need.
- The reply lists the few gaps worth closing first, not the whole template.
