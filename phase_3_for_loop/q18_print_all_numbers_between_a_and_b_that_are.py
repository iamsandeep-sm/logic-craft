"""
Q18. Print all numbers between a and b that are divisible by 7.
"""
a = int(input("Enter the first number: "))
b = int(input("Enter the another number: "))
print(f"The number between {a} and {b} that divisible by 7")
if a > b:
    a, b = b, a
for i in range(a, b + 1):
    if i % 7 == 0:
        print(i)

# CODE_02 - We can sort the numbers to make sure we are iterating from the smaller to the larger number
start = min(a, b)
end = max(a, b)
print(f"The numbers between {start} and {end} divisible by 7:")
for i in range(start, end + 1):
    if i % 7 == 0:
        print(i)