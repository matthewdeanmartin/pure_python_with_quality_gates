"""Reject answers that would render a broken project."""

import keyword
import re
import sys

ANSWERS = {
    "project_slug": r"""{{ cookiecutter.project_slug }}""",
    "project_description": r"""{{ cookiecutter.project_description }} """[:-1],
    "author_name": r"""{{ cookiecutter.author_name }} """[:-1],
}

errors = []

slug = ANSWERS["project_slug"]
if not re.fullmatch(r"[a-z][a-z0-9_]*", slug) or keyword.iskeyword(slug):
    errors.append(f"project_slug {slug!r} must be a lowercase Python package name, e.g. my_python_project")
elif slug in sys.stdlib_module_names or slug in {"tests", "docs", "scripts"}:
    errors.append(f"project_slug {slug!r} clashes with a standard library module or a template folder")

# These land inside double-quoted TOML and Python strings.
for name in ("project_description", "author_name"):
    if any(char in ANSWERS[name] for char in '"\\\n'):
        errors.append(f"{name} must be one line without double quotes or backslashes")

if errors:
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    sys.exit(1)
