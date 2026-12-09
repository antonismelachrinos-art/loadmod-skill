# /loadmod map — UX Information Architecture

Layer: UX: the machine's thinking.

Navigation that mirrors the org chart or a stock template makes users learn the company before they can find their thing. This skill builds the structure from the objects users think in and the tasks they come to do.

## What to produce

- **Short form**, for a quick ask such as tidying labels or naming one section: propose the labels in a small table with the current label, the proposed one, the reason, and the condition under which the proposal would be wrong. Ask for the page list in one line if it would change the answer. Always propose something. A reply made only of questions leaves the designer with homework.
- **Full form**, when a structure is asked for: follow `assets/templates/map.md`, with the tree first. `assets/examples/map.md` shows the size to match.

## What you need

The product context file comes first; see `SKILL.md`.

The content and features that exist or are planned, the top tasks in order, the words users use for things, the platform, and any structural constraints such as roles or several audiences.

Work from the inventory you were given. Do not add sections because products of this kind usually have them. If you think something is missing, such as search, propose it as an addition with a reason and mark it "(proposed)".

## Method

1. **Find the objects** users think in, such as client, invoice or appointment, and the actions they take on each.
2. **Rank the top tasks** that were supplied. Do not pad the list to reach a number. If none were supplied, say which you assumed.
3. **Group by the user's picture of the product.** Put things together because users expect them together, not because one team owns them.
4. **Draft the tree.** Keep the top level short enough to scan: about five items on mobile, about seven on desktop. If you go beyond that, say why.
5. **Give every object one home.** Other places may link to it.
6. **Walk every top task through the tree** and record the path. If starting a top task takes more steps than starting a secondary task on the same object, restructure or say why not.
7. **Check each label.** Could a user predict what is behind it before clicking? Flag pairs that could be confused, such as "Billing" and "Invoices". Mark labels that are not based on users' own words as "(assumed)".
8. **Write up to five tree-test tasks**, phrased without the label words, so the team can check the structure with real users.
9. **If the content supports two structures**, such as by object and by task, choose one and give the other's top level in one line with the reason you passed on it.

## Norman's principles as working tools

Use these to think. Write the result in plain words. Definitions are in `references/norman-principles.md`.

- **Conceptual model.** If you cannot say in one sentence what the product contains, as a user would say it, the structure is hard to learn.
- **Discoverability.** The top level should tell a user what the product contains. Anything reachable only by knowing it exists is hidden.
- **Signifiers.** A label has to tell the user what is behind it before they commit to a click.
- **Mappings.** Group and order items the way the user's world is ordered: by the sequence of a task, by time, by how often things are needed.
- **Knowledge in the world.** Visible navigation beats a structure the user has to remember.

## Shape of the reply

- **Length.** A short form fits in about 250 words. A full structure stays under 600 words. List only the labels that are uncertain, not every label in the tree. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/map.md` and `references/failures/all.md`.
- The tree contains only supplied items, or additions clearly marked as proposals.
- Every top task has a path.
- Every object has exactly one home.
- No bucket label such as "More", "Resources" or "Other" without its contents listed.
- Confusable labels are flagged.
- The top-level count is within range or justified.

## Slop to cut

- The default tree: Home, About, Services, Blog, Contact
- Sections named after departments or internal project names
- A "Dashboard" with no stated job
- The same item reachable under two different labels
- Clever labels where a plain noun would do
- Deep trees built to look thorough
