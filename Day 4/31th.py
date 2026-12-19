s="hello"
o=""
ind=[1,3]
r="*"
for i in range(len(s)):
    if i in ind:
        o+="*"
    else:
        o+=s[i]
print(o)