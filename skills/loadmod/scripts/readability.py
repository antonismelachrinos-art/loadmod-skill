#!/usr/bin/env python3
"""Reading level of interface copy.

Usage:
    python3 readability.py "We couldn't load the free times. Your appointment hasn't changed."
    python3 readability.py --target 6 "Your text here."
    python3 readability.py --lang el "Δεν φορτώθηκαν οι ώρες. Το ραντεβού σας δεν άλλαξε."

English: prints the Automated Readability Index (ARI).
    ARI = 4.71 * (letters / words) + 0.5 * (words / sentences) - 21.43
    The result approximates a US school grade. Suggested targets:
        6 or lower   copy for the general public
        10           professional tools
        12           technical audiences

Other languages: prints sentence lengths and no grade. ARI was calibrated on English,
so its grade, and --target, mean nothing for other languages. Pass --lang with the
language code (el, fr, de ...). Text written mostly in a non-Latin alphabet is treated
as not English even without --lang. In Greek text, ";" ends a sentence, because it is
the Greek question mark.

ARI is rough on very short strings. Use it on a message or a screen's worth of copy, not on a two-word label.
"""
import re
import sys

# ".", "!", "?", the ellipsis, the Greek question mark (U+037E), and the full stops and
# question marks of Chinese, Japanese, Arabic and Hindi.
SENTENCE_END = ".!?…;。！？؟।"
WORD = r"[^\W_]+(?:['’][^\W_]+)?"


def _share(text: str, pattern: str) -> float:
    letters = re.findall(r"[^\W\d_]", text)
    if not letters:
        return 0.0
    return len([c for c in letters if re.match(pattern, c)]) / len(letters)


def is_greek(text: str) -> bool:
    return _share(text, r"[Ͱ-Ͽἀ-῿]") > 0.5


def has_no_word_spaces(text: str) -> bool:
    """Chinese, Japanese, Thai, Lao and Khmer do not put spaces between words."""
    return _share(text, r"[぀-ヿ㐀-䶿一-鿿฀-໿ក-៿]") > 0.3


def is_latin_script(text: str) -> bool:
    return _share(text, r"[A-Za-zÀ-ɏ]") > 0.5


def split(text: str, greek: bool):
    ends = SENTENCE_END + (";" if greek else "")
    sentences = [s for s in re.split("[" + re.escape(ends) + "]+", text) if re.search(r"\w", s)]
    words = re.findall(WORD, text)
    if not words or not sentences:
        raise ValueError("No words found.")
    return words, sentences


def ari(text: str) -> float:
    words, sentences = split(text, greek=False)
    letters = sum(len(re.sub(r"['’]", "", w)) for w in words)
    return 4.71 * (letters / len(words)) + 0.5 * (len(words) / len(sentences)) - 21.43


def sentence_lengths(text: str, greek: bool):
    words, sentences = split(text, greek)
    counts = [len(re.findall(WORD, s)) for s in sentences]
    return len(sentences), len(words) / len(sentences), max(counts)


def main() -> int:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if args else 2
    target = None
    lang = None
    rest = []
    i = 0
    while i < len(args):
        if args[i] == "--target" and i + 1 < len(args):
            try:
                target = float(args[i + 1])
            except ValueError:
                print(f"--target needs a number, such as 6, not {args[i + 1]!r}.")
                return 2
            i += 2
        elif args[i] == "--lang" and i + 1 < len(args):
            lang = args[i + 1].lower()
            i += 2
        else:
            rest.append(args[i])
            i += 1
    if len(rest) != 1:
        print(__doc__)
        return 2
    text = rest[0]
    if not re.search(r"\w", text):
        print("No words found.")
        return 2

    greek = lang == "el" or (lang is None and is_greek(text))
    english = lang.startswith("en") if lang else is_latin_script(text)

    if english:
        score = ari(text)
        print(f"ARI: {score:.1f}")
        if target is not None:
            print(f"Target {target:g}: {'meets' if score <= target else 'above target'}")
        return 0

    if has_no_word_spaces(text):
        print("No measure: this writing system does not separate words with spaces, so sentence length cannot be counted here.")
        print("Check plain language by reading: one idea per sentence, everyday words.")
        return 0

    count, average, longest = sentence_lengths(text, greek)
    print(f"Sentences: {count}. Average {average:.1f} words. Longest {longest} words.")
    print("No grade: ARI is calibrated on English and does not apply to this language.")
    if target is not None:
        print(f"Target {target:g}: not applied.")
    print("Check plain language by reading: one idea per sentence, everyday words, nothing that needs a second reading.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
