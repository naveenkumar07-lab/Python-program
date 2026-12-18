A=[1,2,3]
B=[2,4,6]
C=[]
D=[]
for i in A:
    if i not in B and i not in C:
        C.append(i)
for i in B:
    if i not in A and i not in D:
        D.append(i)
k=[C,D]
print(k)
