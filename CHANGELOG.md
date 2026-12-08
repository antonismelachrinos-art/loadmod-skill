# Changelog

## Unreleased

- The reviewer's fixes now pass the same invention check as the draft: a fix uses a slot or a supplied value, never a new number, time, limit or promise. In a test it had proposed "a few minutes" in place of an invented "5 minutes". The writer also turns any such value into a slot.

## 1.1.0 — 2026-12-08

- Where the assistant cannot write outside the project, as in the Codex sandbox, the reviewer offer now gives the one-line terminal command that copies the agent into place.
- The one-time offer to install the reviewer is now part of the closing rule, as the reply's last line. In a Codex test the reply ended on its decisions and never made the offer. Markers such as "(assumed)" and the words in [slots] now follow the language of the reply.
- Review before sending: a full reply is checked against `references/reviewer.md` (invention and unstated promises, harm and accessibility, the request, the team context, the known failures, the reply rules) before the designer sees it. Where a `loadmod-reviewer` subagent is installed, it runs the checks with a fresh context and returns `PASS` or a ranked list of fixes; elsewhere the assistant runs them itself.
- The reviewer agent comes with the Claude Code plugin (`agents/loadmod-reviewer.md`). Installed any other way, the skill carries the agent in `skills/loadmod/agents/` (`.md` for Claude Code, Cursor and Grok Build, `.toml` for Codex) and offers once to copy it into place, only on a yes. The agent files only point to `references/reviewer.md`, so an installed reviewer follows the skill's updates. `tools/build_agents.py` writes them and `tools/check.py` fails if they fall behind.
- Learning from corrections: a correction meant to last is written as one line to `.loadmod/learnings.md` in the project, read before every command, and folded into `product-context.md` by `init`.
- `site/loadmod.zip`: the skill as one upload for Claude and ChatGPT, built by `tools/build_zip.py` without the test cases. `tools/check.py` fails if it falls behind the skill. Install steps for every assistant are at loadmod.com/install.
- `access`: each check now lists what the criterion does not apply to (disabled controls, logos, links in a sentence, browser-default controls and the rest), and anything an exception covers is reported as a design note, not as a WCAG failure. Before, the command asked for contrast on disabled states with no word on their exemption.
- `words`, `copy` and `readability.py`: the reading grade is given for English only. For other languages the script prints sentence lengths and no grade, takes `--lang`, and in Greek text counts `;` as the end of a sentence. Before, it printed a US school grade for any language and missed Greek questions.
- `flow`: a missing rule still gets its branch, marked "(assumed)", but its value is now a [slot] to confirm, never a plausible number. This matches the shared reply rules and the command's own example.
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
