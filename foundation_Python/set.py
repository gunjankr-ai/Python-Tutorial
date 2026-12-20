sets = {2,3,45,21,12,"Gunjan", "Kumar", 2, 3, 45}
print(sets)
print(len(sets))
print(type(sets))
# print(sets[0])

a = {1,3,2,4,}
b = {5,6,2,3,5,7,8}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(b.difference(a))
print(a-b)
print(a.symmetric_difference(b))
print(a^b)
print(a|b)
print(a & b)
# print(a.update([12,13,24,45]))

num = {23,43,54,31,67}
num.update([11,22,33])
print(num)
print(num.pop())
print(num)
print(num.remove(22))
print(num)
print(num.add(100))
print(num)


nums = (1,2,3,1,2,3)
print(nums)
a1 = (1,2,3,4,2,1,2,3)
print(a1)
b1 = [1,1,1,2,2,3,4,5,]
print(b1)