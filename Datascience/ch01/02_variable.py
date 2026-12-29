"""
chapter01 practice01 - variable & elementary arithmetic(사칙연산)
"""

name = "Cheolsu" # = : assignment statement(대입문){connect value to name}
birth = 1999 # assigning 1999(int) to birth(variable)
year = 2026 

age = year - birth # assign value(2026-1999) to age(var)

print("Name:", name)
print("Age:", age)

print("[Elementary Arithmetic]")
print("7 + 3 : ", 7 + 3)
print("7 - 3 : ", 7 - 3)
print("7 * 3 : ", 7 * 3)
print("7 / 3 : ", 7 / 3) # result is always float
# print("7 / 3 : ", round(7 / 3, 2))
# print("7 / 3 : ", "{:.2f}".format(7 / 3))
print("7 // 3 : ", 7 // 3)
print("7 % 3 : ", 7 % 3)
print("7 ** 3 : ", 7 ** 3)

print("[ReAssignment]")
point = 10
print("First Assignment:", point)
point = 20 # use same variable, it will use last value
print("After ReAssignment:", point)