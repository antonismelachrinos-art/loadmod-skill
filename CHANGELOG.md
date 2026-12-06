# Changelog

## Unreleased

- `motion_lint.py` counted animation and transition delays as durations, and split easing functions such as `cubic-bezier()` at their commas. It now checks only the duration of each part. Found while adding motion to loadmod.com.

## 1.0.0 — 2026-12

First public release.

- One skill, `loadmod`, with fifteen commands in two layers: UX, the machine's thinking (`frame`, `flow`, `map`, `states`, `screen`, `words`), and UI, the membrane (`layout`, `component`, `look`, `motion`, `access`), plus `copy`, `page`, `critique` and `init`.
- `PRINCIPLES.md`: what UX and UI are, and the seven principles every command follows.
- Teach mode (`--teach`): the reasoning behind each decision, for designers who are learning.
- Shared reply rules: answer first, mark guesses, never invent, never build what harms the people who will use the product, close with at most three decisions.
- Scripts: WCAG contrast, reading level, title and store-field lengths, motion lint, page screenshot.
- Eighteen test cases in `skills/loadmod/evals/`, runnable with `claude plugin eval`.
- Claude Code plugin and marketplace manifests, so the skill installs with `/plugin install` as well as `npx skills add`.
- `tools/check.py` and a GitHub workflow that check the skill against the Agent Skills specification, every file path, the scripts, the test cases and the manifests on every change.
- Every script answers `--help` and explains bad input.
- A **Report a mistake** issue form, `CONTRIBUTING.md`, and a before/after of `critique` in `docs/`.
- Built from fourteen separately tested kits; five rounds of blind tests, including activation and routing tests of the single skill, are written up in `RESEARCH.md`.
