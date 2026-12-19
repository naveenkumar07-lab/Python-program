a="abc123xyz456"
s="abcdefghijklmnopqrstuvwxyz"
sum=0
for i in a:
    if i not in s:
        sum+=int(i)
print(sum)