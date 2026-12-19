a=["123","4567","890","12345"]
for i in range(len(a)):
    if int(a[i])%2==0:
        a[i]+=str(len(a[i]))[:5]
    else:
        a[i]=(str(len(a[i]))+a[i])[:5]
print(a)