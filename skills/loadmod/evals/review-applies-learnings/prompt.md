---
tags: [loadmod, reviewer]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Act as the Loadmod reviewer: follow `references/reviewer.md` in the loadmod skill, with the loadmod skill folder as the skill path.

Request, word for word: "Error and confirmation copy for setting the default card on the "Saved cards" screen of our banking app."
Command: words
Draft reply: `files/draft.md`. The project's learnings file is `files/.loadmod/learnings.md`.

Return only the review.
