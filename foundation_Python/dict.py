student = {}
student['name'] = input("Enter your name: ")
student['roll_no'] = int(input("Enter your roll number: "))
student['course'] = input("Enter your course: ")
student['marks'] = float(input("Enter your marks: "))
print("\n ... Student Information ...")
for key, value in student.items():
    print(key, ":", value)