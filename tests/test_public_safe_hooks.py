"""Cases for scripts/check_public_safe.py."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))

from check_public_safe import findings  # noqa: E402


def reasons(line, email_allowed=False):
    return [reason for reason, _ in findings(line, email_allowed)]


class PublicSafeCheck(unittest.TestCase):
    def test_caught(self):
        for line, expected in [
            ('See https://example-host.lasp.colorado.edu/page', ['internal LASP host']),
            ('ssh example-host.lasp.colorado.edu', ['internal LASP host']),
            ('Contact someone@lasp.colorado.edu', ['LASP email']),
            ('Contact someone@example-host.lasp.colorado.edu', ['LASP email']),
            ('See [the ticket](https://tracker.example.com/browse/ABC-123).', ['Jira or Confluence link']),
            ('https://tracker.example.com/jira/browse/PROJ-7', ['Jira or Confluence link']),
            ('[Notes](https://wiki.example.org/display/TEAM/Notes)', ['Jira or Confluence link']),
            ('https://wiki.example.org/confluence/display/TEAM', ['Jira or Confluence link']),
            ('https://example.atlassian.net/wiki/spaces/TEAM/pages/1', ['Jira or Confluence link']),
        ]:
            with self.subTest(line=line):
                self.assertEqual(reasons(line), expected)

    def test_passed(self):
        for line in [
            'https://www.lasp.colorado.edu/our-expertise/',
            'https://lasp.colorado.edu/',
            'https://github.com/lasp/developer-guide/issues/112',
            'https://docs.example.com/display-options/',
            'https://example.com/browse/',
            'Run `git log` and browse/ the output.',
            '[NASA EOSDIS DOI Guidelines](https://wiki.earthdata.nasa.gov/display/DOIsforEOSDIS)',
        ]:
            with self.subTest(line=line):
                self.assertEqual(reasons(line), [])

    def test_email_allowed_files(self):
        self.assertEqual(reasons('email = "someone@lasp.colorado.edu"', email_allowed=True), [])
        self.assertEqual(reasons('https://example-host.lasp.colorado.edu', email_allowed=True), ['internal LASP host'])


if __name__ == '__main__':
    unittest.main()
