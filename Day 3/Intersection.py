A=[1,2,2,1]
B=[2,2]
C=[]
for i in A:
    if i in B and i not in C:
        C.append(i)
print(C)