#!/usr/bin/env python3
"""Lint CSS (or the CSS inside an HTML file) for motion problems.

Usage:
    python3 motion_lint.py styles.css
    python3 motion_lint.py page.html --max-ms 400

Flags:
    - transition or animation durations over the limit (default 400 ms)
    - animated layout properties (width, height, top, left, right, bottom, margin, padding)
    - transition: all
    - infinite animations
    - bounce or elastic curves (cubic-bezier with a y value outside 0..1)
    - animations or transitions with no prefers-reduced-motion block in the file
It reads text only. It cannot see motion added by JavaScript, and it does not judge whether a movement has a purpose.
"""
import re
import sys

LAYOUT = {'width', 'height', 'top', 'left', 'right', 'bottom', 'margin', 'padding',
          'margin-top', 'margin-left', 'max-height', 'min-height'}


def to_ms(value: str) -> float:
    value = value.strip()
    if value.endswith('ms'):
        return float(value[:-2])
    if value.endswith('s'):
        return float(value[:-1]) * 1000
    return 0.0


def css_from(text: str, path: str) -> str:
    if path.endswith(('.html', '.htm')):
        blocks = re.findall(r'<style[^>]*>(.*?)</style>', text, flags=re.S | re.I)
        inline = re.findall(r'style="([^"]*)"', text)
        return '\n'.join(blocks + [f'x{{{s}}}' for s in inline])
    return text


def main() -> int:
    args = sys.argv[1:]
    if args in (['-h'], ['--help']):
        print(__doc__)
        return 0
    limit = 400.0
    if '--max-ms' in args:
        i = args.index('--max-ms')
        limit = float(args[i + 1])
        args = args[:i] + args[i + 2:]
    if len(args) != 1:
        print(__doc__)
        return 2
    path = args[0]
    try:
        with open(path, encoding='utf-8') as fh:
            css = css_from(fh.read(), path)
    except FileNotFoundError:
        print(f'No file at {path}. Pass a .css or .html file.')
        return 2
    problems = []
    has_motion = False
    for line_no, line in enumerate(css.splitlines(), 1):
        for decl in re.findall(r'(transition|animation)(?:-duration)?\s*:\s*([^;}{]+)', line):
            has_motion = True
            prop, value = decl
            # In the shorthand the first time is the duration and a second one is the delay,
            # so only the first time in each comma-separated part is checked.
            for part in re.split(r',(?![^(]*\))', value):
                times = re.findall(r'(\d*\.?\d+m?s)\b', part)
                if times and to_ms(times[0]) > limit:
                    problems.append((line_no, f'{prop} duration {times[0]} is over {limit:g} ms'))
            if prop == 'transition':
                for part in value.split(','):
                    name = part.strip().split(' ')[0]
                    if name == 'all':
                        problems.append((line_no, 'transition: all also animates layout properties; name the properties'))
                    elif name in LAYOUT:
                        problems.append((line_no, f'transition on {name} forces layout on every frame; use transform'))
            if 'infinite' in value:
                problems.append((line_no, 'infinite animation: give it a way to stop, and stop it under reduced motion'))
        for kf in re.findall(r'@keyframes\s+[\w-]+', line):
            has_motion = True
        for bez in re.findall(r'cubic-bezier\(([^)]*)\)', line):
            nums = [float(n) for n in re.findall(r'-?\d*\.?\d+', bez)]
            if len(nums) == 4 and (not 0 <= nums[1] <= 1 or not 0 <= nums[3] <= 1):
                problems.append((line_no, f'cubic-bezier({bez}) overshoots: a bounce or elastic curve'))
    keyframe_layout = re.findall(r'@keyframes\s+([\w-]+)\s*\{(.*?)\}\s*\}', css, flags=re.S)
    for name, body in keyframe_layout:
        used = {p for p in re.findall(r'([a-z-]+)\s*:', body)} & LAYOUT
        if used:
            problems.append((0, f'@keyframes {name} animates {", ".join(sorted(used))}; use transform'))
    if has_motion and 'prefers-reduced-motion' not in css:
        problems.append((0, 'no prefers-reduced-motion block: add one that removes movement'))
    if not problems:
        print('No motion problems found.' if has_motion else 'No transitions or animations found.')
        return 0
    for line_no, msg in problems:
        print(f'line {line_no}: {msg}' if line_no else msg)
    return 1


if __name__ == '__main__':
    sys.exit(main())
