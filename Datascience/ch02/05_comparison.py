"""
chapter 2: Comparison
"""
point = int(input("Enter your point : ")) 
attendance = int(input("Enter your attendance : "))

print(point >= 60)
print(point == 75)
print(point != 75)
print(60<= point < 90)
print("="*30)

print(point >= 60 and attendance >= 20)
print(point >= 60 or attendance >= 20)
print(not point >= 60) # switch the boolean value
print("="*30)

result = point >= 60 or attendance >= 20
print("result :", result, "Data Type :", type(result).__name__)