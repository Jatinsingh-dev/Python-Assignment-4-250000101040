# arithmetic.py
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

    # main.py
import arithmetic

print(arithmetic.add(10, 5))
print(arithmetic.subtract(10, 5))
print(arithmetic.multiply(10, 5))
print(arithmetic.divide(10, 5))