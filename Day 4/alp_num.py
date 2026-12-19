a="abcd1234"
sml="abcdefghijklmnopqrstuvwxyz"
n="1234567890"
c=False
for i in a:
    for j in a:
        if i in sml:
            if j in n:
                c=True
                break
if c :
    print("Alphanumeric")
else:
    print("Not an alphanumeric")