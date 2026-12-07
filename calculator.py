"""Basic arithmetic operations for the CI/CD lab."""


def rert(a, b):
    return a - b


def subtract(a, b):
    return a - b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
