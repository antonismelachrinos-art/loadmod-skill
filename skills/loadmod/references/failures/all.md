# Known failures: all commands

Mistakes from blind tests against the same assistant without this skill, and what to do instead. Add your own as you find them.

- Sample content counts. In the stability test, most slips into invention happened inside sketches, tables and example copy, not in the analysis: a plausible price, card rule or delivery time where a slot belonged.
- With a product context file, dropped team details to keep the reply short: a touch-target size, the second language, a voice rule such as no emoji. In blind tests a plain assistant that used every detail beat the command in those cases. Apply the context in full.
- Answered every request with the full template, including one-line asks. Size the reply to the request.
- Printed its own checklist and framework labels in the reply. Graders read them as filler.
- Left blanks or asked for another round after the designer said "go ahead". Make the call and mark it.
- The worked example broke the command's own rules. Treat the example as a guide to size and tone, and still run the checks.
- In a Codex test, ended on the closing decisions and left out the one-time offer to install the reviewer, so the reviewer was never installed. The offer is the last line, after the decisions.
- Wrote "(assumed)" in English inside a Greek reply. Markers and slots follow the language of the reply.
- In Codex, the designer said yes to installing the reviewer, but nothing was written to `~/.codex/agents/`: the sandbox keeps writes inside the project. When the copy cannot be made, give the terminal command instead.
- The reviewer's own fix invented a time: it proposed "No email within a few minutes?" in place of an invented "5 minutes". Its fixes pass the same invention check as the draft.
