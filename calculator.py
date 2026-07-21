# calculator.py
# This file is used for Task 2 — branches practice

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


if __name__ == "__main__":
    print("Simple Calculator")
    print(f"10 + 5  = {add(10, 5)}")
    print(f"10 - 5  = {subtract(10, 5)}")
    print(f"10 x 5  = {multiply(10, 5)}")
    print(f"10 / 5  = {divide(10, 5)}")
    print(f"10 / 0  = {divide(10, 0)}")
