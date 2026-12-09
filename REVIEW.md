# Reviewing a pull request

A checklist for reviewing changes to this guide. Every item comes from a rule the repository already states: the
README, `AGENTS.md`, `guideline_template.md` and [How to write technical documentation](docs/source/how_to_write_docs.md).

## What the checks already cover

Don't spend review time on these. A failing check names the problem, and the author fixes it.

- **Build:** the strict Sphinx build (`docs.yml`) fails on any warning: a broken reference, a page left out of every
  toctree, or a bad directive.
- **Formatting and spelling:** pre-commit.ci runs markdownlint, yamllint and codespell, and pushes the fixes it can make.
- **Public-safe check:** the pre-commit hooks reject internal LASP hostnames and staff emails, and strip image
  metadata.
- **Preview:** Read the Docs builds the PR, and a comment on the PR links the preview.

## What a reviewer checks

### Public and safe

The guide is public. The hooks catch hostnames and emails, but not everything.

- No credentials, usernames or passwords, and no export-controlled (ITAR/EAR) material or Controlled Unclassified
  Information (CUI).
- No links to internal tools. Where a reader needs to know an internal resource exists, it is named in plain text.
- No staff contact details or Slack channel names, and no informal meeting notes.
- Screenshots show nothing internal: hostnames, ticket keys, names or internal pages.

### In scope

- The page answers "how do I apply this at LASP?" rather than re-explaining material that is well documented
  elsewhere. It links to that material instead.
- Guidelines are recommendations, not mandates.
- It doesn't repeat another page in the guide; it links to it.

### Easy to find

- A new guideline page starts from `guideline_template.md` and keeps its sections.
- The page sits in the section that fits its topic, with an entry in that section's toctree.
- The title says what the page covers. There's no new top-level section or catch-all page without an issue discussing
  it first.

### Clear

- Acronyms are defined, and jargon is explained or avoided.
- Third person, with facts rather than opinions.
- Short sentences and paragraphs; every fenced code block has a language tag.
- The rendered preview reads correctly: headings, lists, tables, images and code blocks.

### Accurate

- What the page says is correct as far as the reviewer can tell, and links go where they say.
- An incomplete page is fine, since "in existence is better than perfect"; a page with wrong information isn't.
  Ask for the wrong part to be fixed or removed rather than for the page to be finished.
