# Contributing Guide

Thank you for considering contributing to **your-package-name**!

## How to Contribute

### Reporting Bugs

1. Check [existing issues](https://github.com/your-username/your-package-name/issues) first
2. Create a new issue with:
   - Clear title and description
   - Steps to reproduce
   - Expected vs actual behavior
   - Python version and OS
   - Minimal code sample if applicable

### Suggesting Features

1. Open an issue with the `enhancement` label
2. Describe the feature and use case
3. Discuss implementation approach

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Run tests and linting locally:
   ```bash
   pip install -e ".[dev]"
   ruff check .
   ruff format --check .
   mypy src/your_package_name
   pytest
   ```
5. Commit with [Conventional Commits](https://www.conventionalcommits.org/) messages:
   - `feat: add new feature`
   - `fix: resolve bug`
   - `docs: update documentation`
   - `refactor: improve code structure`
   - `test: add tests`
   - `chore: update dependencies`
6. Push and open a PR

## Development Setup

```bash
git clone https://github.com/your-username/your-package-name.git
cd your-package-name
pip install -e ".[dev]"
pre-commit install
```

## Code Style

- **Linting/Formatting**: [Ruff](https://docs.astral.sh/ruff/) (configured in `pyproject.toml`)
- **Type Checking**: [mypy](https://mypy.readthedocs.io/) in strict mode
- **Docstrings**: [Google style](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings)
- **Commits**: [Conventional Commits](https://www.conventionalcommits.org/)

## Running Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=your_package_name --cov-report=term-missing

# Specific test file
pytest tests/test_core.py

# Verbose output
pytest -v
```

## Building Documentation

```bash
cd docs
sphinx-build -b html . _build/html
# Open _build/html/index.html in browser
```

## Release Process

Releases are automated via [semantic-release](https://github.com/python-semantic-release/python-semantic-release):

1. Merge PRs with conventional commit messages to `main`
2. CI runs tests and publishes to PyPI on version bump
3. GitHub Release and changelog are generated automatically

Commit types that trigger releases:
- `feat:` → minor version bump
- `fix:` → patch version bump
- `BREAKING CHANGE:` → major version bump