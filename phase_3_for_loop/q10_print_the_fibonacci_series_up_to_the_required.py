"""
Q10. Print the Fibonacci series up to the required number of terms.
"""
a,b = 0,1
for _ in range(int(input("Enter the number of terms : "))):
    print(a, end=" ")
    a,b =b, a + b
