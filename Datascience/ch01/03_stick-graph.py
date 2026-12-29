"""
chapter 01 practice 2 — Literal StickGraph
Use Dictionary & Repeat
"""
fruit = {"apple": 7, "banana": 12, "strawberry": 4, "grape": 9} # Dictionary
for name, num in fruit.items():
    print(f"{name:10s} {'*' * num} {num}") # :4s — set width of name as 4
    