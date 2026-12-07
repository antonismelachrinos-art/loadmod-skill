#!/usr/bin/env python3
"""Build site/loadmod.zip, the skill as one file for apps that install skills by upload.

    python3 tools/build_zip.py           # write site/loadmod.zip
    python3 tools/build_zip.py --check   # exit 1 if site/loadmod.zip is out of date

The zip holds one folder, loadmod/, with SKILL.md directly inside, which is the
layout Claude and ChatGPT expect. The test cases in evals/ stay out: they are for
people developing the skill, and some apps cap how many files a skill may have.
The build is deterministic, so the same skill always gives the same bytes.
"""
import io
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / 'skills' / 'loadmod'
OUT = ROOT / 'site' / 'loadmod.zip'
SKIP_DIRS = {'evals', '__pycache__'}
SKIP_FILES = {'.DS_Store'}
STAMP = (2026, 1, 1, 0, 0, 0)


def files():
    for p in sorted(SKILL.rglob('*')):
        rel = p.relative_to(SKILL)
        if p.is_dir() or rel.parts[0] in SKIP_DIRS or p.name in SKIP_FILES or p.suffix == '.pyc':
            continue
        if any(part.startswith('.') for part in rel.parts):
            continue
        yield p, rel


def content(p, rel):
    data = p.read_bytes()
    if rel.as_posix() == 'SKILL.md':
        # The zip has no evals/, so the line that points to it goes too.
        lines = data.decode('utf-8').split('\n')
        data = '\n'.join(l for l in lines if not l.startswith('- `evals/`')).encode('utf-8')
    return data


def build():
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p, rel in files():
            info = zipfile.ZipInfo('loadmod/' + rel.as_posix(), STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if p.suffix == '.py' else 0o644) << 16
            z.writestr(info, content(p, rel))
    return buf.getvalue()


def main():
    data = build()
    count = sum(1 for _ in files())
    if '--check' in sys.argv[1:]:
        if not OUT.exists() or OUT.read_bytes() != data:
            print('site/loadmod.zip is out of date: run python3 tools/build_zip.py')
            return 1
        print(f'site/loadmod.zip is current ({count} files)')
        return 0
    OUT.write_bytes(data)
    print(f'wrote {OUT.relative_to(ROOT)}: {count} files, {len(data) // 1024} KB')
    return 0


if __name__ == '__main__':
    sys.exit(main())
