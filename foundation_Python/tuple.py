tuple = (2,1,3,4,5,2,3,)
print(tuple)
print(len(tuple))
print(type(tuple))
print(tuple[0])
print(tuple[1:4])
print(min(tuple))
print(max(tuple))
print(sum(tuple))
print(tuple.count(2))
# Tuples are immutable, so append() is not available
# print(tuple.append())

print(tuple.index(3))
# print(tuple.pop())  # This will raise an error because tuples do not support pop()
print(tuple[::-1])
# print(tuple.sort())  # This will raise an error because tuples do not support sort()

