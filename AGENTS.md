# AGENTS.md — LASP Developer Guide

## Project Overview

A Sphinx documentation site of developer guidelines for anyone who writes software at LASP (Laboratory for Atmospheric
and Space Physics): flight software, mission operations, web and data systems alike. No section belongs to one team.
Published at <https://lasp-developer-guide.readthedocs.io/> via ReadTheDocs on every push to `main`.

## Architecture

- **Content files**: Markdown (`.md`) under `docs/source/` — this is where all guideline prose lives.
- **Section pages**: an `index.md` in each directory introduces the section, lists each page with one line on what it covers, and holds a hidden `toctree` that sets the navigation order.
- **Build output**: `docs/source/build/` (gitignored, not committed).
- **Plain-text copies**: each build also writes `llms.txt` (a list of every page) and `llms-full.txt` (every page in
  one file), and serves each page's Markdown source under `_sources/` (`sphinx-llms-txt`).
- **Sphinx config**: `docs/source/conf.py` — uses `myst_parser` for Markdown sources and the Sphinx Book Theme
  (`sphinx-book-theme`), light by default with a dark toggle. Each page's footer shows the date of its last commit
  (`sphinx-last-updated-by-git`), so builds need the full git history; CI and ReadTheDocs fetch it.

### Content Sections (in `docs/source/`)

The sidebar shows six sections. Navigation comes from the `toctree`s, not the directories, so a section can list
pages from several directories without moving files (moving a file changes its URL).

| Section | Section page | Pages from |
|---|---|---|
| Start here | `about.md` | |
| Writing Code | `programming_languages/index.md` | `programming_languages/python/`, `programming_languages/java/` |
| Development Workflow | `workflows/index.md` | `workflows/open_source/` (shown as "Collaborating on Code"), `workflows/docker/`, `workflows/generative_ai_tools/` |
| Working with Data | `data_management/index.md` | `data_management/`, `data_management/file_formats/` |
| Publishing and Sharing | `publishing/index.md` | `licensing.md`, `workflows/open_source/citing_software.md`, `data_management/citing_and_publishing_datasets.md`, `data_management/digital_object_identifiers.md` |
| Contributing | `contributing.md` | `how_to_write_docs.md`, and a link to `REVIEW.md` |

The home page `index.md` gives each section a heading, one line on what it covers and its key pages; update it when a section is added or renamed, or a key page changes.

## Developer Workflows

### Install dependencies

```bash
pip install poetry              # install tooling (once per machine)
poetry install                  # create .venv/ with Sphinx, doc dependencies and pre-commit
poetry run pre-commit install   # wire up the git commit hooks
```

### Build docs locally

```bash
# Live preview at http://127.0.0.1:8000, rebuilt on every save
poetry run sphinx-autobuild docs/source docs/source/build

# Standard preview build (lenient — shows warnings but does not fail)
poetry run sphinx-build -n docs/source docs/source/build
open docs/source/build/index.html

# Strict build — matches CI exactly (warnings treated as errors)
poetry run sphinx-build -W --keep-going -n docs/source docs/source/build
```

### Pre-commit hooks (run automatically on `git commit`)

```bash
poetry run pre-commit run --all-files  # run manually against every file
```

Hooks enforce: trailing whitespace, end-of-file newlines, mixed line endings, YAML syntax/style,
merge-conflict markers, case-conflict filenames, large files (>1 MB), no AWS credentials/private
keys, no direct commits to `main`, **codespell** (`.md`/`.rst`/`.yml`), **markdownlint**,
**yamllint**, **public-safe** (`scripts/check_public_safe.py`: no LASP subdomain other than `www`, no staff email outside
`CODE_OF_CONDUCT.md` and `pyproject.toml`, and no Jira or Confluence link on any host; public sites are allowed by
host in the script, and its cases are in `tests/`), **python-blocks-parse** (every ```` ```python ```` block in a `.md` file parses), and
**strip-image-metadata** (removes EXIF, XMP
and editor source from PNG and JPEG files).

Auto-fixing hooks (trailing whitespace, newlines, markdownlint `--fix`, codespell `--write-changes`, strip-image-metadata)
modify files and exit non-zero — just `git add . && git commit` again after they run.

## Adding New Content

1. Copy `guideline_template.md` as the starting point for any new guideline page.
2. Place the `.md` file in the appropriate `docs/source/<section>/` subdirectory.
3. Add it to the section page's `toctree` and list it there, with one line saying what it covers.
4. If creating a new subsection, add an `index.md` for it and reference it from the parent section page.

### Standard guideline structure (`guideline_template.md`)

Every guideline page should have these sections (in order):
- Short description
- **Purpose for this guideline**
- **Options for this guideline**
- **How to apply this guideline**
- **Useful Links**
- **Acronyms**

## Project-Specific Conventions

- **Line length**: No hard limit enforced. MD013 is disabled in markdownlint because it cannot be
  auto-fixed and has no effect on rendered Sphinx/HTML output. Write prose naturally.
- **Markdownlint exclusions** (see `.markdownlint.yaml`): MD013 (line length), MD014 (dollar signs
  before commands), MD029 (ordered list prefix), MD033 (inline HTML), MD034 (bare URLs), MD036
  (emphasis as header).
- **Codespell**: runs on `.md`, `.rst`, `.yml`; `nd`, `ND`, `SORCE` and `sav` are allowed (`--ignore-words-list` in
  `.pre-commit-config.yaml`, mirrored in `pyproject.toml`).
- **Markdown only**: every page, section pages included, is `.md`; `toctree`s use MyST's `{toctree}` directive.
- **Scope**: pages recommend practices clearly enough that a team without its own standards can adopt them. Focus on "How do I apply this concept in my work at LASP?" rather than re-explaining broadly documented topics.

## CI

- `docs.yml` runs the strict Sphinx build on every PR.
- pre-commit.ci runs the hooks on every PR and commits the fixes it can make.
- `links.yml` runs Sphinx's link checker weekly and on demand, and opens or updates an issue listing broken links.
- `links-pr.yml` runs it on PRs that change pages, lists broken links on those pages in the job summary, and fails
  when there are any. Broken links on pages the PR doesn't change never fail it.
- ReadTheDocs builds a preview for each PR and publishes `main`; no manual deployment step exists.

## Reviewing

The review criteria are in `.github/instructions/review.instructions.md`, which Copilot code review reads;
`REVIEW.md` summarizes them for people.

## Public-safe rule

The guide is public. Never add internal hostnames, links to internal tools, credentials, staff contact details,
Slack channel names, export-controlled (ITAR/EAR) or CUI material. Where a reader needs to know an internal resource
exists, describe it in plain text without a URL.
