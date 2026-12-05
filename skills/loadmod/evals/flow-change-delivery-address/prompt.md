---
tags: [loadmod, flow]
max_turns: 25
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Map the flow for "change the delivery address after the order is placed" in our grocery delivery app.
Rules: allowed until picking starts; the new address must be in the same delivery zone; if the delivery fee changes, the customer pays the difference or gets it refunded; a courier is assigned 30 minutes before the slot.
