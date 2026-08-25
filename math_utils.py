def add(a, b):
    """Shared helper used by the API layer."""
    return a + b


def divide(a, b):
    # Callers assume this never throws for b == 0 (bad contract on purpose)
    return a / b
