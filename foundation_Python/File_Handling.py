"""file = open("Filename.txt"), "Mode)"""

# file = open("data.txt", "w")
# file = open("data.txt", "r")

"""file = open("data.txt", "w")
file.write("Hello Gunjan\nHow are you?")
file.close()"""

# file = open("data.txt", "w")
# file.write("Welcome to python Series\n")
# file.write("Today we'll learn File Handling in Python\n")
# file.write("Thanks a lot for giveing your valueable time")
# file.close()

# a = open("data.txt","r")
# content = a.read()
# print(content)
# a.close()

"""file = open("data.txt","r")
print(file.readline())
file.close()"""

# file = open("data.txt","r")
# print(file.readlines())
# file.close()

# file = open("data.txt","a")
# file.write("\nI am learning Python")
# file.close()

with open("data.txt", "r") as file:
    content = file.read()
    print(content)