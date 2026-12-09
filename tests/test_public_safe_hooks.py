"""Cases for the no-tracker-or-wiki-links pattern in .pre-commit-config.yaml."""

import re
import unittest
from pathlib import Path

import yaml

CONFIG = Path(__file__).resolve().parent.parent / '.pre-commit-config.yaml'


def hook_pattern(hook_id):
    for repo in yaml.safe_load(CONFIG.read_text())['repos']:
        for hook in repo['hooks']:
            if hook['id'] == hook_id:
                return re.compile(hook['entry'])
    raise KeyError(hook_id)


class TrackerAndWikiLinks(unittest.TestCase):
    pattern = hook_pattern('no-tracker-or-wiki-links')

    def test_caught(self):
        for line in [
            'See [the ticket](https://tracker.example.com/browse/ABC-123).',
            'https://tracker.example.com/jira/browse/PROJ-7',
            '[Notes](https://wiki.example.org/display/TEAM/Notes)',
            'https://wiki.example.org/confluence/display/TEAM',
            'https://example.atlassian.net/wiki/spaces/TEAM/pages/1',
        ]:
            with self.subTest(line=line):
                self.assertIsNotNone(self.pattern.search(line))

    def test_passed(self):
        for line in [
            'https://github.com/lasp/developer-guide/issues/112',
            'https://docs.example.com/display-options/',
            'https://example.com/browse/',
            'Run `git log` and browse/ the output.',
            '[NASA EOSDIS DOI Guidelines](https://wiki.earthdata.nasa.gov/display/DOIsforEOSDIS)',
        ]:
            with self.subTest(line=line):
                self.assertIsNone(self.pattern.search(line))


if __name__ == '__main__':
    unittest.main()
