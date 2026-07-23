"""A tiny greeting utility."""


def greet(name):
    """Return a friendly greeting for the given name.

    Falls back to a generic greeting when no name is provided.
    """
    name = name.strip() if name else ""
    if not name:
        return "Hello, friend!"
    return f"Hello, {name}!"


if __name__ == "__main__":
    import sys

    print(greet(sys.argv[1] if len(sys.argv) > 1 else ""))
