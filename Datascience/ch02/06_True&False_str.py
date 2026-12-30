"""
chapter 2 - Comparison and True & False of Literals
"""

print(f"{'"10" > "9"':20s}", ':', "10" > "9")
print(f"{'10 > 9':20s}", ':', 10 > 9)
print(f"{'"100" > "99"':20s}", ':', "100" > "99")
print(f"{'"apple" < "banana"':20s}", ':', "apple" < "banana")
print()
print(f"{'bool(0)':20s}", ':', bool(0))
print(f"{'bool(0.0)':20s}", ':', bool(0.0))
print(f"{'bool("")':20s}", ':', bool(""))
print(f"{'bool(" ")':20s}", ':', bool(" "))
print(f"{'bool([])':20s}", ':', bool([]))
print(f"{'bool([0])':20s}", ':', bool([0]))
print(f"{'bool(None)':20s}", ':', bool(None))
print(f"{'bool("False")':20s}", ':', bool("False"))