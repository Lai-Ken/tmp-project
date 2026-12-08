# Installation

## Requirements

- Python 3.10 or higher
- pip (comes with Python)

## Install from PyPI

```bash
pip install your-package-name
```

## Install from Source

```bash
git clone https://github.com/your-username/your-package-name.git
cd your-package-name
pip install -e .
```

## Development Install

```bash
git clone https://github.com/your-username/your-package-name.git
cd your-package-name
pip install -e ".[dev]"
```

This installs the package in editable mode with all development dependencies (pytest, ruff, mypy, sphinx, etc.).

## Verify Installation

```python
python -c "from your_package_name import main; print(main())"
# Output: Hello from your-package-name!
```