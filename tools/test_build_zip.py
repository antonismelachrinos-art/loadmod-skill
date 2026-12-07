#!/usr/bin/env python3
"""Regression tests for the download zip check in tools/build_zip.py.

    python3 tools/test_build_zip.py

The check once compared whole zips byte for byte, so it failed on CI whenever the
runner's zlib compressed differently from the machine that built the zip.
"""
import io
import pathlib
import sys
import unittest
import zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_zip  # noqa: E402


def repack(data, compression=zipfile.ZIP_STORED, level=None, reverse=False, edit=None, extra=None, duplicate=None):
    """Rewrite a zip with other settings, optionally changing what it holds."""
    src = zipfile.ZipFile(io.BytesIO(data))
    infos = src.infolist()[::-1] if reverse else src.infolist()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', compression, compresslevel=level) as z:
        for info in infos:
            body = src.read(info)
            if edit and info.filename == edit[0]:
                body = edit[1](body)
            new = zipfile.ZipInfo(info.filename, info.date_time)
            new.external_attr = info.external_attr
            new.compress_type = compression
            z.writestr(new, body)
            if duplicate == info.filename:
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore')
                    z.writestr(new, body)
        if extra:
            z.writestr(extra, b'x')
    return buf.getvalue()


class CheckTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = build_zip.build()

    def test_same_build_passes(self):
        self.assertEqual(build_zip.differences(self.built, self.built), [])

    def test_other_compression_and_order_pass(self):
        for kwargs in ({'compression': zipfile.ZIP_STORED},
                       {'compression': zipfile.ZIP_DEFLATED, 'level': 1, 'reverse': True}):
            repacked = repack(self.built, **kwargs)
            self.assertNotEqual(repacked, self.built)
            self.assertEqual(build_zip.differences(self.built, repacked), [], kwargs)

    def test_changed_skill_md_fails(self):
        changed = repack(self.built, edit=('loadmod/SKILL.md', lambda b: b + b'\nchanged\n'))
        self.assertEqual(build_zip.differences(self.built, changed), ['changed content in loadmod/SKILL.md'])

    def test_missing_extra_and_duplicate_fail(self):
        names = zipfile.ZipFile(io.BytesIO(self.built)).namelist()
        buf = io.BytesIO()
        src = zipfile.ZipFile(io.BytesIO(self.built))
        with zipfile.ZipFile(buf, 'w') as z:
            for info in src.infolist()[1:]:
                z.writestr(info, src.read(info))
        self.assertEqual(build_zip.differences(self.built, buf.getvalue()), [f'missing {names[0]}'])
        self.assertEqual(build_zip.differences(self.built, repack(self.built, extra='loadmod/stray.txt')),
                         ['extra loadmod/stray.txt'])
        self.assertEqual(build_zip.differences(self.built, repack(self.built, duplicate='loadmod/SKILL.md')),
                         ['duplicate entry loadmod/SKILL.md'])

    def test_changed_permissions_fail(self):
        src = zipfile.ZipFile(io.BytesIO(self.built))
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w') as z:
            for info in src.infolist():
                if info.filename == 'loadmod/SKILL.md':
                    info.external_attr = 0o600 << 16
                z.writestr(info, src.read(info))
        self.assertEqual(build_zip.differences(self.built, buf.getvalue()),
                         ['changed permissions on loadmod/SKILL.md: 600, expected 644'])

    def test_corrupt_zip_fails(self):
        problems = build_zip.differences(self.built, self.built[: len(self.built) // 2])
        self.assertEqual(len(problems), 1)
        self.assertTrue(problems[0].startswith('corrupt zip'), problems)
        flipped = bytearray(self.built)
        flipped[200] ^= 0xFF  # inside the first member's compressed data
        problems = build_zip.differences(self.built, bytes(flipped))
        self.assertTrue(problems and problems[0].startswith('corrupt zip'), problems)


if __name__ == '__main__':
    unittest.main(verbosity=1)
