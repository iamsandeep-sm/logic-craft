"""
Q10. Print Stars and Spaces Alternating (where b = blank space):
bbbb*
bbb*b*
bb*b*b*
b*b*b*b*
*b*b*b*b*
"""
n = 5
for i in range(1, n + 1):
    for space in range(n - i):
        print("b",end="")
    for j in range(1, i + 1):
        if i == j:
            print("*",end= "")
        else:
            print("*",end="b")
    print()
