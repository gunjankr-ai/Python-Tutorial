"""a = 10
b = 0
print(a / b)   #ZeroDivisionError"""

"""
try:- Main code where occur error
except:- in this block handle the error
else:- This block occur when not available exception in try block
finally:- always execute this block
raise:- generate the exception
ZeroDivisionErro
ValueRoor
TypeError
NameError
IndexError
KeyError
FileNotFoundError
ImportError
"""


# try:
#     a = float(input("Enter the first number: "))
#     b = float(input("Enter the second number: "))
#     operator = input("Enter the operator(+, -, *, /): ")

#     if operator == "+":
#         print("Result: ", a + b)
#     elif operator == "-":
#         print("Result:" , a - b)
#     elif operator == "*":
#         print("Result: ", a * b)
#     elif operator == "/":
#         print("Result: ", a / b)
#     else:
#         print("Invalid Operator!")
# except ValueError:
#     print("Please Enter the valid number!")
# except ZeroDivisionError:
#     print("Can't divide zero!")
# finally:
#     print("Calculator close")


#Custom Exception
class AgeError(Exception):
    pass
age = 15
try:
    if age < 18:
        raise AgeError("You are not eligible")
    print("Eligible")
except AgeError as e:
    print(e)