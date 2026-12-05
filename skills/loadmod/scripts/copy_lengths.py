#!/usr/bin/env python3
"""Check copy against the length where it will appear.

Usage:
    python3 copy_lengths.py title "Free UX/UI skills for AI assistants — Loadmod"
    python3 copy_lengths.py meta "Twelve SKILL.md folders that ..."
    python3 copy_lengths.py --list

Roles and limits (characters):
    title        60   page title tag; Google cuts by pixel width (about 600 px), so this is a guide
    meta        160   meta description; not a hard limit, often rewritten by Google
    og-title     60   social share title
    og-desc     200   social share description
    ios-name     30   App Store app name (hard limit)
    ios-sub      30   App Store subtitle (hard limit)
    play-title   30   Google Play title (hard limit)
    play-short   80   Google Play short description (hard limit)
    subject      50   email subject line; phones show less
    preheader    90   email preview text
    push         90   push notification body; varies by device
    button       24   button label; replace with the team's own limit
Pass --limit N to override.
"""
import sys

LIMITS = {
    'title': (60, 'guide'), 'meta': (160, 'guide'), 'og-title': (60, 'guide'), 'og-desc': (200, 'guide'),
    'ios-name': (30, 'hard'), 'ios-sub': (30, 'hard'), 'play-title': (30, 'hard'), 'play-short': (80, 'hard'),
    'subject': (50, 'guide'), 'preheader': (90, 'guide'), 'push': (90, 'guide'), 'button': (24, 'guide'),
}


def main() -> int:
    args = sys.argv[1:]
    if args in (['-h'], ['--help']):
        print(__doc__)
        return 0
    if args == ['--list']:
        for role, (n, kind) in LIMITS.items():
            print(f'{role:11} {n:4}  {kind}')
        return 0
    limit = None
    if '--limit' in args:
        i = args.index('--limit')
        limit = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    if len(args) != 2:
        print(__doc__)
        return 2
    if args[0] not in LIMITS and limit is None:
        print(f"Unknown role {args[0]!r}. Run with --list to see the roles, or pass --limit N for your own.")
        return 2
    role, text = args
    n, kind = LIMITS.get(role, (limit, 'custom'))
    if limit is not None:
        n = limit
    length = len(text)
    verdict = 'within' if length <= n else ('OVER (hard limit)' if kind == 'hard' else 'over the guide')
    print(f'{role}: {length} / {n} characters, {verdict}')
    return 0 if length <= n or kind != 'hard' else 1


if __name__ == '__main__':
    sys.exit(main())
