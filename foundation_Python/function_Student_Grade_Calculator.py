def calculator_grade(marks):
    if marks >= 90:
        return "Grade A"
    if marks >= 80:
        return "Grade B"
    if marks >= 50:
        return "Grade c"
    else:
        return "Fail"
name = input("Enter student name: ")
marks = int(input('Enter marks: '))
grade = calculator_grade(marks)
print("Student: ", name)
print("Grade: ", grade)