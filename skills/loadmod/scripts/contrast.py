#!/usr/bin/env python3
"""WCAG 2.x contrast ratio between two colours.

Usage:
    python contrast.py "#6B7280" "#FFFFFF"
    python contrast.py 6B7280 FFF

Prints the ratio and whether it meets the WCAG 2.2 AA thresholds:
    4.5:1  normal text (1.4.3)
    3:1    large text, 24px regular or 18.66px bold and above (1.4.3)
    3:1    UI components and graphical objects (1.4.11)
"""
import re
import sys


def parse_hex(value: str) -> tuple[int, int, int]:
    h = value.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"{value!r} is not a hex colour. Use #RGB or #RRGGBB, such as #1A56DB.")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def channel(c: int) -> float:
    s = c / 255
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


def luminance(rgb: tuple[int, int, int]) -> float:
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(a: str, b: str) -> float:
    la, lb = luminance(parse_hex(a)), luminance(parse_hex(b))
    lighter, darker = max(la, lb), min(la, lb)
    return (lighter + 0.05) / (darker + 0.05)


def main() -> int:
    if len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    try:
        ratio = contrast_ratio(sys.argv[1], sys.argv[2])
    except ValueError as err:
        print(err)
        return 2
    # Truncate, do not round up: 4.499 must not be reported as 4.5.
    shown = int(ratio * 100) / 100
    print(f"Contrast ratio: {shown:.2f}:1")
    print(f"  Normal text (4.5:1):        {'pass' if ratio >= 4.5 else 'fail'}")
    print(f"  Large text (3:1):           {'pass' if ratio >= 3 else 'fail'}")
    print(f"  UI components (3:1):        {'pass' if ratio >= 3 else 'fail'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
