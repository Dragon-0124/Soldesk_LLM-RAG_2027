"""
chapter 2: f-String Formatting
"""

name = "Jane Doe"
point = 87.3456
price = 1234000
ratio = 0.873

print(f"Point of {name} is {point}")
print(f"First decimal place : {point:.1f}")
print(f"Second decimal place : {point:.2f}")
print(f"Integer place : {point:.0f}")
print(f"Price : {price:,}Won")
print(f"ratio : {ratio:.1%}")
print(f"Result of calculation : {point * 2:.2f}")
print()
print(f"|{'left':<10}|{'center':^10}|{'right':>10}|")