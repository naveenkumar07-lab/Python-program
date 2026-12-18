a=[100,4,200,1,3,2]
a.sort()
count=1
for i in range(len(a)-1):
    if a[i]+1==a[i+1]:
        count+=1
print(count)