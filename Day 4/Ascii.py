a="mysore"
sum=0
sml="abcdefghijklmnopqrstuvwxyz"
cap="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for i in a:
    if i in sml:
        sum+=sml.index(i)+97
    else:
        sum+=sml.index(i)+65
if sum%4==0 & sum%5==0:
    print(sum)
else:
    print("NA")