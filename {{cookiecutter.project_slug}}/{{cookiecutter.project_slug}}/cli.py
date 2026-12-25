"""Command-line entry point for {{ cookiecutter.project_slug }}."""

from __future__ import annotations

import argparse

from {{ cookiecutter.project_slug }}.__about__ import __version__


def main() -> None:
    """Run the {{ cookiecutter.project_slug }} CLI."""
    parser = argparse.ArgumentParser(
        prog="{{ cookiecutter.project_slug }}",
        description="{{ cookiecutter.project_description }}",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    # TODO: add subcommands here
    args = parser.parse_args()
    _ = args  # remove once subcommands are added


if __name__ == "__main__":
    main()
