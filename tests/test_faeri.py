# SPDX-License-Identifier: MIT
"""Offline checks for the reader, photo credits and actual table queries."""
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

CHAPTER = Path(__file__).resolve().parents[1] / 'kaflar' / 'faerid'


class ChapterTests(unittest.TestCase):
    def test_offline(self):
        subprocess.run([sys.executable, 'smida.py', '--check'], cwd=CHAPTER, check=True)
        page = subprocess.check_output([sys.executable, 'smida.py'], cwd=CHAPTER)
        self.assertEqual(page.count(b'src="data:image/jpeg;base64,'), 5)
        self.assertNotIn(b'src="myndir/', page)
        source = (CHAPTER / 'index.html').read_text(encoding='utf-8')
        self.assertEqual(source.count('<tr data-id='), 8)
        credits = (CHAPTER / 'README.md').read_text(encoding='utf-8')
        for image in re.findall('src="(myndir/[a-z]+[.]jpg)"', source):
            self.assertIn('(' + image + ')', credits)
        self.assertIn((CHAPTER.parents[1] / 'LICENSE').read_text(encoding='utf-8').strip(), source)

    @unittest.skipUnless(shutil.which('cc') and shutil.which('sh'), 'Needs cc and sh')
    def test_synthetic(self):
        subprocess.run(['sh', 'profa.sh'], cwd=CHAPTER, check=True)

    @unittest.skipUnless(shutil.which('cc'), 'Needs a C compiler')
    def test_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / 'faeri'
            subprocess.run(['cc', '-std=c17', 'faeri.c', '-o', exe], cwd=CHAPTER, check=True)
            for filters, expected in [
                    (['fotur=einn'], ['altuna', 'hordum']),
                    (['skurdur=ja'], ['bragi', 'gylfi']),
                    (['fotur=badir', 'skurdur=ja'], ['gylfi']),
                    (['fotur=einn', 'skurdur=ja'], []),
                    (['id=linga'], ['linga'])]:
                with self.subTest(filters=filters):
                    out = subprocess.run([exe, 'vitni.tsv', *filters], cwd=CHAPTER,
                                         capture_output=True, encoding='utf-8')
                    self.assertEqual(out.returncode, 0 if expected else 1, out.stderr)
                    self.assertEqual([line.split('\t')[0] for line in
                                      out.stdout.splitlines()[1:]], expected)
