name = "GuNjan Kumar"
print(name)
print(type(name))
print(len(name))
print(name[0])
print(name[5])
print(name[6])
print(name[-1])
print(name[-5])
print(name[-6])
print(name[0:6])
print(name[7:12])
print(name[1:12:2])
print(name[:12])
print(name[0:])
print(name[-6:-1])
print(name[::2])


print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(name.strip())
print(name.split())
print(len(name.lower()))

# print(name.count('a','u'))   Error: count() takes at most 2 arguments (3 given)

print(name.count('a'))
print(name.find('a'))     
print(name.startswith('G'))   #True
print(name.startswith('g'))   #False
print(name.endswith('G'))     #False
print(name.endswith('r'))     # True


"""String Concatenation"""

first_name = "Gunjan"
second_name = "Kumar"
last_name = "sah"
full_name = first_name + " " + second_name + " " + last_name
print(full_name)
print(len(full_name))
print(full_name[0:])

"""String Repetition"""
text = " I Love You 🤣"
print(text*5)

# String Immutability
"""name = "Gunjan"
name[0] = "g"   # Error: 'str' object does not support item assignment
print(name)"""

name = "Gunjan"
name = "g" + name[0:]  # Gunjan => gGunjan
print(name)
