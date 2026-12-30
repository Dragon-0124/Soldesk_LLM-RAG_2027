"""
chapter 2 — sequence of elif
"""

point = 95

if point >= 60:
    frombottom = "D"
elif point >= 70:
    frombottom = "C"
elif point >= 80:
    frombottom = "B"
elif point >= 90:
    frombottom = "A"
else:
    frombottom = "F"

if point >= 90:
    fromtop = "A"
elif point >= 80:
    fromtop = "B"
elif point >= 70:
    fromtop = "C"
elif point >= 60:
    fromtop = "D"
else:
    fromtop = "F"

print(f"{point} points · From Bottom {frombottom} · From Top {fromtop}")
