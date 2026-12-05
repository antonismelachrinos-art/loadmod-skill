#!/usr/bin/env python3
"""Reading level of interface copy, by the Automated Readability Index (ARI).

Usage:
    python3 readability.py "We couldn't load the free times. Your appointment hasn't changed."
    python3 readability.py --target 6 "Your text here."

ARI = 4.71 * (letters / words) + 0.5 * (words / sentences) - 21.43
The result approximates a US school grade. Suggested targets:
    6 or lower   copy for the general public
    10           professional tools
    12           technical audiences
ARI is rough on very short strings. Use it on a message or a screen's worth of copy, not on a two-word label.
"""
import re
import sys


def ari(text: str) -> float:
    words = re.findall(r"[^\W_]+(?:['’][^\W_]+)?", text)
    sentences = [s for s in re.split(r"[.!?]+", text) if re.search(r"\w", s)]
    if not words or not sentences:
        raise ValueError("No words found.")
    letters = sum(len(re.sub(r"['’]", "", w)) for w in words)
    return 4.71 * (letters / len(words)) + 0.5 * (len(words) / len(sentences)) - 21.43


def main() -> int:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if args else 2
    target = None
    if len(args) >= 2 and args[0] == "--target":
        try:
            target = float(args[1])
        except ValueError:
            print(f"--target needs a number, such as 6, not {args[1]!r}.")
            return 2
        args = args[2:]
    if len(args) != 1:
        print(__doc__)
        return 2
    try:
        score = ari(args[0])
    except ValueError as err:
        print(err)
        return 2
    print(f"ARI: {score:.1f}")
    if target is not None:
        print(f"Target {target:g}: {'meets' if score <= target else 'above target'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
