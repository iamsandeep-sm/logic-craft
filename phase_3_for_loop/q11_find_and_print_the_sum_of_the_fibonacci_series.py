"""
Q11. Find and print the sum of the Fibonacci series.
"""
a,b = 0,1
sum_series = 0
for _ in range(int(input("Enter the number of terms : "))):
    print(a, end=" ")
    sum_series += a
    a,b =b, a + b
print(sum_series)
