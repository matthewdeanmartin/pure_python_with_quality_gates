#!/usr/bin/env bash
set -euo pipefail
source ./.bitrab-ci-scripts/setup.sh
uv run interrogate {{ cookiecutter.project_slug }} --verbose --fail-under 70
uv run codespell --ignore-words=private_dictionary.txt {{ cookiecutter.project_slug }} tests README.md CHANGELOG.md docs || true
uv run pylint --score=n --reports=n --rcfile=.pylintrc_spell {{ cookiecutter.project_slug }} || true
