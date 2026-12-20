def add(a,b):
    return a+b
def substract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b == 0:
        return "Cannot divide by zero"
    return a/b
print("Addition: ", add(10,8))
print("Substraction: ", substract(10,8))
print("multiplication: ", multiply(10,8))
print("division: ", divide(10,8))