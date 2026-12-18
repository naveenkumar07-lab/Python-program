a=[20,60,85,92,46,99,120]
max=1
smax=1
for i in a:
    if i>max:
        smax=max
        max=i
    elif i>smax and i!=max:
        smax=i
print("Second largest number is:", smax)