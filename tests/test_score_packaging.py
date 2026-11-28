"""Check that both selectable scoring entries share an intact packaged workflow."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ScoringPackageTests(unittest.TestCase):
    def test_distinct_discoverable_entries_and_prompts(self):
        names = []
        for folder in ('score', 'score-detailed'):
            skill = ROOT/'skills'/folder
            frontmatter = (skill/'SKILL.md').read_text(encoding='utf-8').split('---')[1]
            name = re.search(r'^name:\s*(\S+)', frontmatter, re.M).group(1)
            names.append(name)
            self.assertEqual(name, folder)
            interface = (skill/'agents/openai.yaml').read_text(encoding='utf-8')
            self.assertEqual(re.findall(r'\$([a-z][a-z0-9-]*)', interface), [name])
        self.assertEqual(len(set(names)), 2)

    def test_references_resolve_and_helpers_are_not_duplicated(self):
        for folder in ('score', 'score-detailed'):
            for source in (ROOT/'skills'/folder).rglob('*.md'):
                for link in re.findall(r'\]\(([^)]+)\)', source.read_text(encoding='utf-8')):
                    if '://' not in link and not link.startswith('#'):
                        target = (source.parent/link.split('#')[0]).resolve()
                        self.assertTrue(target.is_relative_to(ROOT), (source, link))
                        self.assertTrue(target.is_file(), (source, link))
        for helper in ('rank.py', 'evidence_cache.py', 'workbook_plan.py'):
            self.assertEqual(list((ROOT/'skills').rglob(helper)), [ROOT/'skills/score/scripts'/helper])


if __name__ == '__main__':
    unittest.main()
