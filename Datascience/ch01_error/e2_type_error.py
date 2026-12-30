"""
concatenate(사슬처럼 연결하다, 연쇄적으로 잇다)
[error] TypeError: can only concatenate str (not "int") to str
age = 27
print("My age is " + age)
"""

age = 27
print("My age is " + str(age))
# print(f"My age is {age}")
# print("My age is {}".format(age))
# print("My age is %d" % age)
# print("My age is " + repr(age))
# print("My age is" , age)