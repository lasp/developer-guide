---
applyTo: "**"
excludeAgent: "cloud-agent"
---

# Reviewing a pull request to the LASP Developer Guide

These are the review criteria for this repository, for human reviewers and for automated reviewers such as Copilot
code review. The guide is a public Sphinx site of Markdown pages under `docs/source/`. Its job is to answer "how do we
do this at LASP?", not to re-teach material that is well documented elsewhere.

## How to comment

- Comment only on the criteria below. Cite the criterion a comment rests on, and suggest the change.
- Don't comment on what the automated checks cover (next section): a failing check already names the problem.
- Don't block a page for being incomplete. A short, accurate page is better than no page. Ask for wrong information to
  be fixed or removed, not for the page to be finished.
- Be brief and kind. Many contributors are scientists making their first pull request.

## What the automated checks cover

- **Build:** the strict Sphinx build fails on any warning: a broken reference, a page in no toctree, a bad directive.
- **Formatting and spelling:** pre-commit.ci runs markdownlint, yamllint and codespell, and pushes the fixes it can.
- **Public-safe hook:** rejects internal LASP hostnames and staff emails, and strips image metadata.
- **Preview:** Read the Docs builds the PR, and a comment on the PR links the preview.

## Criteria

### Public and safe

The guide is public, and the hooks catch only some of what can't be published.

- No credentials, usernames or passwords, no export-controlled (ITAR/EAR) material, and no Controlled Unclassified
  Information (CUI).
- No links to internal tools, wikis or trackers. Where a reader needs to know an internal resource exists, it is named
  in plain text with no URL.
- No staff contact details, Slack channel names or informal meeting notes.
- Screenshots and diagrams show nothing internal: hostnames, ticket keys, names or internal pages.

### LASP-specific, not upstream

- The page covers what only LASP can write: how LASP applies a practice, the choices LASP projects made and why, and
  LASP's own setup.
- For general or upstream material (a tool's own documentation, a language tutorial, a standard), the page gives
  curated links and short excerpts with a line on why each matters at LASP, not a long tutorial. Flag passages that
  restate upstream documentation at length, and suggest a link instead.
- Lessons learned are welcome: what a team tried, what worked and what didn't, and what it would do again. They are the
  kind of content only LASP can provide.
- The page recommends practices clearly enough that a team without its own standards can adopt them, and leaves room
  for each team to tailor them.
- The page doesn't repeat another page in the guide; it links to it.

### Easy to find

- A new guideline page starts from `guideline_template.md` and keeps its sections.
- The page sits in the section that fits its topic, listed with a one-line description and a toctree entry on that section's `index.md`.
- The title says what the page covers. A new top-level section or a catch-all page needs an issue discussing it first.

### Clear

- Acronyms are defined, and jargon is explained or avoided.
- Written in the third person, with facts, sources or first-hand experience rather than unsupported opinion.
- Short sentences and paragraphs. Every fenced code block has a language tag.

### Accurate

- What the page says is correct as far as the reviewer can tell, and links go where they say.
- Code examples would run as written.
