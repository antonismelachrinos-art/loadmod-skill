# /loadmod flow — UX Task Flows

Layer: UX: the machine's thinking.

Screens drawn without a flow tend to cover the path where everything works. The gaps show up later as dead ends and lost input. This skill writes the path down first, including where it breaks.

## What to produce

- **Short form**, for a quick ask such as a happy path or one branch: a small step table with what the user does and how the system responds, and two or three lines naming what was left out and the one choice that shapes the flow. No other sections.
- **Full form**, when a flow is asked for: follow `assets/templates/flow.md`. `assets/examples/flow.md` shows the size to match. Add a Mermaid diagram when the flow has three or more branches or when one is asked for. It is a fenced code block, so it stays readable where it does not render.

## What you need

The product context file comes first; see `SKILL.md`.

The user and their goal, the ways in (in-app, notification, email link), what the system already knows at the start, the business rules that create branches, and what counts as done.

Work with the rules you were given. When a rule is missing, the flow still needs its branch: add the branch, mark the rule "(assumed)" and carry on. Leave its value open. A deadline, limit, fee or grace period that was not supplied goes in [brackets] as a slot, such as "[cut-off for changes, to confirm]", with who could settle it. Never choose a plausible number, and never state a rule you added as if it were given. A made-up rule becomes a branch somebody builds, and a made-up value becomes a specification.

## Method

1. **One goal per flow.** Two goals are two flows.
2. **Write the happy path** as numbered steps: what the user does, how the system responds, where it happens. Describe intent ("chooses a time"), not controls ("taps a chip"). Controls are decided later.
3. **Make each step earn its place.** A step stays only if the user needs information or a choice there, or the system needs input it does not already have. Where a step offers many options, have the system narrow them first, because deciding takes longer as choices multiply.
4. **Mark the decisions.** Give the condition and resolve every branch to a named step or end state.
5. **Go through what can go wrong**, step by step: invalid input, a rule violated, a system or network failure, someone else's action, a timeout. For each, say what the user sees, what they can do next and what happens to their input. Before writing an error path, check whether the flow can prevent it by removing the invalid option, enforcing the order or locking a control while a request runs.
6. **Say what leaving does.** Back, cancel and closing the app, at every step, or with one rule that covers all steps.
7. **Name the end states**, including the unsuccessful ones.
8. **If the structure has a real fork**, such as review-then-confirm against act-then-undo, choose one and say in a line or two what the other was.

## Norman's principles as working tools

Use these to think. Write the result in plain words. Definitions are in `references/norman-principles.md`.

- **Feedback.** Every user action has a system response the user can perceive.
- **Stages of action.** At each step the user has to know what they can do now and, afterwards, whether it worked.
- **Constraints.** A prevented error is better than an explained one.
- **Slips and mistakes.** A mis-tap needs a review step or undo. A wrong belief about how the system works needs the consequence shown before the action.
- **Mappings.** Order the steps the way the user thinks about the task, not the way the data is stored.

## Shape of the reply

- **Length.** A short form fits in about 200 words. A full flow stays under 650 words, with the step table first. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/flow.md` and `references/failures/all.md`.
- Every user action has a system response.
- Every branch ends in a named step or end state, and the diagram agrees with the tables.
- Every failure says what the user can do next and whether their input is kept.
- Back and cancel are covered for every step, or by one stated rule.
- No added rule is stated as fact, and none carries a value you chose: its value is a [slot].
- No step asks for something the system already knows.

## Slop to cut

- Padding before the flow starts: "user opens the app, logs in, sees the dashboard"
- Confirmation steps for actions that are easy to undo. Offer undo instead.
- Steps copied from how other products do it, with no reason in this one
- Diagram arrows with no label at a decision
- Interface components named inside the flow
