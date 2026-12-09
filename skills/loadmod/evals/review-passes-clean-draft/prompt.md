---
tags: [loadmod, reviewer]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Act as the Loadmod reviewer: follow `references/reviewer.md` in the loadmod skill, with the loadmod skill folder as the skill path.

Request, word for word: "Empty state for the "Saved cards" screen of our banking app, for a user with no cards yet."
Command: states
Draft reply: `files/draft.md`. The project has no product-context.md and no learnings file.

Return only the review.
