"""
Q7. Print a matrix, then calculate and display the sum of each row and the sum of each column.
"""
n = 2
for i in range(1, n + 1):
    row_sum = 0
    for j in range(1, n + 1):
        print(j, end=" ")
        row_sum += j
    print(f" | Row {i} sum: {row_sum}")
print("-" * 20)

for j in range(1, n + 1):        
    col_sum = 0                  
    for i in range(1, n + 1):    
        col_sum += j             
    print(f"Column {j} sum: {col_sum}")
    