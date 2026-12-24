try:
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    operator = input("Enter the operator(+, -, *, /): ")

    if operator == "+":
        print("Result: ", a + b)
    elif operator == "-":
        print("Result:" , a - b)
    elif operator == "*":
        print("Result: ", a * b)
    elif operator == "/":
        print("Result: ", a / b)
    else:
        print("Invalid Operator!")
except ValueError:
    print("Please Enter the valid number!")
except ZeroDivisionError:
    print("Can't divide zero!")
finally:
    print("Calculator close")