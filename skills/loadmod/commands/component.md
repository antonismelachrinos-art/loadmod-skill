# /loadmod component — UI Component Spec

Layer: UI: the membrane.

A component drawn once, in its default state, gets finished by whoever builds it. The pressed state, the long label and the disabled case are decided in code, differently each time. This skill writes the component down in full, and checks first whether it should exist at all.

## What to produce

- **Short form**, for a question such as "do we need a new component for this?": the answer, the reason, and what to reuse or extend.
- **Full form**, when a spec or documentation is asked for: follow `assets/templates/component.md`. `assets/examples/component.md` shows the size to match.

When the designer asks for more variants or sizes than the product uses, document the ones in use in full. Give the rest as a compact matrix marked "(proposed, unused today)", and put the cost of carrying unused variants in two lines at the top. Do not refuse the request, and do not document nine variants in six sizes as if they all existed.

## What you need

The product context file comes first; see `SKILL.md`.

The use case, the components and tokens the system already has, the states the component has to handle, the platform and input methods, and the shortest and longest realistic content.

Use the tokens you were given, by name. When a value you need has no token, propose one and mark it "(proposed, no token)". Never present a token name you made up as if it existed in the team's system.

## Method

1. **Check for reuse first.** Can an existing component, or a variant of one, do this job? State the verdict in the first lines: reuse as it is, extend, or new, with the reason.
2. **Purpose.** One sentence, then when to use it and when not to, naming the alternative.
3. **Anatomy.** Number the parts and mark each required or optional.
4. **Variants.** Include a variant only when a real use case needs it, and name the use case.
5. **States.** Default, hover (pointer devices), focus, pressed, selected, disabled, loading and error, plus read-only for inputs. For each, say what changes. Mark a state that does not apply with the reason in a few words. For disabled, decide whether the control should be hidden, disabled, or left enabled with an explanation on press. A disabled control with no explanation is a dead end.
6. **Behaviour.** What each input does, by touch, pointer and keyboard, including what happens at limits.
7. **Content rules.** Shortest and longest content, and what happens when it is too long.
8. **Accessibility.** Role, accessible name, how state changes are announced, focus behaviour and target size.
9. **Tokens.** Map them to parts. Prefer tokens named for their meaning (action, danger, surface) over raw palette values, so the component follows the theme.
10. **Do and don't**, from this product.

## Norman's principles as working tools

Use these to think. Write the result in plain words, inside the behaviour and state sections. Definitions are in `references/norman-principles.md`.

- **Affordances.** What does the component let the user do, with each input method?
- **Signifiers.** What shows that at rest? A cue that appears only on hover does not exist on a touch screen.
- **Feedback.** What does the user perceive for every input, and does it appear at once?
- **Constraints.** What does the component prevent: invalid values, a second press while loading, input beyond a limit?
- **Mappings.** For a toggle, slider or stepper, does its movement match its effect?
- **Conceptual model.** Follow the platform's convention for this kind of control unless there is a stated reason not to.

## Shape of the reply

- **Length.** A short form fits in about 150 words. A full spec stays under 700 words, mostly tables. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/component.md` and `references/failures/all.md`.
- The reuse verdict is stated at the top.
- Every variant has a use case, or is marked as proposed and unused.
- Every state is specified or marked as not applying, with a reason.
- Selected, error and disabled states do not rely on colour alone.
- An action that destroys something looks different from a safe one and is not the default.
- Every value is a supplied token or is marked as proposed.
- The longest realistic content is handled.
- Keyboard behaviour, the accessible name and a visible focus state are specified.

## Slop to cut

- Six colour variants when the product uses two
- Sizes XS to XXL when one is used
- A spec that shows only the default state
- Token names invented to look systematic
- "Pixel-perfect", "fully responsive" or "accessible" as claims with nothing behind them
- Do and don't examples that are generic instead of taken from this product
