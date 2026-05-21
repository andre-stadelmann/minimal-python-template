"""Core logic of the minimal python package."""


def greet(name: str) -> str:
    """Greets the user, returning a stylized message.

    Args:
        name: The name of the user to greet.

    Returns:
        A formatted greeting string.
    """
    clean_name = name.strip()
    if not clean_name:
        return "Hello, Minimalist!"
    return f"Hello, {clean_name}!"
