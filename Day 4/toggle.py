a="AbCdEf"
b=""
for i in a:
    if ord(i)>=97:
        b+=i.upper()
    else:
        b+=i.lower()
print(b)    