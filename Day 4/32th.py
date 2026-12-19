a=["a","b","c"]
b=["1","2","3","4"]

r=[]
if len(a)<len(b):
    c=len(b)
else:
    c=len(a)
for i in range(c):
    if i < len(a):
        r.append(a[i])
        r.append(b[i])
    else:
        r.append(b[i])
print(r)