# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'LASP Developer Guide'
copyright = '2024, Regents of the University of Colorado'
author = 'Matthew Bourque, Keira Brooks, Luke Charbonneau, Matthew Maclay, Veronica Martinez, Alex Ware'
release = '1.0.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'myst_parser',
    'sphinx_copybutton',
    'sphinx_design',
]

# Generate heading anchors for H1–H3 so that #slug links in .md files resolve
myst_heading_anchors = 3

templates_path = ['_templates']
# The local build output sits inside the source tree (docs/source/build)
exclude_patterns = ['build']
source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'pydata_sphinx_theme'
html_title = 'LASP Developer Guide'
html_static_path = ['_static']
html_favicon = '_static/lasp-seal.svg'
# The Edit on GitHub button already links to each page's source
html_show_sourcelink = False

# "Edit on GitHub" button on every page, opening the page's source on main
html_context = {
    'github_user': 'lasp',
    'github_repo': 'developer-guide',
    'github_version': 'main',
    'doc_path': 'docs/source',
}
html_theme_options = {
    'use_edit_page_button': True,
    # LASP logos are used with LASP permission
    'logo': {
        'image_light': '_static/lasp-logo.svg',
        'image_dark': '_static/lasp-logo-reverse.svg',
        'alt_text': 'LASP',
        'text': 'Developer Guide',
    },
    'icon_links': [
        {
            'name': 'GitHub',
            'url': 'https://github.com/lasp/developer-guide',
            'icon': 'fa-brands fa-github',
        },
    ],
    # Keep every page of the current section listed in the sidebar
    'show_nav_level': 2,
    # A search button rather than a search field keeps the header on one row
    'navbar_persistent': ['search-button'],
}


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
]
