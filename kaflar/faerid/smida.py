#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Refresh the comparison rows or emit a self-contained chapter on stdout."""
import argparse
import base64
import csv
from html import escape
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
PHOTO = re.compile(r'src="(myndir/[a-z]+\.jpg)"')
FEET = dict(einn="Einn sýnilegur", badir="Báðir nefndir", ovist="Óvíst",
            osynilegur="Sést ekki", onefndur="Ekki nefndur")
CUTS = dict(ja="Já", ovist="Óvíst", osynilegur="Sést ekki", onefndur="Ekki nefnt")


def table():
    seen = set()
    with (ROOT / 'vitni.tsv').open(encoding='utf-8', newline='') as src:
        rows = csv.reader(src, delimiter='\t', quoting=csv.QUOTE_NONE)
        if next(rows, None) != 'id heimild fotur skurdur athugasemd slod'.split():
            raise ValueError("Rangur haus")
        for fields in rows:
            name, title, foot, cut, note, url = fields
            if (not all(fields) or name in seen or not re.fullmatch('[a-z0-9_-]+', name)
                    or urlsplit(url).scheme != 'https' or not urlsplit(url).hostname
                    or foot not in FEET or cut not in CUTS):
                raise ValueError(f"Ógild færsla í línu {rows.line_num}")
            seen.add(name)
            yield (f'<tr data-id="{name}" data-f="{foot}" data-s="{cut}">'
                   f'<td><a href="{escape(url)}">{escape(title)}</a></td>'
                   f'<td data-key="Fótur">{FEET[foot]}</td>'
                   f'<td data-key="Skurður">{CUTS[cut]}</td>'
                   f'<td>{escape(note)}</td></tr>')
    if not seen:
        raise ValueError("Engin vitni")


def embed(m):
    jpg = (ROOT / m[1]).read_bytes()
    if not jpg.startswith(b'\xff\xd8\xff'):
        raise ValueError(m[1])
    return 'src="data:image/jpeg;base64,' + base64.b64encode(jpg).decode('ascii') + '"'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument('--update', action='store_true', help='Update the rows of index.html')
    flags.add_argument('--check', action='store_true', help='Check the rows and images')
    flags.add_argument('--output', type=Path, help='Create a new file without overwriting')
    args = parser.parse_args()
    path = ROOT / 'index.html'
    raw = path.read_text(encoding='utf-8')
    start, middle = raw.split('<!-- ROWS -->\n')
    _, end = middle.split('<!-- END -->')
    updated = start + '<!-- ROWS -->\n' + '\n'.join(table()) + '\n<!-- END -->' + end
    standalone, count = PHOTO.subn(embed, updated)
    if count != 5 or standalone.count('<img ') != count:
        parser.error('Athugaðu myndaskrána')
    if args.update:
        if updated != raw:
            path.write_text(updated, encoding='utf-8')
    elif raw != updated:
        parser.error('Taflan er úrelt. Keyrðu smida.py --update')
    elif args.output:
        with args.output.open('xb') as dst:
            dst.write(standalone.encode('utf-8'))
    elif not args.check:
        sys.stdout.buffer.write(standalone.encode('utf-8'))


if __name__ == "__main__":
    main()
