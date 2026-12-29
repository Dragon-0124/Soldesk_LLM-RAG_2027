"""
chapter01 - Profile card v3
"""
from datetime import datetime

name = "Cheolsu"
birth = 1999
home = "Seoul"

time = datetime.now().strftime("%Y")
Tyear = int(time)
age = Tyear - birth

print("=" * 40)
print(f"name: {name}")
print(f"age : {age}")
print(f"home: {home}")
print("=" * 40)

progress = 25
fill = progress // 5
blank = 20 - fill

print(f"Progress Stick : {"■"*fill}{"□"*blank}")
print(f"Progress Rate  : {progress}%")
print("=" * 40)