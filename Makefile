RENDERED := build/my_python_project

.PHONY: help render test clean

help:
	@echo "  render  Generate a project with default answers into build/"
	@echo "  test    Render, then run the generated project's own quality gates"
	@echo "  clean   Remove build/"

render: clean
	uvx cookiecutter . --no-input --output-dir build
	git -C $(RENDERED) init -q

test: render
	cd $(RENDERED) && uv sync && "$(MAKE)" check-ci && "$(MAKE)" smoke && "$(MAKE)" build-docs && "$(MAKE)" publish-check

clean:
	rm -rf build
