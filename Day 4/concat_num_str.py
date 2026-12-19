a="abc123xyz456"
s="abcdefghijklmnopqrstuvwxyz"
b=""
for i in a:
    if i not in s:
        b+=i
print(b)