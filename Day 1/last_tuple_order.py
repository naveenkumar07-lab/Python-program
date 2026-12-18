l=[(2,5),(1,2),(4,4),(2,3),(2,1)]
n=len(l)
for i in range(n):
    for j in range(0,n-i-1):
        if l[j][-1]>l[j+1][-1]:
            l[j],l[j+1]=l[j+1],l[j]
print(l)