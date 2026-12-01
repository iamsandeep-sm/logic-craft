"""
Q14. Find the HCF (Highest Common Factor) of the given numbers.
"""
# CODE_01 Find HCF using for loop
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
hcf = 1
smaller = min(num1, num2)
for i in range(1, smaller + 1):
    if num1 % i == 0 and num2 % i == 0:
        hcf = i
print("HCF:", hcf)

# CODE_02 Another way to find HCF
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
hcf = 1
smaller = min(num1, num2)
for i in range(1, smaller + 1):
    if num1 % i == 0 and num2 % i == 0:
        hcf = i
print("HCF:", hcf)
