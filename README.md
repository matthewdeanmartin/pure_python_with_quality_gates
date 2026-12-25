# pure_python_with_quality_gates

A cookiecutter template for Python packages with a full quality-gate stack, based on the conventions used in
[pathkeeper](https://github.com/matthewdeanmartin/pathkeeper),
[bash2yaml](https://github.com/matthewdeanmartin/bash2yaml),
[troml_dev_status](https://github.com/matthewdeanmartin/troml_dev_status), and
[bitrab](https://github.com/matthewdeanmartin/bitrab).

## What you get

| Area | Tool(s) |
|---|---|
| Formatting | black, isort, ruff (auto-fix), yamlfix, mdformat |
| Linting | ruff (check), pylint × 3 configs (main / tests / spelling) |
| Type checking | mypy (strict) |
| Security | bandit, **uv audit**, **pip-audit** (no twine anywhere) |
| Testing | pytest + xdist, randomly, sugar, mock, timeout, hypothesis |
| Multi-version CI | tox + tox-uv (py311 → py314) |
| Metadata sync | metametameta (`__about__.py` ↔ pyproject.toml) |
| Version guard | jiggle_version |
| Dev-status check | troml-dev-status |
| Spell check | codespell + pylint spelling config + private_dictionary.txt |
| Docs | mkdocs (readthedocs theme) + mkdocstrings, hosted on Read the Docs |
| CI — GitHub | GitHub Actions: build/test + publish to PyPI via OIDC (no tokens) |
| CI — local/GitLab | `.bitrab-ci.yml` + `.bitrab-ci-scripts/` shell scripts |
| Pre-commit | one local hook that runs `make format-check` |

## Requirements

```bash
pipx install cookiecutter
# or run it without installing, using uv:
uvx cookiecutter gh:matthewdeanmartin/pure_python_with_quality_gates
```

Generated projects need [uv](https://docs.astral.sh/uv/), `make` and `bash` (Git Bash on Windows).

## Usage

```bash
cookiecutter gh:matthewdeanmartin/pure_python_with_quality_gates
# or from a local clone:
cookiecutter /path/to/pure_python_with_quality_gates
```

You will be prompted for:

| Variable | Default | Notes |
|---|---|---|
| `project_name` | `My Python Project` | Human-readable display name |
| `project_slug` | _(from project name)_ | Package name and directory name — no spaces, no hyphens |
| `project_description` | `A Python project with quality gates` | One line, no double quotes or backslashes |
| `author_name` | `Matthew Martin` | |
| `author_email` | `matthewdeanmartin@gmail.com` | |
| `github_username` | `matthewdeanmartin` | GitHub account for URLs |
| `github_repo` | _(same as slug)_ | GitHub repo name |
| `version` | `0.1.0` | Starting version |
| `python_requires` | `>=3.11` | Minimum Python version |
| `readthedocs_slug` | _(slug, with hyphens)_ | Read the Docs project slug |

## Post-generation checklist

After `cookiecutter` creates your project:

```bash
cd <project_slug>
git init
uv sync
make format         # tidy anything your answers left unformatted
make check          # full local quality gate
```

Commit the `uv.lock` that `uv sync` creates; the release workflows install with `--frozen`.

Then:

1. **Register on PyPI** — create the project so the publish workflow has somewhere to go.
2. **Set up Read the Docs** — import your repo and point it at `mkdocs.yml`.
3. **Refresh GitHub Actions pins** — the template already ships actions pinned to commit
   SHAs (with `# vX.Y.Z` comments for readability). Run `make gha-upgrade` (needs `gh` CLI
   logged in) periodically to re-pin to the latest SHAs and re-validate with zizmor.
4. **Add words to `private_dictionary.txt`** — any project-specific nouns that
   codespell and pylint-spelling will flag.
5. **Update `CHANGELOG.md`** — replace the boilerplate `0.1.0` entry with real notes.
6. **Bump classifiers** — change `Development Status :: 3 - Alpha` in `pyproject.toml`
   once the project matures (troml-dev-status will enforce consistency).
7. **Configure PyPI OIDC** — in your PyPI project settings, add a "trusted publisher" for
   the `publish_to_pypi.yml` workflow so `id-token: write` works without a password.

## Layout

```
<project_slug>/
├── .bitrab-ci.yml               # GitLab-style pipeline (run locally with bitrab)
├── .bitrab-ci-scripts/          # Shell scripts called by each pipeline job
│   ├── setup.sh                 # uv install + sync (sourced by every other script)
│   ├── lint.sh
│   ├── mypy.sh
│   ├── precommit.sh
│   ├── pytest.sh
│   ├── smoke.sh
│   ├── bandit.sh
│   ├── audit.sh                 # uv audit + pip-audit
│   ├── check_docs.sh
│   ├── build_docs.sh
│   ├── build_package.sh
│   └── publish_pypi.sh          # uv publish (OIDC / token — no twine)
├── .github/
│   ├── dependabot.yml           # Quarterly GHA updates only; security PRs always
│   └── workflows/
│       ├── build.yml            # Push / PR gate
│       ├── tox.yml              # Matrix: ubuntu + windows × py3.11 + py3.14
│       └── publish_to_pypi.yml  # Manual workflow_dispatch publish via OIDC
├── .gitignore
├── .pydoctest.json              # pydoctest config (Google docstring style)
├── .pylintrc                    # Strict pylint for main code
├── .pylintrc_tests              # Relaxed pylint for tests
├── .pylintrc_spell              # Spelling-only pylint pass
├── .pre-commit-config.yaml      # quarterly ci:, autoflake, ruff --fix, pygrep-hooks
├── .readthedocs.yaml
├── AGENTS.md                    # LLM guidance: uv run, _ means unused not private
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── Dockerfile                   # Non-root, pip install from PyPI, ENTRYPOINT=CLI
├── LICENSE                      # MIT
├── Makefile                     # All quality-gate targets (see `make help`)
├── README.md                    # Has TODO checklist at top for post-generation tasks
├── SECURITY.md                  # GitHub advisory + email + Docker isolation
├── mkdocs.yml
├── private_dictionary.txt
├── pyproject.toml               # PEP 621 + all tool configs
├── tox.ini                      # Clean standalone — py311-py314, tox-uv runner
├── scripts/
│   └── basic_checks.sh          # CLI smoke test (--help, --version)
├── <project_slug>/
│   ├── __about__.py             # Full metametameta shape — seeded, not empty
│   ├── __init__.py
│   ├── __main__.py              # python -m <slug>
│   ├── cli.py                   # argparse, --version from __about__.__version__
│   └── py.typed
├── tests/
│   ├── __init__.py
│   └── test_cli.py
└── docs/
    ├── requirements.txt
    ├── overview/README.md
    ├── installation.md
    ├── usage/quickstart.md
    └── extending/CONTRIBUTING.md
```

## Key Makefile targets

```
make sync                  # uv sync
make pre-commit-install    # install git hooks
make format                # auto-format everything
make format-check          # check formatting (CI-safe, no mutations)
make lint                  # ruff fix + pylint (main + tests)
make lint-check            # ruff + pylint read-only
make spell                 # codespell + pylint spelling pass
make test                  # pytest with coverage
make test-ci               # pytest -n auto (parallel, for CI)
make tox                   # tox across py311-py314
make smoke                 # scripts/basic_checks.sh (--help, --version)
make typecheck             # mypy strict
make security              # bandit + uv audit + pip-audit
make metadata              # regenerate __about__.py
make metadata-check        # verify __about__.py is in sync
make version-check         # jiggle_version check
make dev-status            # troml-dev-status validate
make docs-check            # interrogate + pydoctest + linkcheck (all three)
make docs-check-docstrings # interrogate coverage only
make docs-check-pydoctest  # pydoctest example tests only
make docs-check-links      # linkcheckMarkdown only
make griffe                # griffe API surface check (advisory)
make dead-code             # vulture + deadcode (advisory, non-blocking)
make build-docs            # mkdocs build
make gha-validate          # YAML parse + artifact handoff + zizmor
make gha-pin               # pin GHA SHAs via gha-update
make gha-upgrade           # gha-pin + gha-validate
make check                 # full local gate
make check-ci              # CI gate (no formatting mutations)
make prerelease            # everything before publishing (check + dev-status + docs-check + spell + smoke)
make publish-check         # build dist, list contents
make publish               # uv publish (OIDC preferred)
```

## Working on the template

```bash
make render   # generate a default project into build/
make test     # render it and run its own quality gates (also runs in CI)
```

## Design decisions

- **No `src/` layout** — flat layout (`<slug>/` beside `tests/`), matching the source projects.
- **`tests/` (plural)** — more common in the Python ecosystem; pytest uses it in its own docs.
  The `pyproject.toml` pytest config also lists `test/` so renaming is painless.
- **Always a CLI, even for libraries** — `cli.py` + `__main__.py` + `scripts/basic_checks.sh`
  give you `--help` and `--version` from day one. Library callers import the package normally.
- **No twine** — publishing via `uv publish`, OIDC trusted publishing preferred.
  Zero twine anywhere.
- **Three pylintrc files** — `.pylintrc` (strict), `.pylintrc_tests` (relaxed),
  `.pylintrc_spell` (spelling-only, everything else disabled).
- **`uv audit` + `pip-audit`** — belt-and-suspenders CVE scanning via two independent databases.
- **`dependabot.yml` quarterly + security-only** — routine version bumps come from
  `make gha-upgrade` run manually; Dependabot is only allowed to auto-open PRs for grievous
  security advisories between those manual runs.
- **tox via tox-uv in `tox.ini`** — clean standalone file, no `legacy_tox_ini` wrapper.
  Each env gets a uv-managed venv; no pip involved.
- **tox GHA workflow** — separate `tox.yml` workflow (manual dispatch) runs the matrix
  (ubuntu + windows × py3.11 + py3.14) without polluting every push.
- **pre-commit with `ci: quarterly`** — pre-commit.ci will auto-update hook revisions quarterly,
  matching the dependabot cadence.
- **GHA maintenance trio** — `make gha-pin` (lock SHAs), `make gha-validate` (YAML parse +
  artifact handoff check + zizmor security scan), `make gha-upgrade` (both).
  Template ships actions pinned to commit SHAs (with `# vX.Y.Z` comments for readability);
  run `make gha-upgrade` periodically to re-pin to the latest SHAs.
- **Dockerfile** — non-root user, system venv, `pip install <slug>` from PyPI, `ENTRYPOINT`
  is the CLI command. Documented in `SECURITY.md` under "Running in Docker".
- **`__about__.py`** — full metametameta-compatible metadata including `__status__`, seeded
  with real values so argparse `--version` works before the first `make metadata` run.
- **Dead code: advisory only** — `vulture` and `deadcode` run via `make dead-code` but are
  non-blocking. Python's dynamic nature makes false positives unavoidable; `__all__` is the
  best signal of intent. Neither tool is in any gate.
- **`_` means unused, not private** — documented in `AGENTS.md`. Use `__all__` for the
  public API surface. The underscore convention for "I'm ignoring this value" is preserved.
- **griffe** — API surface check via `make griffe` (advisory). Useful for spotting accidental
  API breaks before a release, but not a hard gate.
- **`docs-check` at prerelease** — `interrogate`, `pydoctest`, and `linkcheckMarkdown` all
  run as part of `make prerelease` but only their combined `docs-check` target is wired in,
  keeping the day-to-day `make check` fast.
