"""Einfache Taschenrechner-Funktionen."""


def add(a, b):
    """Addiert zwei Zahlen."""
    return a + b


def subtract(a, b):
    """Subtrahiert b von a."""
    return a - b


def multiply(a, b):
    """Multipliziert zwei Zahlen."""
    return a * b


def divide(a, b):
    """Dividiert a durch b."""
    if b == 0:
        raise ValueError("Division durch null ist nicht erlaubt.")
    return a / b
