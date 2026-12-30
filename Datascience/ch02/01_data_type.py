"""
chapter 2: Check Data Type
"""

age = 25            # int
height = 173.5      # float
name= "Jane Doe"    # str
InCourse = True     # bool

print(f"{f"Data type of age({age})":30s}", ":", type(age)) # :<30s means left-aligned & :>30s means right-aligned
print(f"{f"Data type of height({height})":30s}", ":", type(height))
print(f"{f"Data type of name({name})":30s}", ":", type(name))
print(f"{f"Data type of InCourse({InCourse})":30s}", ":", type(InCourse))
print()
print("25 + 1 = ", age + 1)
print("'25' + '1' = ", str(age) + "1")

