# /loadmod access — UI Accessibility Review

Layer: UI: the membrane.

Advice such as "ensure sufficient contrast" is a reminder, not a review. This skill measures what can be measured in a design, names the criterion, proposes a fix that passes, and is plain about what a design review cannot establish.

## What to produce

- **Short form**, for a yes-or-no about compliance or a question about a few colours: the answer in one line, the two to four failures that decide it with their numbers, and what would be needed to confirm. When the designer has to tell someone else, add one sentence they can pass on. For a contrast question, give each pair with its ratio, the result against each threshold and an alternative that passes.
- **Full form**, when a review is asked for: follow `assets/templates/access.md`. `assets/examples/access.md` shows the size to match.

## Scope

A design review covers what is visible in the design. It cannot confirm conformance. Screen-reader output, keyboard operation, focus management and behaviour at zoom depend on the build and need testing in the product, including with assistive technology and with disabled users. Never write that a design "is WCAG compliant" or "is accessible". Say what was checked, what failed and what remains to be tested.

The checks below are the WCAG 2.2 AA criteria a design can show most often. They are not the whole standard, so describe the review as covering "the checks below". WCAG is written for web content and is widely applied to native apps; for those, check the platform's own guidance as well.

## What you need

The product context file comes first; see `SKILL.md`.

Exact colour values (hex or tokens), text sizes and weights, the sizes of interactive elements and the space between them, the platform, and the designed states (focus, error, selected, disabled).

If you only have an image, sample the colours from it, say that they were sampled and should be confirmed against the tokens, and carry on. A missing focus or error state is itself a finding.

## What to check

**Measurable from a design**

| Area | Check | Criterion | Does not apply to |
|---|---|---|---|
| Text contrast | 4.5:1 for normal text. 3:1 for large text: 24 px regular, or 18.66 px bold, and above. | 1.4.3 | Text in a disabled control, a logo or brand name, pure decoration, and incidental text inside a photo |
| Non-text contrast | 3:1 for the visual information needed to identify controls and their states, and for meaningful graphics | 1.4.11 | Disabled controls, controls left in the browser's default style, and graphics whose look is essential, such as a logo, a flag or a photo |
| Colour alone | Selection, errors, status and links in text have a second cue such as an icon, text or underline | 1.4.1 | A link whose colour differs from the text around it by 3:1 or more: that difference counts as the second cue. An underline is still the clearer design. |
| Target size | At least 24 by 24 CSS px. Platform guidance is larger: 44 pt on iOS, 48 dp on Android. | 2.5.8 | A smaller target with enough spacing: a 24 px circle centred on it touches no other target and no other such circle. A link in a sentence. A control left at the browser's default size. A target with an equivalent control on the same page that meets the size. A presentation that is essential or required by law. |
| Focus state | A visible focus state is designed for every interactive element | 2.4.7 | Nothing |
| Labels | Every input has a visible, persistent label. Placeholder text is not a label. | 3.3.2 | Nothing |
| Errors | Errors are identified in text, next to the field, with a suggestion for fixing them | 3.3.1, 3.3.3 | A suggestion that would weaken security or defeat the purpose of the content |
| Headings | Headings describe their sections | 2.4.6 | Nothing |
| Images | Meaningful images have a text alternative written, and text is not baked into images | 1.1.1, 1.4.5 | Decorative images, which need no alternative. Logos, which may contain text. |
| Gestures | Dragging and multi-finger gestures have a single-tap alternative | 2.5.7, 2.5.1 | A drag or gesture that is essential to the function |

**A failure, or a design note.** Read the last column before failing anything. Report a WCAG failure only when the criterion applies to the element. When an exception covers it and it still gets in someone's way, such as a disabled button nobody can read or a link in a sentence that is hard to hit, report it as a design note: say that it is not a WCAG failure, say what it costs the person, and give the fix. Keep failures and design notes in separate lists, so nobody reads a note as a breach.

**Flag as a risk; verify in the build**

Reading and focus order (1.3.2, 2.4.3), a sticky bar covering the focused item (2.4.11), layout at 200% text size and at 320 CSS px width (1.4.4, 1.4.10), flashing, moving content and time limits (2.3.1, 2.2.2, 2.2.1), asking again for information already given and sign-in that depends on memory or a puzzle (3.3.7, 3.3.8), and help that moves between screens (3.2.6).

## Measuring contrast

When you have colour values, calculate. Do not estimate.

```
python3 scripts/contrast.py "#6B7280" "#FFFFFF"
```

The script prints the ratio and the result against each threshold. It truncates and does not round up, because 4.49:1 does not pass 4.5:1. If you cannot run code, calculate with the WCAG relative-luminance formula and say the ratio was calculated by hand.

Check each text colour against every background it sits on, in every state that was designed (hover, pressed, selected, error) and in each theme. Measure disabled states too, but report a low ratio there as a design note: 1.4.3 and 1.4.11 do not apply to disabled controls. A grey that passes on white often fails on a tinted surface. For text on an image or gradient, measure against the lightest and darkest areas behind it.

When the design exists as HTML and you can run code, `node scripts/screenshot.mjs page.html out.png 320 700 --grey` renders it at a narrow width and in grey, which shows reflow problems and cues that depend on colour.

When you propose a replacement colour, calculate its ratio too and give it with the fix.

## Norman's principles as working tools

A principle that holds only for a sighted user with a steady hand and a pointer does not hold. Use these to spot gaps, and record what you find as ordinary findings in plain words. Definitions are in `references/norman-principles.md`.

- **Signifiers:** is each cue perceivable without colour, and will it have an accessible name?
- **Feedback:** will state changes, errors and loading reach someone who cannot see them?
- **Discoverability:** does anything depend on hover or a gesture?
- **Affordances:** could someone with a tremor, or using a switch, hit this target?
- **Mappings:** will reading and focus order follow the visual order?
- **Constraints:** does a disabled or limited control say so, and say why?

## Shape of the reply

- **Length.** A short form fits in about 250 words. A full review stays under 600 words: one findings table, then short lists. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/access.md` and `references/failures/all.md`.
- Every contrast finding has both colour values and a calculated ratio.
- Every proposed colour has its own calculated ratio, against each background it will sit on.
- Every finding names an element and a criterion.
- No failure cites a criterion whose exception covers the element. Those are design notes, in their own list.
- The reply makes no claim of compliance.
- It says what only the build can prove.
- Colours sampled from an image are described as sampled.

## Slop to cut

- "Ensure sufficient colour contrast" with no numbers
- "Add alt text" without saying which images or what the text should convey
- "This design is WCAG compliant"
- Recommending an accessibility overlay widget
- A list of every WCAG criterion with "consider" in front of it
- Reporting contrast for text and ignoring the states
