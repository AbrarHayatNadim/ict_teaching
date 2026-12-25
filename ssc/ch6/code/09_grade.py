# Letter grade from marks, using if ... elif ... else
mark = int(input("Enter marks (0-100): "))
if mark >= 80:
    grade = "A+"
elif mark >= 70:
    grade = "A"
elif mark >= 60:
    grade = "A-"
elif mark >= 50:
    grade = "B"
elif mark >= 40:
    grade = "C"
elif mark >= 33:
    grade = "D"
else:
    grade = "F"
print("Grade:", grade)
