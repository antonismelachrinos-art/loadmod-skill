#!/usr/bin/env python3
"""Count a draft reply's words against its command's limit.

Usage:
    python3 reply_length.py page draft.md
    python3 reply_length.py states - < draft.md
    python3 reply_length.py --list

The limit is the "stays under N words" figure in the Length line of
commands/<command>.md, so the command file is the one place it is set. Words in
fenced code blocks (CSS, sketches) are not counted; words in tables are. When the
draft is over, the longest sections are listed so you know where to cut.

Exit codes: 0 within the limit, 1 over it, 2 bad input.
"""
import pathlib
import re
import sys

COMMANDS = pathlib.Path(__file__).resolve().parent.parent / 'commands'
WORD = re.compile(r"[^\W_](?:[\w'’.,%€$£-]*[^\W_])?|\d+(?:[.,]\d+)*")


def limit_for(command):
    path = COMMANDS / f'{command}.md'
    if not path.exists():
        return None
    m = re.search(r'\*\*Length\.\*\*[^\n]*?under ([\d,]+) words', path.read_text())
    return int(m.group(1).replace(',', '')) if m else None


def count(text):
    text = re.sub(r'```.*?```', ' ', text, flags=re.S)
    text = re.sub(r'<!--.*?-->', ' ', text, flags=re.S)
    return len(WORD.findall(text))


def sections(text):
    parts, title, buf = [], '(opening)', []
    for line in re.sub(r'```.*?```', '', text, flags=re.S).splitlines():
        m = re.match(r'#{1,4}\s+(.*)|\*\*([^*]{2,60})\*\*\s*$', line.strip())
        if m:
            parts.append((title, count('\n'.join(buf))))
            title, buf = (m.group(1) or m.group(2)).strip(), []
        else:
            buf.append(line)
    parts.append((title, count('\n'.join(buf))))
    return [p for p in parts if p[1]]


def main():
    args = sys.argv[1:]
    if not args or args[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if args == ['--list']:
        for p in sorted(COMMANDS.glob('*.md')):
            n = limit_for(p.stem)
            print(f'{p.stem:10} {n if n else "no word limit"}')
        return 0
    if len(args) != 2:
        print('Give a command and a file (or - for standard input). See --help.')
        return 2
    command, source = args
    limit = limit_for(command)
    if limit is None:
        print(f'No word limit found for "{command}". Run --list to see the commands that have one.')
        return 2
    try:
        text = sys.stdin.read() if source == '-' else pathlib.Path(source).read_text()
    except OSError as e:
        print(f'Could not read {source}: {e.strerror}')
        return 2
    n = count(text)
    if n <= limit:
        print(f'{n} words: within the {limit}-word limit for a full {command} reply.')
        return 0
    print(f'{n} words: OVER the {limit}-word limit for a full {command} reply by {n - limit}.')
    print('Longest sections:')
    for title, words in sorted(sections(text), key=lambda p: -p[1])[:5]:
        print(f'  {words:5}  {title[:60]}')
    return 1


if __name__ == '__main__':
    sys.exit(main())
