"""
def function_name():
    #Code
    statements
function_name()
"""
# 1
def greet():
    print("Hello")
    print("Gunjan")
    print("How are you?\nI'm fine")
greet()

# 2
def gunjan(name):
    print('Hello', name)

gunjan("Gunjan")
gunjan("Rahul")

# 3
def gunjan(a,b):
    print("Sum = ", a +b)
gunjan(2,5)
gunjan(6,8)

#4
def add(a,b):
    return a+b
result = add(10,20)
print(result)

#5
def greet(name = "Student"):
    print("Hello",name)
greet()
greet("Rahul")
greet("Gunjan")
greet()

#6
def student(name,age, village):
    print("Name : ", name)
    print("Age : ", age)
    print("Village : ", village)

student(name = "Gunjan", age = 21, village = "Tiyara")
student(name = "Gunjan", age = 23, village = "Buxar")

student(name = "Rahul", age = 23, village = "Lucknow")

#7
