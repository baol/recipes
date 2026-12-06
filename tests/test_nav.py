"""Check that docs/.nav.yml lists every section folder, and nothing else."""

import re
import unittest
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / 'docs'


class NavTests(unittest.TestCase):
    def test_nav_lists_every_section(self):
        text = (DOCS / '.nav.yml').read_text(encoding='utf-8')
        listed = [item.strip('"\'') for item in re.findall(r'^  - (.+)$', text, re.M)]
        sections = {path.name for path in DOCS.iterdir()
                    if path.is_dir() and any(path.glob('*.md'))}
        self.assertEqual(sorted(set(listed) - {'index.md'}), sorted(sections),
                         'list every folder with recipes in docs/.nav.yml')
        self.assertEqual(len(listed), len(set(listed)), 'no duplicates')


if __name__ == '__main__':
    unittest.main()
