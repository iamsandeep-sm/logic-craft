"""
Q19. Find and print the sum of the first n natural numbers.
"""
n = int(input("Enter any number: "))
sum_nat = 0
for i in range(1, n + 1 ):
    sum_nat += i
print(sum_nat)
