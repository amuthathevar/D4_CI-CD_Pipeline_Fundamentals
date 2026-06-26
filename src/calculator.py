"""
Calculator Module
-----------------
This module provides basic arithmetic operations. It is designed to demonstrate
how simple Python modules can be tested and integrated into a CI/CD pipeline.
"""


def add(a: float, b: float) -> float:
    """
    Adds two numbers together.

    Parameters:
        a (float): The first number.
        b (float): The second number.

    Returns:
        float: The sum of a and b.
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """
    Subtracts the second number from the first number.

    Parameters:
        a (float): The number to subtract from.
        b (float): The number to subtract.

    Returns:
        float: The difference of a and b.
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """
    Multiplies two numbers.

    Parameters:
        a (float): The first factor.
        b (float): The second factor.

    Returns:
        float: The product of a and b.
    """
    return a * b


def divide(a: float, b: float) -> float:
    """
    Divides the first number by the second number.

    Note on CI/CD & Testing:
        Handling edge cases (like division by zero) is a crucial reason why we
        write unit tests and run them in our CI/CD pipeline. If someone changes
        this logic and causes a division by zero to crash the application,
        our tests will fail, and the CI/CD pipeline will block deployment!

    Parameters:
        a (float): The dividend.
        b (float): The divisor.

    Raises:
        ValueError: If the divisor is zero.

    Returns:
        float: The quotient of a and b.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b
