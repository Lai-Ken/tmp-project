"""Tests for core module."""

import pytest

from tmp_project.core import greet, main


def test_main() -> None:
    """Test main function returns expected greeting."""
    assert main() == "Hello from tmp-project!"


def test_greet() -> None:
    """Test greet function returns personalized greeting."""
    assert greet("Alice") == "Hello, Alice! Welcome to tmp-project."
    assert greet("Bob") == "Hello, Bob! Welcome to tmp-project."


@pytest.mark.parametrize(
    "name,expected",
    [
        ("Alice", "Hello, Alice! Welcome to tmp-project."),
        ("Bob", "Hello, Bob! Welcome to tmp-project."),
        ("", "Hello, ! Welcome to tmp-project."),
    ],
)
def test_greet_parametrized(name: str, expected: str) -> None:
    """Test greet with various names."""
    assert greet(name) == expected
