.PHONY: help install test lint format typecheck docs build clean release

help:  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install:  ## Install package in development mode
	pip install -e ".[dev]"
	pre-commit install

test:  ## Run tests
	pytest

test-cov:  ## Run tests with coverage
	pytest --cov=your_package_name --cov-report=term-missing --cov-report=html

lint:  ## Run linter (ruff)
	ruff check .

format:  ## Format code (ruff)
	ruff format .

typecheck:  ## Run type checker (mypy)
	mypy src/your_package_name

check: lint format typecheck test  ## Run all checks

docs:  ## Build documentation locally
	cd docs && sphinx-build -b html . _build/html
	@echo "Open docs/_build/html/index.html in your browser"

docs-serve:  ## Build and serve documentation with live reload
	cd docs && sphinx-autobuild . _build/html --port 8000

build:  ## Build package (wheel + sdist)
	hatch build

clean:  ## Clean build artifacts
	rm -rf dist build *.egg-info .pytest_cache .coverage htmlcov .mypy_cache .ruff_cache docs/_build

release-dry:  ## Dry-run semantic release
	semantic-release version --dry-run

release:  ## Run semantic release (requires tokens)
	semantic-release version && semantic-release publish

pre-commit:  ## Run pre-commit on all files
	pre-commit run --all-files

ci: check build  ## Run full CI pipeline locally