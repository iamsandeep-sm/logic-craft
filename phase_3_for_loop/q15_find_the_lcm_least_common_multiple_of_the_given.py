"""
Q15. Find the LCM (Least Common Multiple) of the given numbers.
"""
# CODE_01 Find LCM using for loop
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
greater = max(num1, num2)
for i in range(greater, (num1 * num2) + 1, greater):
    if i % num1 == 0 and i % num2 == 0:
        lcm = i
        break
print("LCM:", lcm)


# CODE_02 Another way to find LCM
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
hcf = 1
smaller = min(num1, num2)
for i in range(1, smaller + 1):
    if num1 % i == 0 and num2 % i == 0:
        hcf = i
        
lcm = (num1 * num2) // hcf
print("LCM:", lcm)
