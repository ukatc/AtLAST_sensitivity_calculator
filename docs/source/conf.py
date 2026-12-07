# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
# import os
import sys
# import sphinx_rtd_theme
# sys.path.insert(0, os.path.abspath('.'))
sys.path.insert(0, '../')


# -- Project information -----------------------------------------------------

project = 'AtLAST Sensitivity Calculator'
copyright = '2026, UK ATC'
author = "AtLAST Sensitivity Calculator Team"

# The full version, including alpha/beta/rc tags
release = '2.0.0'


# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
   'myst_parser',
   'sphinx.ext.duration',
   'sphinx.ext.doctest',
   'sphinx.ext.autodoc',
   'sphinx.ext.viewcode',
   'sphinx_rtd_theme',
   'nbsphinx',
   'sphinx_copybutton',
   'sphinxcontrib.plantuml',
   'sphinx.ext.todo',
]

# added as enablers for extended markdown and platuml extension 
# see  https://www.devhowto.dev/misc/sphinx-readthedocs-plantuml.html and
#      https://myst-parser.readthedocs.io/en/latest/
myst_enable_extensions = [
  'colon_fence',
  'strikethrough',
  'attrs_block',
]

todo_include_todos = True

#latex_docclass = {    "manual": "article",}
#latex_toplevel_sectioning = "section"
#latex_tocdepth = 4

latex_elements = {
    'preamble': r'''
\makeatletter
% Ensure multi-row header cells inherit the table header background color instead of defaulting to white
\def\spx@table@hackCT@nocolor{\ifnum\currentgrouptype=6\relax
    \let\CT@setup\spx@CT@setup@inmergedcell
    \else\aftergroup\spx@table@hackCT@nocolor\fi
}
\makeatother
''',
}

# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = "sphinx_rtd_theme"

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ['_static']

html_css_files = ['css/custom_theme.css']
