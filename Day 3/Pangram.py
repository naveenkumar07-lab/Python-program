a="The qown fox jumps ovethe lazy dog".split()
b=""
for i in a:
    b+=i.lower()
f=set(b)
if len(f)==26:
    print(True)
else:
    print(False)