# mypackage/addition.py
def add(a, b):
    return a + b

# mypackage/multiplication.py
def multiply(a, b):
    return a * b

# main.py
from mypackage.addition import add
from mypackage.multiplication import multiply

print("Sum:", add(3, 4))
print("Product:", multiply(3, 4))