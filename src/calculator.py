"""
Calculator Module - Basic arithmetic operations
Students will extend this with more functions
"""

def add(a, b):
    """Add two numbers together"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a - b
# src/Calculator.py

def multiply(a, b):
    if not all(isinstance(x, (int, float)) for x in (a, b)):
        raise TypeError("Both arguments must be numbers")
    return a * b  # simple but valid alternative

def divide(a, b):
    if not all(isinstance(x, (int, float)) for x in (a, b)):
        raise TypeError("Both arguments must be numbers")
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# TODO: Students will add multiply, divide, power, sqrt functions

if __name__ == "__main__":
    print("🧮 Calculator Module")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"5 - 2 = {subtract(5, 2)}")