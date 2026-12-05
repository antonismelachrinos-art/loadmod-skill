# Changelog

## 1.0.0 — 2026-12

First public release.

- One skill, `loadmod`, with fifteen commands in two layers: UX, the machine's thinking (`frame`, `flow`, `map`, `states`, `screen`, `words`), and UI, the membrane (`layout`, `component`, `look`, `motion`, `access`), plus `copy`, `page`, `critique` and `init`.
- `PRINCIPLES.md`: what UX and UI are, and the seven principles every command follows.
- Teach mode (`--teach`): the reasoning behind each decision, for designers who are learning.
- Shared reply rules: answer first, mark guesses, never invent, never build what harms the people who will use the product, close with at most three decisions.
- Scripts: WCAG contrast, reading level, title and store-field lengths, motion lint, page screenshot.
- Eighteen test cases in `skills/loadmod/evals/`, runnable with `claude plugin eval`.
- Built from fourteen separately tested kits; five rounds of blind tests, including activation and routing tests of the single skill, are written up in `RESEARCH.md`.
