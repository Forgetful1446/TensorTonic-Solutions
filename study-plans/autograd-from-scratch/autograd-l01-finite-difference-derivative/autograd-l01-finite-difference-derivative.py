import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """
    a = horner(coefficients, x)
    b = horner(coefficients, x + h)
    c = (b - a) / h
    return [a, b, c]

def horner(coefficients: list, x: float):
    result = 0
    
    for c in reversed(coefficients):
        result = result * x + c
    return float(result)