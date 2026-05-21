"""Unit tests for the core greeting logic."""

from minimal.core import greet


def test_greet_standard_name() -> None:
    """Test greeting with a standard string name."""
    assert greet("Andre") == "Hello, Andre!"


def test_greet_whitespace_name() -> None:
    """Test greeting with surrounding whitespace in the name."""
    assert greet("  Dieter Rams  ") == "Hello, Dieter Rams!"


def test_greet_empty_name() -> None:
    """Test greeting with an empty name or whitespace-only name."""
    assert greet("") == "Hello, Minimalist!"
    assert greet("   ") == "Hello, Minimalist!"
