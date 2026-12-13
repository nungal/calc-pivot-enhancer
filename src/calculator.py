
"""Calculation engine for Calc Pivot Enhancer."""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the quotient of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a / b


def calculate_gross(net, total_cost):
    """Calculate gross profit."""
    return subtract(net, total_cost)


if __name__ == "__main__":
    print("Calc Pivot Enhancer - Calculation Engine")
    print("----------------------------------------")
    print("Addition:", add(100, 50))
    print("Subtraction:", subtract(100, 50))
    print("Multiplication:", multiply(100, 50))
    print("Division:", divide(100, 50))
    print("Gross:", calculate_gross(1500, 900))
