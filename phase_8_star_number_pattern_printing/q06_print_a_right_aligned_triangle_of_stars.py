"""
Q6. Print a Right-Aligned Triangle of Stars
"""
n = 5
for i in range(1, n + 1):
    for space in range(n - i):
        print(" ",end=" ")
    for j in range(1, i + 1):
        print("*",end=" ")
    print()

