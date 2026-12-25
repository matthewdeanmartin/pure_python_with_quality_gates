#!/usr/bin/env bash
set -euo pipefail
source ./.bitrab-ci-scripts/setup.sh
uv run isort --check-only {{ cookiecutter.project_slug }} tests
uv run black --check {{ cookiecutter.project_slug }} tests
uv run ruff check --quiet {{ cookiecutter.project_slug }} tests
uv run pylint --score=n --reports=n --rcfile=.pylintrc {{ cookiecutter.project_slug }}
uv run pylint --score=n --reports=n --rcfile=.pylintrc_tests tests
