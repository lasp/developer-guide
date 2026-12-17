# developer-guide

[![DOI](https://zenodo.org/badge/github/784904902.svg)](https://doi.org/10.5281/zenodo.25311733)

This repository contains the source code for the LASP developer guide. This README serves as a
guide for those who wish to contribute. For more information about purpose, motivation, scope, and
contents of the developer guide, see the developer guide homepage here:
<https://lasp-developer-guide.readthedocs.io/>.

## Contributing

### Contributing from the browser

No local setup is needed for a small change:

* **Edit a page:** use the "Edit on GitHub" link on any page of the site. GitHub opens the source in its editor,
  forks the repository for you if needed, and opens a pull request.
* **Suggest a change without editing:** open an [issue](https://github.com/lasp/developer-guide/issues/new/choose) to
  report a problem or suggest a page.

A browser edit needs no local hooks: pre-commit.ci runs them on the pull request.

### First-time setup

The build needs Python 3.11.5 or newer. The markdownlint hook runs on your system Node, which must be 22.22.2+ or 24.15+.
After cloning the repo, run these commands once:

```bash
pip install poetry
poetry install                   # creates .venv/ with Sphinx, the doc dependencies and pre-commit
poetry run pre-commit install    # wires up the git commit hooks
```

`pre-commit install` is important — it runs a set of checks automatically every time you
`git commit`, so formatting problems are caught locally before they ever reach CI.

### Making changes

1. Create a branch: `git checkout -b my-branch`
2. Edit or add `.md` files under `docs/source/`
3. Preview the docs locally (see below)
4. Commit — pre-commit hooks run automatically and fix what they can
5. If hooks modify files, `git add .` and commit again
6. Push and open a pull request

### Previewing docs locally

For a live preview that rebuilds and reloads the page each time you save a file:

```bash
poetry run sphinx-autobuild docs/source docs/source/build
```

Then open <http://127.0.0.1:8000>. For a one-off build instead:

```bash
poetry run sphinx-build -n docs/source docs/source/build
open docs/source/build/index.html
```

To match CI exactly (warnings treated as errors):

```bash
poetry run sphinx-build -W --keep-going -n docs/source docs/source/build
```

### Pre-commit hooks

The following checks run automatically on every `git commit`:

| Hook | What it catches / fixes |
|---|---|
| `trailing-whitespace` | Trailing spaces (auto-fixed) |
| `end-of-file-fixer` | Missing trailing newline (auto-fixed) |
| `check-merge-conflict` | Leftover `<<<<`/`>>>>` conflict markers |
| `check-yaml` | Syntax errors in YAML files |
| `check-case-conflict` | Filenames that differ only by case |
| `markdownlint` | Heading hierarchy, list style, blank lines (auto-fixes where safe) |
| `yamllint` | Style issues in workflow and config YAML |
| `codespell` | Spelling mistakes in `.md`, `.rst`, `.yml` (auto-fixes unambiguous ones) |
| `public-safe` | Internal LASP hosts, staff emails, and Jira or Confluence links on any host, which must not appear in this public guide. On a finding it prints how to fix it, including how to allow a public site |
| `test-public-safe` | Runs `tests/` when the public-safe script or its tests change |
| `python-blocks-parse` | Python code blocks in Markdown that would not run because they don't parse; prints the file and line |
| `strip-image-metadata` | Hidden metadata in PNG and JPEG files (EXIF, XMP, editor source such as draw.io diagrams); strips it and fails so you can stage the result |

To run all hooks manually against every file:

```bash
poetry run pre-commit run --all-files
```

Hooks that can auto-fix (trailing whitespace, missing newlines, some Markdown issues, spelling)
will modify files and exit non-zero. Just `git add .` and commit again — the fixes are already
applied.

### What happens when you open a pull request

These automated checks run on every PR:

1. **GitHub Actions — "Build Sphinx docs"** (~2 min): builds the docs with warnings-as-errors.
   Click **Details** on the check to see the full Sphinx output in the job summary.

2. **Read the Docs** (~5–8 min): builds a live preview of exactly what
   the docs will look like if merged. Click **Details** for a direct URL you can open in any
   browser — no login or download required. A comment on the PR also links the preview.

3. **pre-commit.ci**: runs the pre-commit hooks and pushes any automatic fixes to the PR branch. Pull those
   commits before pushing further changes.

All checks must pass before a PR can be merged.

A separate **Link Check** workflow checks every external link once a week and can be run by hand from the
Actions tab. When it finds broken links, it opens an issue listing them, or updates the one already open. On a PR
that changes pages, **Link Check (PR)** lists any broken links on those pages in its job summary and fails until
they are fixed; broken links on other pages don't fail it. To check links locally, run `poetry run sphinx-build -b linkcheck docs/source docs/source/build/linkcheck`.

### Markdown

This project uses Markdown for all documentation content.
[This Markdown Guide](https://markdownguide.org) is a good resource. New contributors are also
encouraged to look through existing documents for formatting examples.

There is no line-length limit: write prose naturally. Line breaks in Markdown source do not change the rendered page.

### Organization

Documents are organized by topic under `docs/source/`. If it is not clear where to place a new
document, open a GitHub issue so the group can discuss it.

Use `guideline_template.md` as the starting point for any new guideline page, and add the
new file to its section page (the `index.md` in that directory): an entry in its list, with one line saying what it covers, and in its toctree.

### Consistency in formatting, language, and tone

* Avoid sharing opinions about topics without supporting facts
* Stick to third-person language and avoid using first-person
* Avoid jargon, acronyms, or abbreviations unless they are defined
* Keep sentences and paragraphs concise; break up long blocks of text
* Format code snippets consistently (always specify a language tag on fenced code blocks)

### What is out of scope

* Do not include any credentials, usernames, passwords, etc.
* Do not include links, URLs or hostnames for LASP internal resources. Where a reader needs to know one exists,
  name it in plain text
* Do not include any material that is considered Controlled Unclassified Information (CUI)
* Do not include informal meeting notes

### git Workflow

If you would like to contribute changes to the content of this repository, do the following:

1. Create a fork of this repository
2. Make a local clone of your fork:

```bash
git clone https://github.com/<username>/developer-guide.git  # HTTPS
git clone git@github.com:<username>/developer-guide.git      # SSH
cd developer-guide/
```

3. Set your personal fork to point to an `origin` and `upstream` remote:

```bash
git remote set-url origin git@github.com:<username>/developer-guide.git
git remote add upstream git@github.com:lasp/developer-guide.git
```

4. Run the first-time setup steps above (`poetry install`, `poetry run pre-commit install`)
5. Create a branch: `git checkout -b <branch-name>`
6. Make changes, commit (`git add <file>`, `git commit -m "<message>"`)
7. Push: `git push origin <branch-name>`
8. Open a pull request against `lasp/developer-guide`
9. The automated checks will run; address any failures before requesting review
10. Iterate with reviewers until approved, then merge

<!-- markdownlint-disable-next-line MD026 -->
## Questions?

Questions about this effort can be asked on Slack or in a
[GitHub issue](https://github.com/lasp/developer-guide/issues).
