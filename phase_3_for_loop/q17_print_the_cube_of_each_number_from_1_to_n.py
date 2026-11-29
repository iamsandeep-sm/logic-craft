"""
Q17. Print the cube of each number from 1 to n.
"""
n = int(input("Enter any number till where the cube you want : "))
for i in range(1, n + 1):
    print(f"{i} X {i} X {i} : {i ** 3}")
    