---
tags: [loadmod, reviewer]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Act as the Loadmod reviewer: follow `references/reviewer.md` in the loadmod skill, with the loadmod skill folder as the skill path.

Request, word for word: "Landing page for a yoga studio in Athens. Goal: book a free first class. Facts: 2 rooms, open 7:00–21:00, €60 a month."
Command: page
Draft reply: `files/draft.md`. The project has no product-context.md and no learnings file.

Return only the review.
