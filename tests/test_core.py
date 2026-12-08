"""Tests for core module."""

import pytest
from your_package_name.core import main, greet


def test_main() -> None:
    """Test main function returns expected greeting."""
    assert main() == "Hello from your-package-name!"


def test_greet() -> None:
    """Test greet function returns personalized greeting."""
    assert greet("Alice") == "Hello, Alice! Welcome to your-package-name."
    assert greet("Bob") == "Hello, Bob! Welcome to your-package-name."


@pytest.mark.parametrize("name,expected", [
    ("Alice", "Hello, Alice! Welcome to your-package-name."),
    ("Bob", "Hello, Bob! Welcome to your-package-name."),
    ("", "Hello, ! Welcome to your-package-name."),
])
def test_greet_parametrized(name: str, expected: str) -> None:
    """Test greet with various names."""
    assert greet(name) == expected