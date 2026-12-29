"""
chapter01 practice02 - random & seed
"""
import random

random.seed(7) # fix seed - execute same seed whenever execute 

result = [random.randint(1, 6) for _ in range(10)]
# make list by adding int between 1~6

print("Dice Value: ", result)
print("Number of 6: ", result.count(6))