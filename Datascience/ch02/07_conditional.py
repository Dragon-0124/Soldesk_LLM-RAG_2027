"""
chapter 2 - Conditional Statements(if elif else)
"""

point = int(input("Enter your point : "))
if point >= 90:
    grade = "A"
elif point >= 80:
    grade = "B"
elif point >= 70:
    grade = "C"
else:
    grade = "F"
print(f"{point} is {grade}")


if point >= 90:
    print("Excellent")
print("Finish")
