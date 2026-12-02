"""
Q3. For every number from 1 to n, count and print the total number of its factors.
"""
n = int(input("Enter any number : "))
for i in range(1, n + 1):
    count_fact = 0
    for j in range(1, i + 1):
        if i % j == 0:
            count_fact += 1
    print(f"total number of factors in {i} : {count_fact}")
