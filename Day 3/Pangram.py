a="The qown fox jumps ovethe lazy dog".split()
b=""
for i in a:
    b+=i.lower()
print(b)
f=set(b)
print(f)
if len(f)==26:
    print("pangram")
else:
    print("not pangram")