# Installation

## Recommended (pipx)

```bash
pipx install {{ cookiecutter.project_slug }}
```

## pip

```bash
pip install {{ cookiecutter.project_slug }}
```

## From source

```bash
git clone https://github.com/{{ cookiecutter.github_username }}/{{ cookiecutter.github_repo }}.git
cd {{ cookiecutter.github_repo }}
uv sync
```
