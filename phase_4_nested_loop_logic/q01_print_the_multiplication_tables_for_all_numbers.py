"""
Q1. Print the multiplication tables for all numbers from 1 to 10.
"""
for i in range(1, 11):
    print("------------")
    print(f"Table of {i} -> ")
    for j in range(1, 11):
        print(f"{i} X {j} = {i * j}")
    