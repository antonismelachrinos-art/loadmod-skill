# Don Norman's design principles

Source: Don Norman, *The Design of Everyday Things*, revised and expanded edition (2013). This is a working summary in this skill's own words. Read the book for the full argument.

## The seven principles

| Principle | What it means | Question to ask | Typical failure in a digital product |
|---|---|---|---|
| Discoverability | The user can work out what actions are possible and what state the system is in | Can I tell what I can do here, and where things stand? | Actions hidden behind gestures, hover or unlabelled icons |
| Feedback | Every action produces prompt, clear information about its result and the new state | Did that work? What is happening now? | A press with no visible response; a save that fails silently |
| Conceptual model | The design gives the user an accurate picture of how the system works, so they can predict what an action will do | Do I understand what this is and what will happen if I act? | Two words for one thing; a "delete" that sometimes archives |
| Affordances | What the design actually lets this person do, given their abilities and their device | Can I, with this hand, screen and situation, do this? | Targets too small to hit; drag-only controls |
| Signifiers | The perceivable cues that show where to act and what the action is | Where do I press, and what does it do? | Flat text that is secretly a link; three buttons that look the same |
| Mappings | Controls relate to their effects in a way the user can predict: by position, order or convention | Is the control where its effect is? Does the order match the task? | A filter far from the list it filters; steps in database order |
| Constraints | Limiting what can be done guides the user to the right action and prevents errors | What stops me doing the wrong thing? | A date picker that accepts dates the system will reject |

An affordance is what is possible. A signifier is what tells the user it is possible. Most interface problems under these two headings are signifier problems.

Norman describes four kinds of constraint: physical, logical, semantic and cultural. In software the common ones are logical (only valid options are offered) and cultural (conventions the user already knows).

## The two gulfs

- **Gulf of execution.** The gap between what the user wants to do and what the product shows them how to do. It also covers knowing what an action will cost before taking it. Signifiers, constraints, mappings and a good conceptual model bridge it.
- **Gulf of evaluation.** The gap between what the system did and what the user can perceive and understand of it. Feedback and a good conceptual model bridge it.

When something goes wrong for a user, ask which gulf they fell into. The fixes differ.

## The seven stages of action

A user acting on a goal passes through seven stages. Each one is a question the design has to answer:

1. Goal — What do I want to achieve?
2. Plan — What are my options?
3. Specify — What can I do right now?
4. Perform — How do I do it?
5. Perceive — What happened?
6. Interpret — What does it mean?
7. Compare — Is this what I wanted?

Stages 2 to 4 are execution. Stages 5 to 7 are evaluation.

## Errors

Norman treats "human error" as a sign of a design problem. Two kinds need different answers:

- **Slip.** The intention was right and the action went wrong: a mis-tap, the wrong field, a habit firing in the wrong place. Answer with constraints, spacing, a review of what is about to happen, and undo.
- **Mistake.** The intention itself was wrong, usually because the user's picture of the system was wrong. Answer with a clearer conceptual model and by showing the consequence before the action.

Design for error:

- Do not blame the user, in words or in tone.
- Make actions reversible. Ask for confirmation only when an action cannot be undone.
- Prefer preventing an error to explaining it.
- Use forcing functions where the cost of error is high: an interlock makes steps happen in the right order, a lock-in stops the user leaving before work is safe, a lockout stops them entering a state that will fail.

## Knowledge in the world

People act on a mix of what they remember and what the situation shows them. Put the information a task needs on the screen, at the point of use, so nothing has to be carried in memory from an earlier step.

## How the commands use the principles

Each file in `commands/` has a section, "Norman's principles as working tools", that says which principles matter most for that command's output. The principles are used to find problems and make decisions. They are not printed in replies unless the designer asks for them.
