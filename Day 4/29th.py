a=[73,74,75,71,69,72,76,73]
o=[]
for i in range(len(a)):
    count=0
    for j in range(i+1,len(a)):
        count+=1
        if a[i]<a[j]:
            o.append(count)
            break
    else:
        o.append(0)
print(o)