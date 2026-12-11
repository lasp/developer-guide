"""Fail when a ```python code block in a Markdown file does not parse.

Usage: python scripts/check_python_blocks.py FILE.md [FILE.md ...]
Prints FILE:LINE and the syntax error for each block that fails, and exits 1 if any did.
"""

import ast
import re
import sys
import textwrap

FENCE = re.compile(r'^(?P<indent>\s*)(?P<fence>`{3,}|~{3,})\s*(?P<lang>[^\s`]*)')


def python_blocks(lines):
    """Yield (first code line number, code) for each python-tagged fenced block."""
    i = 0
    while i < len(lines):
        opening = FENCE.match(lines[i])
        if not opening:
            i += 1
            continue
        fence = opening['fence']
        start = i + 1
        i = start
        while i < len(lines) and not lines[i].strip().startswith(fence):
            i += 1
        if opening['lang'].lower() in {'python', 'py', 'python3'}:
            yield start + 1, textwrap.dedent(''.join(lines[start:i]))
        i += 1


def main(paths):
    failed = False
    for path in paths:
        with open(path, encoding='utf-8') as f:
            lines = f.readlines()
        for first_line, code in python_blocks(lines):
            try:
                ast.parse(code)
            except SyntaxError as err:
                failed = True
                print(f'{path}:{first_line + (err.lineno or 1) - 1}: {err.msg}')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
