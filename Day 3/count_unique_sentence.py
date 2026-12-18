a="Hello how you are here you are "
print(a)
a=a.split()
b=[]
for i in a:
    if i not in b:
        b.append(i)
    else:
        b.remove(i)
print("count of unique words:",len(b))
print("unique words:",b)