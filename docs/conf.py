"""RMCP documentation uses py-canon with additional R and CLI reference options."""

from py_canon.sphinx import configure

configure(globals())
globals()["extensions"].append("sphinx.ext.autosectionlabel")

# Theme options for Furo
html_theme_options = {
    # Enable navigation with keyboard arrows
    "navigation_with_keys": True,
    # Show edit button on top of page (if source is available)
    "top_of_page_buttons": ["edit", "view"],
    # Light mode CSS variables for branding
    "light_css_variables": {
        "color-brand-primary": "#0066CC",
        "color-brand-content": "#0066CC",
        "font-stack": "-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif",
        "font-stack--monospace": "SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace",
    },
    # Dark mode CSS variables
    "dark_css_variables": {
        "color-brand-primary": "#4A9EFF",
        "color-brand-content": "#4A9EFF",
    },
    # Sidebar configuration
    "sidebar_hide_name": False,
}

# -- Extension configuration -------------------------------------------------

# autodoc
autodoc_default_options = {
    "members": True,
    "member-order": "bysource",
    "special-members": "__init__",
    "undoc-members": True,
    "exclude-members": "__weakref__",
    "show-inheritance": True,
}
autodoc_typehints = "both"
autodoc_typehints_description_target = "documented"
autodoc_preserve_defaults = True

# autosummary
autosummary_generate = True
autosummary_generate_overwrite = True
autosummary_imported_members = False

# napoleon - for Google/NumPy style docstrings
napoleon_google_docstring = True
napoleon_numpy_docstring = True
napoleon_include_init_with_doc = False
napoleon_include_private_with_doc = False

# intersphinx
intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "click": ("https://click.palletsprojects.com/en/8.1.x/", None),
}

# MyST parser configuration
myst_enable_extensions = [
    "deflist",
    "tasklist",
    "colon_fence",
    "attrs_inline",
    "attrs_block",
    "fieldlist",
    "substitution",
    "dollarmath",
]

# Enable including content from other files
myst_heading_anchors = 3
myst_fence_as_directive = ["note", "warning", "error"]

# autosectionlabel
autosectionlabel_prefix_document = True

# Copy button configuration
copybutton_prompt_text = r">>> |\.\.\. |\$ |In \[\d*\]: | {2,5}\.\.\.: | {5,8}: "
copybutton_prompt_is_regexp = True
