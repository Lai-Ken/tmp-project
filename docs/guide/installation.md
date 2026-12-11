# Installation

## Requirements

- Python 3.10 or higher
- pip (comes with Python)

## Install from PyPI

```bash
pip install tmp-project
```

## Install from Source

```bash
git clone https://github.com/Lai-Ken/tmp-project.git
cd tmp-project
pip install -e .
```

## Development Install

```bash
git clone https://github.com/Lai-Ken/tmp-project.git
cd tmp-project
pip install -e ".[dev]"
```

This installs the package in editable mode with all development dependencies (pytest, ruff, mypy, sphinx, etc.).

## Verify Installation

```python
python -c "from tmp_project import main; print(main())"
# Output: Hello from tmp-project!
```