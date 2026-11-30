"""
Q20. Find and print the sum of all even numbers from 1 up to n.
"""
n = int(input("Enter any number : "))
print(f"The even numbers between 1 to {n}")
for i in range (1, n + 1):
    if i % 2 == 0:
        print(i)

# CASE : 01 Another way of solving this problem is 
n = int(input("Enter any number : "))
i = 2
for i in range (i, n + 1, 2):
    print(i)
