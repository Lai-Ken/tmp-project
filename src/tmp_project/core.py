"""
Core functionality for tmp-project.
"""


def main() -> str:
    """Return a greeting message.

    Returns:
        A friendly greeting string.
    """
    return "Hello from tmp-project!"


def greet(name: str) -> str:
    """Return a personalized greeting.

    Args:
        name: The name to greet.

    Returns:
        A personalized greeting string.
    """
    return f"Hello, {name}! Welcome to tmp-project."
