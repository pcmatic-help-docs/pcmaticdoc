project = 'PC Matic Account Guide'
author = 'Independent Documentation'
release = '1.0'

extensions = [
    'sphinx_sitemap',
]

templates_path = ['_templates']
exclude_patterns = []

html_theme = 'alabaster'

html_title = 'PC Matic Account Guide'

html_theme_options = {
    'description': 'Independent informational guide',
    'show_powered_by': True,
}

html_use_index = True
html_show_sourcelink = False

html_extra_path = ['robots.txt']
