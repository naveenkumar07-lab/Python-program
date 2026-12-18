A=[1,2,3,2,5,7,1,3]
b=[]
for i in A:
    if i in b:
        print(i)
        break
    else:
        b.append(i)