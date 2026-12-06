"""
Q5. Print the Fibonacci pattern row by row, where each row prints the next Fibonacci numbers.
"""
n = int(input("Enter the number of rows for the Fibonacci pattern: "))
a, b = 1, 2
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(a, end=" ")
        a, b = b, a + b
    print()  # Print a newline after each row
