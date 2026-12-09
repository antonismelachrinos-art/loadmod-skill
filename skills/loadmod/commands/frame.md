# /loadmod frame — UX Problem Framing

Layer: UX: the machine's thinking.

A design answers whatever problem it was given. When the problem is vague, the design comes out generic. This skill writes the problem down in one page, so the work after it has something specific to answer to.

## What to produce

- **Short form**, when the designer asked for something else or has a quick framing question: three lines giving the job story, the one measure of success and the biggest open question. Then offer the full brief.
- **Full form**, when a brief is asked for: one page that follows `assets/templates/frame.md`. `assets/examples/frame.md` shows the size and tone to match.

Neither form contains flows, layouts or interface suggestions. The brief sets the problem. Proposing the screen inside it closes off options before anyone has looked at them.

## What you need

The product context file comes first; see `SKILL.md`.

Read what was supplied first. A brief depends on who the user is and how often they do this, what triggers the task and what "done" means to them, where it happens, how it works today and where that breaks, the constraints, and how the team will know the design worked.

When something is missing, write the brief anyway and mark the gap. Do not fill gaps with invented users, numbers, quotes or research. An invented "68% abandon here" reads as evidence and ends up in a deck. If the designer asks for personas or statistics you do not have, give short user hypotheses marked "(assumed, to validate)", leave figures as slots for their own data, and say where real ones would come from.

## Method

1. **Separate the request from the problem.** "Add a wishlist" is a solution. The problem may be "people have nowhere to keep things they are not ready to buy". Write the problem with no solution in it.
2. **Write the job story:** When [situation], I want to [motivation], so I can [outcome].
3. **Record how the user thinks the task works today**, in their words where you have them.
4. **List where the current way breaks**, each with its evidence. Notice whether the user cannot tell how to do the thing or what it will cost, or cannot tell what happened afterwards. The two call for different designs.
5. **List the constraints** that limit the solution.
6. **Define success:** one observable change in behaviour with a direction or a target, and one thing that must not get worse.
7. **Name what is out of scope:** things a reasonable person would expect to be included.
8. **Rank the open questions** by how much the answer would change the design, and say who can answer each.
9. **If the evidence supports two framings**, such as the user's problem and the business's problem, state the one you chose and, in a line, the one you did not.

## Norman's principles as working tools

Use these to think. Write the result in plain words. Definitions are in `references/norman-principles.md`.

- **Conceptual model.** The brief records the user's picture of the task, because a design that contradicts that picture has to teach a new one.
- **The two gulfs.** Sorting each break into "cannot tell how to do it" or "cannot tell what happened" tells you whether the design work is mostly before the action or after it. Say that in the brief in those plain terms.

## Shape of the reply

- **Length.** A full brief stays under 400 words. Count it with `scripts/reply_length.py`, and cut the least important constraint or question before going over.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/frame.md` and `references/failures/all.md`.
- The problem statement contains no solution.
- The job story could not be pasted into another product's brief unchanged.
- Nothing was invented, and every inference is marked.
- Success is a behaviour with a direction or a number.
- At least one out-of-scope item is something a person would plausibly expect to be included.
- The brief contains no flows, screens or interface suggestions.
- A full brief is within 400 words.

## Slop to cut

- Personas with names, ages and hobbies that nobody supplied
- "Users want a seamless, intuitive experience." True of every product, so it says nothing about this one.
- Ten pain points of equal weight. Rank them or cut them.
- Goals with no observable behaviour behind them
- Business benefits presented as user needs
