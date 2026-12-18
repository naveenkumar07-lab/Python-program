l=[1,2,3,1]
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]==l[j]:
            print("True")
            break
    else:
        continue