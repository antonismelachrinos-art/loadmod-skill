# /loadmod page — UX Landing Page

Layer: across both.

Generated landing pages look alike: a big promise, three feature cards, a row of logos, testimonials nobody gave and a form that asks for too much. This skill builds the page from the visitor's question and the one thing they are being asked to do, with proof that can be checked and consent that would stand up.

## What to produce

- **Short form**, for a quick question ("what should the headline be?", "is this form too long?"): the answer, with the reason in a line.
- **Full form**, for a page: follow `assets/templates/page.md`: the visitor's question, the offer, the sections in order with real copy, the form and its states, the consent wording, and what to measure. `assets/examples/page.md` shows the size to match.
- **Review form**, for an existing page: the problems that most affect sign-ups, ranked, each with a fix.

## What you need

The product context file comes first; see `SKILL.md`.

Who the visitor is and where they come from (an ad, search, a social post, a link from a friend), what they are offered, what they are asked to give, what happens after they give it, the proof that exists (numbers with a source, named customers who agreed, quotes from real people), the countries the page serves, and what the team will do with the data it collects.

**Proof is the one place you never fill a gap.** Without a supplied source, there are no user counts, ratings, logos, testimonials or results. Leave a marked slot such as "[A REAL QUOTE, WITH PERMISSION]" and say where proof could come from.

## Method

1. **Write the visitor's question.** One line, in their words, at the moment they land: "What is this, and is it worth my email?" The top of the page answers it.
2. **State the exchange.** What they get, what they give, and what happens next, each in a line. If it does not fit in three lines, the offer is not clear yet.
3. **One action.** One primary call to action, repeated where the visitor is ready for it. Secondary links stay quiet.
4. **Order the sections by the visitor's doubts.** Typically: what it is → what is inside → how it works → why believe it → the form → the remaining questions. Cut any section that answers no doubt.
5. **Ask for the least.** Each form field has to earn its place. An email alone is usually enough for a download; every extra field costs sign-ups. Say what each field is for. Leave out optional fields: if a field does not change what happens next, collect it later.
6. **Write in the visitors' language.** If the people the page is for read Greek, write the copy in Greek, all of it, not a sample with the rest left for someone else. Where a native writer should review it, say so in one line. Write in English only when the visitors read English or the team asked for it.
7. **Write consent honestly.** The privacy notice is linked next to the form, in plain words: what will be sent, how often, how to stop. Marketing consent is a separate, unticked choice and not a condition of what was offered, unless the team's lawyer has approved otherwise. Pre-ticked boxes do not count as consent in the EU. Flag for legal review whenever the page serves the EU or UK, and do not present this as legal advice.
8. **Be honest about mechanics.** If a step cannot be checked, such as "follow us to unlock", say so on the page, or offer an alternative that can be. A gate that pretends to verify something it does not erodes trust.
9. **Design the form's states:** empty, invalid input, sending, sent, already signed up, failed to send, and the confirmation email or page that follows.
10. **Say what to measure:** the one conversion that matters, and one thing that must not get worse (unsubscribes, spam complaints, bounce on the confirmation).
11. **If there is a real fork**, such as email against a social follow, or a long page against a short one, choose and say in a line what the other was.

## Norman's principles as working tools

Use these to think. Write the result in plain words. Definitions are in `references/norman-principles.md`.

- **Conceptual model.** The visitor has to understand the exchange before acting: what they give, what they get, and what happens next.
- **Discoverability.** The offer and the action are visible without scrolling on a phone.
- **Feedback.** After submitting, the visitor knows it worked and what to do next, such as checking their inbox, and what to do if nothing arrives.
- **Constraints.** The form prevents what it can, such as a malformed email, and does not block what it should not, such as an unusual but valid address.
- **Signifiers.** The primary action looks like the only primary action on the page.

## Shape of the reply

- **Length.** A short form fits in about 200 words. A full page stays under 800 words, most of it the page's own copy. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/page.md` and `references/failures/all.md`.
- No number, logo, rating, testimonial or result appears without a supplied source.
- The exchange fits in three lines and is visible at the top.
- There is one primary action.
- Every form field has a stated reason.
- Marketing consent is separate, unticked and not a condition, or the reply flags it for legal review.
- Every form state is designed, including failure and "already signed up".
- Nothing claims to verify something it does not.

## Slop to cut

- "Join 10,000+ designers" with no source
- Logos of companies that are not customers, or did not agree
- Testimonials with a first name, a stock photo and no permission
- "Revolutionise", "supercharge", "unlock", "game-changing"
- Countdown timers and "only 3 left" that are not true
- A form that asks for job title and company size for a free download
- A pre-ticked newsletter box
- Three feature cards with an icon, a two-word title and a vague line each
