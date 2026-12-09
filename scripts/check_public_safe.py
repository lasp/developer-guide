"""Fail when a file holds an internal LASP host, a staff email, or a Jira or Confluence link.

Usage: python scripts/check_public_safe.py FILE [FILE ...]
Prints FILE:LINE, the reason and the match for each finding, then how to fix it, and exits 1 if any were found.
"""

import re
import sys
from pathlib import Path

# Public hosts that the checks below would otherwise flag. Add a host here only when anyone can open
# its pages without a LASP login, and say why in the pull request.
PUBLIC_LASP_HOSTS = {'www.lasp.colorado.edu'}
PUBLIC_WIKI_HOSTS = {'wiki.earthdata.nasa.gov'}

# Files that may name LASP emails: the conduct contact and the package authors
EMAIL_ALLOWED_FILES = {'CODE_OF_CONDUCT.md', 'pyproject.toml'}

LASP_HOST = re.compile(r'\b(?:[a-z0-9-]+\.)+lasp\.colorado\.edu\b', re.IGNORECASE)
LASP_EMAIL = re.compile(r'[\w.+-]+@(?:[a-z0-9-]+\.)*lasp\.colorado\.edu\b', re.IGNORECASE)
URL = re.compile(r'https?://([^/\s)>\]"\']+)(/[^\s)>\]"\']*)', re.IGNORECASE)
TRACKER_OR_WIKI_PATH = re.compile(r'/(?:browse/[a-z][a-z0-9]+-[0-9]+|display/|wiki/spaces/)', re.IGNORECASE)

HELP = """
This guide is public, so it can't hold internal hosts, staff contact details or internal tracker and wiki links.
  - An internal link: remove it, or describe the resource in plain text with no URL.
  - A staff email: remove it, or point to the team or a public contact page instead.
  - A public site that was flagged (anyone can open it without a LASP login): add its host to PUBLIC_LASP_HOSTS
    or PUBLIC_WIKI_HOSTS in scripts/check_public_safe.py, and say why in the pull request.
"""


def findings(line, email_allowed):
    """Yield (reason, match) for each public-safe problem in one line of text."""
    emails = [] if email_allowed else [m.group() for m in LASP_EMAIL.finditer(line)]
    for email in emails:
        yield 'LASP email', email
    for match in LASP_HOST.finditer(line):
        host = match.group().lower()
        if host not in PUBLIC_LASP_HOSTS and not any(email.lower().endswith('@' + host) for email in emails):
            yield 'internal LASP host', match.group()
    for match in URL.finditer(line):
        host = match.group(1).rsplit('@', 1)[-1].split(':')[0].lower()
        if TRACKER_OR_WIKI_PATH.search(match.group(2)) and host not in PUBLIC_WIKI_HOSTS:
            yield 'Jira or Confluence link', match.group()


def main(paths):
    found = False
    for path in paths:
        email_allowed = Path(path).name in EMAIL_ALLOWED_FILES
        with open(path, encoding='utf-8', errors='replace') as f:
            for number, line in enumerate(f, start=1):
                for reason, match in findings(line, email_allowed):
                    found = True
                    print(f'{path}:{number}: {reason}: {match}')
    if found:
        print(HELP)
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
