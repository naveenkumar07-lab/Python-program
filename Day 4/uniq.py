a="Programming"
a=a.lower()
b=True
for i in a:
    if a.count(i)>1:
        print(False)
print(b)