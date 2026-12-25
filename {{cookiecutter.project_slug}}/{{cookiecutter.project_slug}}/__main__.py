"""Allows `python -m {{ cookiecutter.project_slug }}` invocation."""

from {{ cookiecutter.project_slug }}.cli import main

if __name__ == "__main__":
    main()
