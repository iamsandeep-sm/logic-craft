"""
Q4. Print Square of Stars (n x n Stars)
"""
n = int(input("Enter any number: "))
for i in range(1, n + 1):
    for j in range(1, n + 1):
        print("*",end=" ")
    print()
    