# Example: visual direction

> Fictional. Harbour Lane Dental and everything about it is invented. The contrast ratios are real and were calculated with `scripts/contrast.py`.
>
> **What the designer supplied:** A patient app for a small dental clinic, iOS and Android, English and Greek. There is a logo in dark teal and nothing else: no design system, no fonts. Patients are all ages and often nervous about the dentist. The clinic wants to feel "calm and professional, not clinical and cold". The designer likes how a well-known meditation app feels and dislikes "hospital white with blue".

---

# Visual direction: Harbour Lane Dental patient app

**Recommendation:** Direction A, Quiet clinic. It keeps the logo's teal, reads as calm without looking like a spa, and has the strongest contrast for older patients reading outside.
**The look has to carry:** calm for nervous patients, clear enough for all ages, trustworthy as a medical service.

From the meditation app I took the qualities, not the brand: a warm off-white ground, generous space and one quiet accent. No illustrations, typefaces or layouts of theirs.

## Direction A: Quiet clinic

A warm, paper-like ground with the logo's teal as the single accent. Space, not lines, separates groups.

| Role | Value | Contrast |
|---|---|---|
| Background | #F7F5F0 | — |
| Text | #1F2A2E | 13.48:1 on background |
| Muted text | #5B6669 | 5.43:1 on background |
| Accent (button) | #1F6F78 with #FFFFFF label | 5.82:1 |
| Accent as text or link | #1F6F78 | 5.34:1 on background |
| Success · Warning · Error | (proposed) a green, an amber and a red that differ from the teal in lightness; to be checked the same way | — |

- Type: Source Serif 4 for headlines, Inter for everything else. Both are free on Google Fonts and cover Greek. Sizes 28 / 20 / 17 / 15 / 13.
- Spacing and shape: base 8; radii 12 for cards and 999 for buttons; groups separated by space.
- Imagery, icons, motion: no stock photos of smiling patients; icons 1.5 px stroke at 24 px; fades under 200 ms, nothing moves on its own.

Sample:
> **Your next visit**
> Check-up with Dr. Papadimitriou-Konstantinou, Tuesday 10 March at 10:30.
> Move appointment

## Direction B: Clear utility

All white with a strong blue, one typeface, dense lists. It is quickest to scan and closest to the system apps patients already know.

| Role | Value | Contrast |
|---|---|---|
| Background | #FFFFFF | — |
| Text | #111827 | 17.73:1 |
| Muted text | #4B5563 | 7.55:1 |
| Accent (button and link) | #0B57D0 with #FFFFFF label | 6.38:1 |

- Type: Inter only, sizes 24 / 17 / 15 / 13. Spacing base 4; radii 8; lines separate list rows.

## Direction C: Warm neighbourhood

A cream ground with a terracotta accent and a rounded sans. It is the friendliest of the three.

| Role | Value | Contrast |
|---|---|---|
| Background | #FFF8F1 | — |
| Text | #2B2118 | 14.96:1 |
| Muted text | #6B5B4E | 6.17:1 |
| Accent (button) | #B4461F with #FFFFFF label | 5.47:1 |
| Accent as text | #B4461F | 5.19:1 |

- Type: Nunito Sans, which covers Greek. Spacing base 8; radii 16.

## Why not the others
- B is the "hospital white with blue" the designer wanted to avoid, though it is the most efficient.
- C drops the logo's teal, so the app and the clinic's sign would not match, and terracotta sits close to the error red.

## Decisions for you
- **Serif headlines.** They carry most of A's warmth. If the team finds them too editorial, A still works with Inter throughout.
- **Status colours.** Approve the proposed green, amber and red, or supply the clinic's own, before the components are specified.
