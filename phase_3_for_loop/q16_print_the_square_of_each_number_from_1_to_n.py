"""
Q16. Print the square of each number from 1 to n.
"""
n = int(input("Enter any number till where the square you want : "))
for i in range(1, n + 1):
    print(f"{i} X {i} : {i * i}")
    