ip=["123","456","789","321"]
op=[]
for i in range(len(ip)):
    if i%2 !=0:
        ip[i]=ip[i][::-1]
    else:
        ip[i]=int(ip[i])*2

    op.append(str(ip[i])[:6:])

o=[]
for i in range(len(ip)):
    if i%2 !=0:
        op[i]=op[i-1]+op[i]
    if len(op[i])>=6:
        o.append(op[i][-6::])
print(o)