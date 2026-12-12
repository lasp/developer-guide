# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'LASP Developer Guide'
copyright = '2024, Regents of the University of Colorado'
author = 'Keira Brooks, Luke Charbonneau, Matthew Maclay, Veronica Martinez, Alex Ware'
release = '1.0.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'myst_parser',
    'sphinx_copybutton',
    'sphinx_last_updated_by_git',
    'sphinx_llms_txt',
]

# Generate heading anchors for H1–H3 so that #slug links in .md files resolve
myst_heading_anchors = 3

# llms.txt lists every page and llms-full.txt holds them all, for readers and tools that prefer plain text.
# Links are relative to llms.txt, so they resolve on Read the Docs, in PR previews and in a local build.
llms_txt_uri_template = '_sources/{docname}{suffix}{sourcelink_suffix}'

templates_path = ['_templates']
# The local build output sits inside the source tree (docs/source/build)
exclude_patterns = ['build']
source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_book_theme'
html_title = 'LASP Developer Guide'
html_static_path = ['_static']
html_css_files = ['css/custom.css']
html_favicon = '_static/lasp-seal.svg'
# Footer date of each page's last commit (sphinx-last-updated-by-git)
html_last_updated_fmt = '%Y-%m-%d'
# A page not yet committed keeps its _sources copy, which llms.txt links to
git_untracked_show_sourcelink = True
html_theme_options = {
    # LASP logos are used with LASP permission
    'logo': {
        'image_light': '_static/lasp-logo.svg',
        'image_dark': '_static/lasp-logo-reverse.svg',
        'text': 'Developer Guide',
        'alt_text': 'LASP Developer Guide - Home',
    },
    'repository_url': 'https://github.com/lasp/developer-guide',
    'repository_branch': 'main',
    'path_to_docs': 'docs/source',
    'use_edit_page_button': True,
    'use_repository_button': True,
    'use_issues_button': True,
    'use_download_button': False,
    'use_fullscreen_button': False,
    # Search sits in the sidebar; no second search box in a top bar
    'navbar_persistent': [],
    'show_toc_level': 2,
    'footer_content_items': ['copyright.html', 'last-updated.html'],
}
# Light by default; the header toggle switches to dark or the system setting
html_context = {'default_mode': 'light'}


# -- Link check (sphinx-build -b linkcheck) ----------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-the-linkcheck-builder

linkcheck_timeout = 30
linkcheck_retries = 2
# Single-page apps whose anchors are routes, not elements in the served HTML
linkcheck_anchors_ignore_for_url = [r'https://citation-file-format\.github\.io/.*']
# Sites that refuse automated requests
linkcheck_ignore = [
    r'https://www\.agu\.org/.*',
    r'https://www\.biorxiv\.org/.*',
    r'https://fedorarepository\.org/.*',
    r'https://midas\.umich\.edu/.*',
    r'https://scholar\.colorado\.edu/.*',
    r'https://www\.earthdata\.nasa\.gov/.*',
]
